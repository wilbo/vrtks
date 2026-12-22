"""The drawn plan: one for every user of the HA, kept in HA's storage, readable and writable by all.

HA's frontend system data (where the panel kept it before) only lets admins write. On its first load
the store takes the plan from there, so nobody has to open the panel as an admin to bring it over.
"""

from __future__ import annotations

import logging
from collections.abc import Callable
from typing import Any

import probatio
from homeassistant.components import websocket_api
from homeassistant.components.websocket_api import ActiveConnection
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import singleton
from homeassistant.helpers.storage import Store
from homeassistant.util.hass_dict import HassKey

from .const import DOMAIN, LEGACY_PLAN_KEYS

_LOGGER = logging.getLogger(__name__)

DATA_PLAN: HassKey[PlanStore] = HassKey(f"{DOMAIN}_plan")
STORAGE_VERSION = 1
STORAGE_KEY = f"{DOMAIN}.plan"
# Writes come in bursts while someone draws (the panel already waits a moment after each change).
SAVE_DELAY = 1.0


class PlanStore:
    """The plan (any JSON object the panel saves; it checks the content itself) and who follows it."""

    def __init__(self, hass: HomeAssistant) -> None:
        """Set up the store; `async_load` reads it."""
        self._store: Store[dict[str, Any]] = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self.plan: dict[str, Any] | None = None
        self._listeners: list[Callable[[], None]] = []

    async def async_load(self, hass: HomeAssistant) -> None:
        """Read the stored plan; the first time, take it from the frontend's system data."""
        data = await self._store.async_load()
        if data is not None:
            self.plan = data.get("plan")
            return
        self.plan = await _plan_from_system_data(hass)
        if self.plan is not None:
            await self._store.async_save({"plan": self.plan})

    def set_plan(self, plan: dict[str, Any]) -> None:
        """Keep a new plan and tell every subscriber, the writer too."""
        self.plan = plan
        self._store.async_delay_save(lambda: {"plan": self.plan}, SAVE_DELAY)
        for listener in list(self._listeners):
            listener()

    @callback
    def async_subscribe(self, listener: Callable[[], None]) -> Callable[[], None]:
        """Call back on every write. Returns unsubscribe."""
        self._listeners.append(listener)
        return lambda: self._listeners.remove(listener)


async def _plan_from_system_data(hass: HomeAssistant) -> dict[str, Any] | None:
    """Find the plan the panel kept in HA's frontend system data, under its current or its old name."""
    try:
        # Not a public API: should it change, the plan stays there and the panel starts empty.
        from homeassistant.components.frontend.storage import async_system_store  # noqa: PLC0415

        data = (await async_system_store(hass)).data
    except Exception:
        _LOGGER.exception("Could not read the plan from the frontend's system data")
        return None
    for key in LEGACY_PLAN_KEYS:
        if isinstance(value := data.get(key), dict):
            return value
    return None


@singleton.singleton(DATA_PLAN, async_=True)
async def async_plan_store(hass: HomeAssistant) -> PlanStore:
    """Get the one plan store, loaded on first use."""
    store = PlanStore(hass)
    await store.async_load(hass)
    return store


@callback
def async_register_commands(hass: HomeAssistant) -> None:
    """Add `vrtks/plan/get`, `vrtks/plan/save` and `vrtks/plan/subscribe` to HA's WebSocket API."""
    websocket_api.async_register_command(hass, websocket_get_plan)
    websocket_api.async_register_command(hass, websocket_save_plan)
    websocket_api.async_register_command(hass, websocket_subscribe_plan)


@websocket_api.websocket_command({probatio.Required("type"): "vrtks/plan/get"})
@websocket_api.async_response
async def websocket_get_plan(hass: HomeAssistant, connection: ActiveConnection, msg: dict[str, Any]) -> None:
    """Answer with the plan, `null` until one is saved."""
    store = await async_plan_store(hass)
    connection.send_result(msg["id"], {"value": store.plan})


@websocket_api.websocket_command(
    {probatio.Required("type"): "vrtks/plan/save", probatio.Required("value"): dict}
)
@websocket_api.async_response
async def websocket_save_plan(hass: HomeAssistant, connection: ActiveConnection, msg: dict[str, Any]) -> None:
    """Replace the plan. Any user may: the plan is the household's, not the admins'."""
    store = await async_plan_store(hass)
    store.set_plan(msg["value"])
    connection.send_result(msg["id"])


@websocket_api.websocket_command({probatio.Required("type"): "vrtks/plan/subscribe"})
@websocket_api.async_response
async def websocket_subscribe_plan(
    hass: HomeAssistant, connection: ActiveConnection, msg: dict[str, Any]
) -> None:
    """Send the plan now and after every save, by anyone (as HA's `frontend/subscribe_system_data`)."""
    store = await async_plan_store(hass)

    def send() -> None:
        connection.send_event(msg["id"], {"value": store.plan})

    connection.subscriptions[msg["id"]] = store.async_subscribe(send)
    send()
    connection.send_result(msg["id"])
