# peak-sprays

> Part of the **Qbox Starter Pack**. This page explains how `peak-sprays` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Peak-Studios](https://github.com/Peak-Studios) |
| Source | [github.com/Peak-Studios/peak-sprays](https://github.com/Peak-Studios/peak-sprays) |
| Version in this pack | commit `d4668f076f` |
| License | MIT |
| Installed at | `resources/[crime]/peak-sprays` |

## What it does

Spray paint and graffiti: players paint freehand on walls with a full painting studio (layers, stencils, saved designs), and the art stays in the world for everyone. Also places text scenes and signs.

## How players use it

- Buy **spray paint** and a **spray cloth** at a hardware store.
- Use the spray paint item (or `/spraypaint`) facing a wall to start painting. Use the cloth to wipe paint off.
- `/scene` places floating text for roleplay, `/sign` places a sign.

## Commands and keys

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **BACK** - Spray Paint: Cancel (Backspace)
- **DELETE** - Spray Paint: Cancel
- **G** - Spray Paint: Shake Can
- **RETURN** - Spray Paint: Save / Validate
- **Y** - Spray Paint: Redo
- **Z** - Spray Paint: Undo

## Set up by this pack

- Its items (spray paint, cloth, scene paper, sign kit) are added to ox_inventory, with its images.
- Spray paint and cloth are sold at the hardware stores (ef_shops).
- Database tables imported during install: `install/install.sql`.

## Settings worth knowing

- Basic settings (items, commands) are in `shared/config.lua`. Everything else, such as how long sprays last, gang ownership and admin groups, is in `shared/internal_config.lua`.
- Admins can manage or remove sprays with `/sprayadmin`.

Config files: `shared/config.lua`, `shared/internal_config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `peak-sprays`): [the creator's GitHub issues](https://github.com/Peak-Studios/peak-sprays/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
