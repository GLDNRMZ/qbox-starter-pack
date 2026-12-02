# 0g_parceldelivery

> Part of the **Qbox Starter Pack**. This page explains how `0g_parceldelivery` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [BVVS77](https://github.com/BVVS77) |
| Source | [github.com/BVVS77/0g_parceldelivery](https://github.com/BVVS77/0g_parceldelivery) |
| Version in this pack | commit `6f30ab793f` |
| License | MIT |
| Installed at | `resources/[other]/0g_parceldelivery` |

## What it does

Courier work: pick up parcels and deliver them around Los Santos. Reputation levels raise your pay.

## How players use it

- Go to one of the two pick-up points in the city, target the parcel, then deliver it to the marked address. Pay goes up as you level.

## Set up by this pack

- Set to Qbox (through its qb-core bridge) and open to everyone (the default needed a `courier` job that does not exist).
- Fixed two bugs that stopped it working at all: it never loaded the QBCore object, and its manifest never loaded ox_lib.
- Pick-ups and drop-offs use ox_target.
- Files replaced with the pack's version: `config.lua`, `fxmanifest.lua`, `server.lua`.

## Settings worth knowing

- Pick-up and drop-off points, pay and levels are in `config.lua`. Add more drop-offs there for longer routes. Reputation resets on restart.

Config files: `config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `0g_parceldelivery`): [the creator's GitHub issues](https://github.com/BVVS77/0g_parceldelivery/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
