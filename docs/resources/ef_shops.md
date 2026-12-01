# ef_shops

> Part of the **Qbox Starter Pack**. This page explains how `ef_shops` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [jellyton255](https://github.com/jellyton255) |
| Source | [github.com/jellyton255/ef_shops](https://github.com/jellyton255/ef_shops) |
| Version in this pack | release `v1.2.0` |
| License | GPL-3.0 |
| Installed at | `resources/[standalone]/ef_shops` |

## What it does

The stores: 24/7s, Rob's Liquor, hardware stores, Ammu-Nation and a Digital Den, with a shopping-cart interface, stock that refills on restart, price changes and job-locked shops.

## How players use it

- Walk up to the shopkeeper and use **Left Alt** to open the store.
- Firearms and ammo at Ammu-Nation need a weapon licence from City Hall.

## Set up by this pack

- `config/shop_items.lua` is rewritten to sell this pack's items: food and drink, cigarettes, tools, vehicle kits, fishing rods and bait (wasabi_fishing has no shop of its own), bags, weapons, phones and the racing USB.
- ox_inventory's own versions of these stores are switched off so there are no duplicates.
- Files replaced with the pack's version: `config/shop_items.lua`.

## Settings worth knowing

- Shop locations, peds and blips are in `config/locations.lua`. Prices and stock are in `config/shop_items.lua`.

Config files: `config/config.lua`, `config/locations.lua`, `config/shop_items.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `ef_shops`): [the creator's GitHub issues](https://github.com/jellyton255/ef_shops/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
