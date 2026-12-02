# xrb-hunting

> Part of the **Qbox Starter Pack**. This page explains how `xrb-hunting` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [xrb-script](https://github.com/xrb-script) |
| Source | [github.com/xrb-script/xrb-hunting](https://github.com/xrb-script/xrb-hunting) |
| Version in this pack | commit `4459517bd2` |
| License | Apache-2.0 |
| Installed at | `resources/[other]/xrb-hunting` |

## What it does

Hunting: hunt deer, boar, coyotes, rabbits and farm animals in three hunting zones, skin them for meat and pelts, and sell to the butcher. Levels and a talent tree make you faster and luckier the more you hunt.

## How players use it

- Buy a **skinning knife** at a hardware store, and a **musket** with ammo at Ammu-Nation (needs a weapon licence from City Hall).
- Go to a hunting zone (blips at Great Chaparral, Paleto Forest and Mount Josiah). Shoot an animal, then target it to skin it.
- Sell meat and pelts to the butcher NPC downtown (blip).
- **`/hunting`** opens your level and talent tree.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/hunting`

## Set up by this pack

- Its items and images are added to ox_inventory. The skinning knife is sold at hardware stores; the musket and its ammo at Ammu-Nation.
- Fixed: selling paid into an item called `cash`, which Qbox doesn't have, so sellers lost their goods and got nothing. It now pays Qbox cash.
- The "not in a hunting zone" warning only shows to players carrying a skinning knife, so police with shotguns are not spammed.
- Admins get `/huntingadmin` through `add_ace group.admin xrbhunting.admin allow` in `permissions.cfg`.
- Files replaced with the pack's version: `client.lua`, `server.lua`.

## Settings worth knowing

- Zones, animals, meat amounts, sell prices and the talent tree are in `config.lua`. Levels and talents are saved per character on the server.

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `ox_inventory`, `ox_target`, `xrb-lib`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `xrb-hunting`): [the creator's GitHub issues](https://github.com/xrb-script/xrb-hunting/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
