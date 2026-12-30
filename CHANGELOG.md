# Changelog

## 0.5.1

- **Arrange your rooms on your phone too.** Tap the pencil next to the rooms at the top: the full list opens. Hold a room to drag it, or tap the eye to hide it. Works in the browser and in the phone app, where only administrators can edit.
- **Easier editing by touch.** While you edit, a hint says how to drag, and the hide buttons are easier to hit.
- **Back goes one step at a time.** It first ends editing, then closes the device's page. Before, Back while editing could leave Vrtks.
- Fixed: a device's last use no longer shows a time in the future.

## 0.5.0

- **Put your devices in your own order.** Press Edit at the bottom of the sidebar and drag: devices in a room, your Home favorites, and what is on a device's page.
- **Hide what you don't need.** In the same mode, the eye button moves a device to "Hidden in Vrtks", at the end of its room or page. Nothing changes in Home Assistant, and it stays on the plan.
- **Rooms too.** The list of rooms has its own Edit: drag rooms within their floor, or hide them. A floor goes when all its rooms are hidden. On phones the list follows your order, but you change it on a bigger screen.
- **Tidier device pages.** Starring settings and adding entities to a page are now under Edit as well.
- **Reset** puts what you see back in the standard order, with nothing hidden or starred.

Order and hiding are shared by everyone in your home.

After updating, reload Vrtks wherever it is still open: the older version drops your order and what you hid when it saves the plan.

## 0.4.0

- **Cameras.** A camera shows on the plan, its tile has a recent picture, and its page plays live.
- **Move your camera.** Arrows, zoom and home view under the live picture: tap for a small step, hold to keep moving. For Reolink cameras that can pan, tilt or zoom.
- **Settings on a device's page.** What Home Assistant hides or marks as a setting is now there, folded away. Star the ones you use to keep them up front.
- **Add to this page.** Put a helper, script or any other entity on a device's page. Stars and additions are shared by everyone in your home.

After updating, reload Vrtks wherever it is still open: the older version drops stars and additions when it saves the plan.

## 0.3.0

- **Works with the Vrtks phone app** for iPhone and Android, now being tested. The app needs this version or newer.
- **Everyone in your home can edit the plan**, not only administrators. Vrtks now keeps the plan itself and brings your current one over. In the phone app, only administrators can edit.
- **Loads faster:** the panel is sent compressed, less than a third of the size.

## 0.2.0

Vertex is now called Vrtks. Nothing else changed, and your plan is kept.

The new name is a new integration for Home Assistant, so this version does not arrive as an update. To move over:

1. Delete Vertex under **Settings → Devices & services**, then remove it in the Marketplace.
2. Install Vrtks as the [README](README.md#install) describes, and add it under **Settings → Devices & services → Add integration → Vrtks**.
3. Open Vrtks as an administrator once: that brings your plan over.

The panel is now at `/vrtks`; settings kept in the browser (theme, layout) come along.

## 0.1.1

The same Vertex as 0.1.0, released to check that updates arrive. Nothing to do or change on your side.

## 0.1.0

First release.

- Draw your floorplan to scale: rooms with straight or slanted walls, inner walls, doors, windows and openings, over several floors. It starts from your Home Assistant areas and floors.
- Your devices on the plan, in the room of their area: tap one to switch it, open it for brightness, color, volume, position and more.
- One plan for the whole home, on desktop, tablet and phone, in light and dark.
