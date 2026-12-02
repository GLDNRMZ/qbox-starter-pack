# sleepless_inventory_addons

> Part of the **Qbox Starter Pack**. This page explains how `sleepless_inventory_addons` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Sleepless-Development](https://github.com/Sleepless-Development) |
| Source | [github.com/Sleepless-Development/sleepless_inventory_addons](https://github.com/Sleepless-Development/sleepless_inventory_addons) |
| Version in this pack | release `v2.2.11` |
| License | GPL-3.0 |
| Installed at | `resources/[other]/sleepless_inventory_addons` |

## What it does

Inventory extras: weapons and big items show on your back, bulky items make you carry them in both hands, and you can craft by dragging one item onto another.

## How players use it

- Long guns (rifles, shotguns, the hunting musket) and the lumberjack's axe appear on your back while in your inventory.
- Carrying a stolen TV, microwave, printer, coffee machine or a boxed parcel puts it in your hands: no running into vehicles with it.
- Drag a piece of garbage onto metal scrap to make a lockpick (the example recipe).

## Set up by this pack

- Carry list set up for this pack's bulky stolen goods (bl_houserobbery, sd-parceltheft).
- Back items include the hunting musket, pump shotgun and battleaxe.
- Files replaced with the pack's version: `backItems/config.lua`, `dragCraft/config.lua`, `itemCarry/client/main.lua`, `itemCarry/config.lua`.

## Settings worth knowing

- Back items: `backItems/config.lua`. Carry items: `itemCarry/config.lua`. Drag-craft recipes: `dragCraft/config.lua`.

Config files: `backItems/config.lua`, `dragCraft/config.lua`, `itemCarry/config.lua`

## Needs these resources

Removing any of these breaks this resource: `ox_inventory`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `sleepless_inventory_addons`): [the creator's GitHub issues](https://github.com/Sleepless-Development/sleepless_inventory_addons/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
