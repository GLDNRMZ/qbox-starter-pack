# bl_houserobbery

> Part of the **Qbox Starter Pack**. This page explains how `bl_houserobbery` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Byte-Labs-Studio](https://github.com/Byte-Labs-Studio) |
| Source | [github.com/Byte-Labs-Studio/bl_houserobbery](https://github.com/Byte-Labs-Studio/bl_houserobbery) |
| Version in this pack | commit `9ddd86c39b` |
| License | MIT |
| Installed at | `resources/[bytelabs]/bl_houserobbery` |
| Replaces | `qbx_houserobbery` from Qbox's default recipe |

## What it does

House robbery: break into houses, avoid waking the owners, and carry out furniture.

## How players use it

- Press **E** to pick up housing objects.

## Commands and keys

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **E** - press E to take housing objects

## Set up by this pack

- Loot items from the README plus the ones it does not list (written for the pack); they sell at the gldnrmz-buyers pawn shop.
- Its `require` calls name the resource in full (`@bl_houserobbery/...`). With the current ox_lib, a `require` inside an ox_lib callback looked in ox_lib instead and failed (`module 'data.houses' not found`).
- Files replaced with the pack's version: `client/init.lua`, `client/modules/camera.lua`, `client/modules/ghost.lua`, `client/modules/interior.lua`, `client/utils.lua`, `server/init.lua`, `server/modules/class.lua`.

## Settings worth knowing

- Replaces Qbox's qbx_houserobbery.

Config files: `data/config.lua`, `data/ghosts.lua`, `data/houses.lua`, `data/interiors.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `bl_houserobbery`): [the creator's GitHub issues](https://github.com/Byte-Labs-Studio/bl_houserobbery/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
