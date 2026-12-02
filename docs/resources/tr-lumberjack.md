# tr-lumberjack

> Part of the **Qbox Starter Pack**. This page explains how `tr-lumberjack` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [trclassic92](https://github.com/trclassic92) |
| Source | [github.com/trclassic92/tr-lumberjack](https://github.com/trclassic92/tr-lumberjack) |
| Version in this pack | commit `e23d1e73f9` |
| License | CC-BY-NC-SA-4.0 |
| Installed at | `resources/[other]/tr-lumberjack` |

> **Note:** Non-commercial license: free to use on your server. If you sell anything on your server (Tebex perks, priority queue), read the license or ask the creator first.

## What it does

Lumberjack: chop trees, haul logs, craft planks, handles, firewood and wooden toys, and sell them. Also has a log delivery run with a truck and trailer.

## How players use it

- Start at the lumber depot in east Los Santos (blip). Rent a work van with a trailer ($100, refunded $50 on return) and buy an axe at the depot shop.
- Chop trees in the forest, load logs, and process them at the crafting bench near Paleto.
- Sell planks and firewood, or toys and handles, at the two buyers in Cypress Flats. Or take the delivery job: haul a trailer of logs to the docks.

## Set up by this pack

- Notifications, menus and progress bars use ox_lib; fuel uses lc_fuel.
- Fixed: every payment used an item called `cash`, which Qbox doesn't have, so van rental, refunds and sales all failed. They now use Qbox cash.
- Needs mt_lib (in `[libs]`) for its NPC conversations.
- Items and images added to ox_inventory.
- Files replaced with the pack's version: `server/sv.lua`, `shared/config.lua`.

## Settings worth knowing

- **Non-commercial license** (CC-BY-NC-SA-4.0).
- Streams a small custom work van and trailer (about 2.7 MB).
- Locations, prices, crafting amounts and the depot shop are in `shared/config.lua`.

Config files: `shared/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `tr-lumberjack`): [the creator's GitHub issues](https://github.com/trclassic92/tr-lumberjack/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
