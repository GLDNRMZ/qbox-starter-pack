# anox-cardelivery

> Part of the **Qbox Starter Pack**. This page explains how `anox-cardelivery` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [ANoXShadow](https://github.com/ANoXShadow) |
| Source | [github.com/ANoXShadow/anox-cardelivery](https://github.com/ANoXShadow/anox-cardelivery) |
| Version in this pack | commit `b8645253cc` |
| License | GPL-3.0 |
| Installed at | `resources/[anox]/anox-cardelivery` |

## What it does

Car delivery: collect a car from a pick-up point and drive it to the drop-off without damaging it. Damage reduces your pay; fast delivery earns a bonus.

## How players use it

- Talk to the delivery contact (blip), pay the $500 deposit (refunded on delivery), and drive the car to the marker.

## Set up by this pack

- Job cars get keys through qbx_vehiclekeys (its key setting was off), and debug logging is off.
- Files replaced with the pack's version: `shared/config.lua`.

## Settings worth knowing

- Pay, deposit, damage penalties, cars and locations are in `shared/config.lua`.

Config files: `shared/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `anox-cardelivery`): [the creator's GitHub issues](https://github.com/ANoXShadow/anox-cardelivery/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
