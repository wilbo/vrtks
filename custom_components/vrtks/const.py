"""Constants for Vrtks."""

from pathlib import Path

DOMAIN = "vrtks"

# The sidebar panel: /vrtks in HA, the custom element the bundle defines.
PANEL_URL_PATH = "vrtks"
PANEL_ELEMENT = "vrtks-panel"
PANEL_TITLE = "Vrtks"
# The icon set `vx` comes from icons.js, loaded on every HA page before any panel.
PANEL_ICON = "vx:vrtks"

# The built panel, added by the release build: panel.<hash>.js, version.json naming it, icons.js.
FRONTEND_DIR = Path(__file__).parent / "frontend"
# Not /vrtks: that path and everything under it is the panel's page.
STATIC_URL = "/vrtks_files"
