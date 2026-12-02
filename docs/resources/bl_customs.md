# bl_customs

> Part of the **Qbox Starter Pack**. This page explains how `bl_customs` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Byte-Labs-Studio](https://github.com/Byte-Labs-Studio) |
| Source | [github.com/Byte-Labs-Studio/bl_customs](https://github.com/Byte-Labs-Studio/bl_customs) |
| Version in this pack | release `v2.2.1` |
| License | GPL-3.0 |
| Installed at | `resources/[bytelabs]/bl_customs` |
| Replaces | `qbx_customs` from Qbox's default recipe |

## What it does

Vehicle customisation shops: paint, wheels, body parts, performance, lights, decals and more, with a live preview.

## How players use it

- Drive into a Customs shop (wrench blip) and the menu opens. Mods are paid from your bank.

## Commands and keys

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **G** - press G to open customs

## Set up by this pack

- Replaces qbx_customs.
- The creator's example config made every shop free. The pack makes the public shops charge, and keeps the Mission Row garage shop free for police only.
- Files replaced with the pack's version: `data/config.lua`.

## Settings worth knowing

- Shop locations, which mods each shop offers, job locks and prices are in `data/config.lua` and `data/categories.lua`. The price set for a mod is the price of its last (best) option; cheaper options cost less.
- Mods stay on the car when you store it in a garage.

Config files: `data/categories.lua`, `data/colors.lua`, `data/config.lua`, `data/decals.lua`, `data/wheels.lua`

## Needs these resources

Removing any of these breaks this resource: `bl_bridge`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `bl_customs`): [the creator's GitHub issues](https://github.com/Byte-Labs-Studio/bl_customs/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
