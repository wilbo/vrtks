<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wilbo/vrtks/HEAD/logo/dark.svg">
    <img src="https://raw.githubusercontent.com/wilbo/vrtks/HEAD/logo/light.svg" alt="Vrtks" width="321" height="75">
  </picture>
</h1>

**Vrtks**, pronounced "vertex" (/ˈvɜːrtɛks/).

Your home's floorplan in Home Assistant's sidebar. Draw it to scale, place your devices on it, and control them from the plan.

![The ground floor of a home: lamps, speakers, doors and sensors on the plan, their controls next to it](screenshots/overview.png)

- **Starts from what you have.** The first plan is made from your Home Assistant areas and floors, with each area's devices in its room.
- **Drawn to scale.** Drag walls or type their length in centimeters. Rooms can be L-shaped or slanted, with inner walls, doors, windows and openings.
- **Everything live.** Lamps glow, speakers play, doors show open or closed. Tap a device to switch it, or open it for brightness, color, volume, position and more.
- **Cameras.** Watch live on a camera's page, and turn it from there if it is a Reolink that moves.
- **Yours to arrange.** Drag rooms and devices into your own order, and hide what you don't need.
- **Desktop, tablet and phone**, in light and dark.
- **Local.** Vrtks runs inside Home Assistant. No account, no cloud.

| Edit the plan | Control a device |
| --- | --- |
| ![Editing the living room: handles on its walls, their lengths in centimeters next to the plan](screenshots/edit.png) | ![A lamp's page with brightness, favorite colors and color temperature](screenshots/device.png) |

| A room | On a phone |
| --- | --- |
| ![The living room with its devices](screenshots/room.png) | <img src="screenshots/phone.png" alt="The kitchen on a phone, its devices below the plan" width="280"> |

<!-- ha-marketplace:exclude-start -->

## Install

Needs Home Assistant 2026.11 or newer.

1. Open Vrtks in the Marketplace and install it:

   [![Open this repository in your Home Assistant's Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=wilbo&repository=vrtks&category=integration)

   Or by hand: **Settings → Marketplace → Add from link**, and paste `https://github.com/wilbo/vrtks`. Home Assistant asks you to sign in to GitHub the first time.

2. Restart Home Assistant when it asks to.
3. Add the integration:

   [![Add Vrtks to your Home Assistant.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vrtks)

   Or by hand: **Settings → Devices & services → Add integration → Vrtks**.

Vrtks is now in the sidebar.

<!-- ha-marketplace:exclude-end -->

## Good to know

- **Rooms are your Home Assistant areas.** Give your devices an area and they appear in that room. No areas yet? Add them under **Settings → Areas**.
- **Floors come from Home Assistant too.** Add them under **Settings → Areas, labels & zones** and put each area on its floor. A floor shows in Vrtks once it has an area.
- **Who can edit.** The plan is shared by everyone in your home, and everyone can edit it.
- **Updates** appear under **Settings → Updates** and need a restart of Home Assistant.
- **Removing Vrtks:** delete it under **Settings → Devices & services**, then remove it in the Marketplace.

## Problems and ideas

[Open an issue](https://github.com/wilbo/vrtks/issues). Include the version from the top of the panel, and your browser.

What changed in each version: [CHANGELOG.md](CHANGELOG.md).
