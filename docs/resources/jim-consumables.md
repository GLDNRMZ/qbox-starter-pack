# jim-consumables

> Part of the **Qbox Starter Pack**. This page explains how `jim-consumables` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [jimathy](https://github.com/jimathy) |
| Source | [github.com/jimathy/jim-consumables](https://github.com/jimathy/jim-consumables) |
| Version in this pack | commit `ce137d9089` |
| License | Not stated in the release files. Check the repository, and ask the creator before sharing it. |
| Installed at | `resources/[jimathy]/jim-consumables` |

## What it does

Eating and drinking animations that do not cancel your other animations, so you can eat while sitting (with jim-chairs and snipe-sitting) without standing up.

## How players use it

- Use a sandwich, tosti, candy bar, coffee, kurkakola, beer, whiskey or vodka from your inventory.

## Set up by this pack

- It handles those 10 items. Qbox's own consumables (in qbx_smallresources) still handle every other food and drink, plus drugs, armour and smoking; the pack removes the 10 items from Qbox's list so the two do not both register them.
- Five of its snacks and drinks (tosti, Twerks, Snikkel, bottled water, Kurkakola) do not exist in Qbox, so the pack adds them to ox_inventory and sells them in 24/7 stores.

## Settings worth knowing

- Add more items in `shared/consumables.lua` (emote, time, hunger/thirst, stress). If you add one Qbox also handles, remove it from `qbx_smallresources/qbx_consumables/server.lua`'s pack list or Qbox's config.

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `jim_bridge`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `jim-consumables`): [the creator's GitHub issues](https://github.com/jimathy/jim-consumables/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
