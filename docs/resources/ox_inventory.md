# ox_inventory

> Part of the **Qbox Starter Pack**. This page explains how `ox_inventory` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [overextended](https://github.com/overextended) |
| Source | [github.com/overextended/ox_inventory](https://github.com/overextended/ox_inventory) |
| Version in this pack | release `v2.48.1` |
| License | GPL-3.0 |
| Installed at | `resources/[ox]/ox_inventory` |

## What it does

The inventory: slots, weight, item metadata, stashes, shops, drops and weapons.

## How players use it

- **Tab** opens your inventory, **1-5** use the hotbar.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/additem`, `/clearActiveIdentifier`, `/clearevidence`, `/clearinv`, `/convertinventory`, `/removeitem`, `/restoreinv`, `/saveinv`, `/setitem`, `/steal`, `/takeinv`, `/viewinv`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **R**

## Set up by this pack

- `data/items.lua` is the Qbox list plus every item the pack's resources need, using the definitions each creator publishes, grouped by resource with credit.
- `data/weapons.lua` adds the newspaper throwable for randol_newspaper.
- Item images from each resource are copied into `web/images` during install (Qbox images win on name clashes).
- Files replaced with the pack's version: `data/items.lua`, `data/weapons.lua`.

## Settings worth knowing

- Inventory size, weight and keys are in `ox.cfg`.
- Add your own items at the bottom of `data/items.lua`.

Config files: `data/animations.lua`, `data/crafting.lua`, `data/evidence.lua`, `data/items.lua`, `data/licenses.lua`, `data/shops.lua`, `data/stashes.lua`, `data/vehicles.lua`, `data/weapons.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `ox_inventory`): [the creator's GitHub issues](https://github.com/overextended/ox_inventory/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
