"""Config flow for Vertex: nothing to ask, adding it puts the panel in the sidebar."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import DOMAIN, PANEL_TITLE


class VertexConfigFlow(ConfigFlow, domain=DOMAIN):
    """One entry per HA (`single_config_entry` in the manifest), with no fields."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Confirm, then add."""
        if user_input is None:
            return self.async_show_form(step_id="user")
        return self.async_create_entry(title=PANEL_TITLE, data={})
