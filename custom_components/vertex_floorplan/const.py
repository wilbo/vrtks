"""Constants for Vertex."""

from pathlib import Path

DOMAIN = "vertex_floorplan"

# The sidebar panel: /vertex in HA, the custom element the bundle defines.
PANEL_URL_PATH = "vertex"
PANEL_ELEMENT = "vertex-panel"
PANEL_TITLE = "Vertex"
# The icon set `vx` comes from icons.js, loaded on every HA page before any panel.
PANEL_ICON = "vx:vertex"

# The built panel, added by the release build: panel.<hash>.js, version.json naming it, icons.js.
FRONTEND_DIR = Path(__file__).parent / "frontend"
STATIC_URL = f"/{DOMAIN}"
