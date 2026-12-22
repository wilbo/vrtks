"""Vrtks: draw your floorplan, place devices on it, control them. A sidebar panel."""

from __future__ import annotations

import json

from homeassistant.components import frontend, panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryError
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType

from .const import (
    APP_DIR,
    APP_URL,
    DOMAIN,
    FRONTEND_DIR,
    PANEL_ELEMENT,
    PANEL_ICON,
    PANEL_TITLE,
    PANEL_URL_PATH,
    STATIC_URL,
)
from .plan import async_register_commands

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

# Set once the static path is registered: HA can't unregister one, so a reload keeps it.
_STATIC_REGISTERED = f"{DOMAIN}_static_registered"


def _read_build() -> str:
    """Read the bundle's file name from version.json (which open pages also poll for the reload toast)."""
    return json.loads((FRONTEND_DIR / "version.json").read_text(encoding="utf-8"))["file"]


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:  # noqa: ARG001
    """Add the plan's WebSocket commands, once per HA run (HA can't take a command away again)."""
    async_register_commands(hass)
    return True


def _icons_url(entry: ConfigEntry) -> str:
    # Static files are served with long cache headers: the version in the URL brings a new icons.js.
    return f"{STATIC_URL}/icons.js?v={entry.runtime_data}"


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Serve the panel's files, register the panel and the sidebar icon."""
    try:
        build = await hass.async_add_executor_job(_read_build)
    except (OSError, ValueError, KeyError) as err:
        raise ConfigEntryError(f"The panel's files are missing or damaged, reinstall Vrtks: {err}") from err

    if not hass.data.get(_STATIC_REGISTERED):
        await hass.http.async_register_static_paths(
            [
                StaticPathConfig(STATIC_URL, str(FRONTEND_DIR), cache_headers=True),
                # The page keeps its name between builds, so no long cache.
                StaticPathConfig(APP_URL, str(APP_DIR), cache_headers=False),
            ]
        )
        hass.data[_STATIC_REGISTERED] = True

    try:
        await panel_custom.async_register_panel(
            hass,
            frontend_url_path=PANEL_URL_PATH,
            webcomponent_name=PANEL_ELEMENT,
            sidebar_title=PANEL_TITLE,
            sidebar_icon=PANEL_ICON,
            # The bundle's name changes with its content, so its long cache is safe.
            module_url=f"{STATIC_URL}/{build}",
            require_admin=False,
            handle_safe_area=True,
        )
    except ValueError as err:
        raise ConfigEntryError(
            f"Another panel already uses /{PANEL_URL_PATH}: remove it (a panel_custom entry in "
            f"configuration.yaml?) and restart Home Assistant. {err}"
        ) from err

    entry.runtime_data = build
    frontend.add_extra_js_url(hass, _icons_url(entry))
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Take the panel and the icon script away again."""
    frontend.async_remove_panel(hass, PANEL_URL_PATH, warn_if_unknown=False)
    frontend.remove_extra_js_url(hass, _icons_url(entry))
    return True
