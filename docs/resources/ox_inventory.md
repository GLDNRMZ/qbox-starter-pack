# ox_inventory

> Part of the **Qbox Starter Pack**. This page explains how `ox_inventory` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Samuels-Development](https://github.com/Samuels-Development) |
| Source | [github.com/Samuels-Development/ox_inventory](https://github.com/Samuels-Development/ox_inventory) |
| Version in this pack | release `v2.45.0` |
| License | GPL-3.0 |
| Installed at | `resources/[ox]/ox_inventory` |

## What it does

The inventory: slots, weight, item metadata, stashes, drops and weapons. This is Samuel's fork with a rebuilt interface: equipment slots (clothing you drag on actually goes on), backpacks that open as their own panel, item rarities, a choice of slot or grid layout, and a settings panel players can tune. Everything else works like standard ox_inventory, so every other resource uses it as normal.

## How players use it

- **Tab** opens your inventory, **1-5** use the fast slots.
- Drag a backpack into the backpack slot to carry more; it opens below your inventory.
- The settings button in the inventory changes size, colours and fonts for you only.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/additem`, `/clearActiveIdentifier`, `/clearevidence`, `/clearinv`, `/convertinventory`, `/removeitem`, `/restoreinv`, `/saveinv`, `/setitem`, `/steal`, `/takeinv`, `/viewinv`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **R**

## Set up by this pack

- `data/items.lua` is the Qbox list plus every item the pack's resources need, using the definitions each creator publishes, grouped by resource with credit. It includes the fork's 11 bags and 2 police duty belts.
- `data/weapons.lua` adds the newspaper throwable for randol_newspaper.
- `data/shops.lua`: the 24/7, liquor, hardware and Ammu-Nation shops are removed because ef_shops runs those stores. Police armoury, medicine, black market and vending machines stay.
- Item images from each resource are added to `web/images` during install, keeping the fork's own (Qbox images win on name clashes).
- Files replaced with the pack's version: `data/items.lua`, `data/shops.lua`, `data/weapons.lua`.

## Settings worth knowing

- Layout (slots or grid), equipment slots, rarities and themes are in `data/ui.lua`. Switch to grid only on a fresh database: existing inventories are not rearranged.
- Inventory size, weight and keys are in `ox.cfg`.
- Add your own items at the bottom of `data/items.lua`. New bags also need an entry in `modules/items/containers.lua`.

Config files: `data/animations.lua`, `data/crafting.lua`, `data/evidence.lua`, `data/items.lua`, `data/licenses.lua`, `data/shops.lua`, `data/stashes.lua`, `data/ui.lua`, `data/vehicles.lua`, `data/weapons.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `ox_inventory`): [the creator's GitHub issues](https://github.com/Samuels-Development/ox_inventory/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
