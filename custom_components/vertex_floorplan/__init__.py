"""Vertex: draw your floorplan, place devices on it, control them. A sidebar panel."""

from __future__ import annotations

import json

from homeassistant.components import frontend, panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryError

from .const import (
    DOMAIN,
    FRONTEND_DIR,
    PANEL_ELEMENT,
    PANEL_ICON,
    PANEL_TITLE,
    PANEL_URL_PATH,
    STATIC_URL,
)

# Set once the static path is registered: HA can't unregister one, so a reload keeps it.
_STATIC_REGISTERED = f"{DOMAIN}_static_registered"


def _read_build() -> str:
    """Read the bundle's file name from version.json (which open pages also poll for the reload toast)."""
    return json.loads((FRONTEND_DIR / "version.json").read_text(encoding="utf-8"))["file"]


def _icons_url(entry: ConfigEntry) -> str:
    # Static files are served with long cache headers: the version in the URL brings a new icons.js.
    return f"{STATIC_URL}/icons.js?v={entry.runtime_data}"


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Serve the panel's files, register the panel and the sidebar icon."""
    try:
        build = await hass.async_add_executor_job(_read_build)
    except (OSError, ValueError, KeyError) as err:
        raise ConfigEntryError(f"The panel's files are missing or damaged, reinstall Vertex: {err}") from err

    if not hass.data.get(_STATIC_REGISTERED):
        await hass.http.async_register_static_paths(
            [StaticPathConfig(STATIC_URL, str(FRONTEND_DIR), cache_headers=True)]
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
