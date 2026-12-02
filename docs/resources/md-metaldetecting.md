# md-metaldetecting

> Part of the **Qbox Starter Pack**. This page explains how `md-metaldetecting` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Mustachedom](https://github.com/Mustachedom) |
| Source | [github.com/Mustachedom/md-metaldetecting](https://github.com/Mustachedom/md-metaldetecting) |
| Version in this pack | commit `be1451d064` |
| License | CC-BY-NC-SA-4.0 |
| Installed at | `resources/[mustache]/md-metaldetecting` |

> **Note:** Non-commercial license: free to use on your server. If you sell anything on your server (Tebex perks, priority queue), read the license or ask the creator first.

## What it does

Metal detecting on beaches and grass: dig up coins, jewellery, scrap and junk, level up to detect faster, and sell your finds.

## How players use it

- Get a metal detector and sell your finds at the spots on Vespucci Beach (blips on the map).
- Sweep sand or grass and dig when it finds something.

## Set up by this pack

- Its items and images are added to ox_inventory and its table is imported during install.
- Its detector prop is installed as its own small resource, `bostra_metaldetector`.
- Database tables imported during install: `SQL.sql`.

## Settings worth knowing

- **Non-commercial license** (CC-BY-NC-SA-4.0).
- Detector price is in `shared/config.lua`; locations and loot in `server/server_config.lua`.

Config files: `shared/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `md-metaldetecting`): [the creator's GitHub issues](https://github.com/Mustachedom/md-metaldetecting/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
