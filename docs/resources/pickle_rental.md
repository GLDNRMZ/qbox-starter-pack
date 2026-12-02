# pickle_rental

> Part of the **Qbox Starter Pack**. This page explains how `pickle_rental` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [PickleModsCommunity](https://github.com/PickleModsCommunity) |
| Source | [github.com/PickleModsCommunity/pickle_rental](https://github.com/PickleModsCommunity/pickle_rental) |
| Version in this pack | commit `57febe13b3` |
| License | Pickle License: free to use, including on monetized servers; changed copies may be shared only under the same license with its notices; no selling copies or putting it in a paid pack |
| Installed at | `resources/[other]/pickle_rental` |

## What it does

Vehicle rentals with a deposit: cars, boats, planes and helicopters. Return the vehicle in time and undamaged to get the deposit back.

## How players use it

- Rental desks (blips): cars south of Mission Row near Strawberry Ave, boats at the Puerto del Sol marina, planes and helicopters at LSIA.
- Walk up to the clerk, browse the vehicles and rent one with cash. You get the keys.
- Bring it back to the same desk to return it. The refund shrinks with the time you kept it (60 minutes max) and the damage it took.

## Set up by this pack

- Replaces snipe-carrental.
- During install: debug printing off, keys given through qbx_vehiclekeys, and the Adder on the car list swapped for an Asea. Its license (the Pickle License) only allows sharing changed copies under that license, so the pack makes these edits on your server instead of hosting a changed file.

## Settings worth knowing

- Desks, vehicles, prices, blips and the rental time are all in `config.lua`. Add `groups = {["police"] = 0}` to a vehicle to limit it to a job.
- Rentals are paid and refunded in cash.

Config files: `config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `pickle_rental`): [the creator's GitHub issues](https://github.com/PickleModsCommunity/pickle_rental/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
