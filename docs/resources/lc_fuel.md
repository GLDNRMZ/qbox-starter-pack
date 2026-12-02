# lc_fuel

> Part of the **Qbox Starter Pack**. This page explains how `lc_fuel` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [LeonardoSoares98](https://github.com/LeonardoSoares98) |
| Source | [github.com/LeonardoSoares98/lc_fuel](https://github.com/LeonardoSoares98/lc_fuel) |
| Version in this pack | commit `5cf82f0c0d` |
| License | GPL-3.0 |
| Installed at | `resources/[other]/lc_fuel` |
| Replaces | `ox_fuel` from Qbox's default recipe |

## What it does

Fuel: petrol in three grades, diesel and electric. Vehicles use fuel by type, class, speed and driving style; diesel vehicles need diesel and electric cars charge at chargers. Pump with a hose from the pump to your car.

## How players use it

- Park at a pump, get out and use **Left Alt** on the pump, pick the fuel type and amount, pay with cash or bank, then take the nozzle to your car.
- **Electric cars** charge at the electric chargers (blips on the map).
- Buy a **jerry can** at a pump to carry fuel. `/fuel_type` shows what your vehicle takes.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/fuel_focus`

## Set up by this pack

- Replaces ox_fuel.
- Set up for Qbox, ox_inventory, ox_target, ox_lib and ps-mdt through its library, lc_utils (in `[libs]`).
- Both use oxmysql's database library (they were written for mysql-async).
- A small pack resource, `pack_fuelstate` (in `[pack]`), keeps ox_fuel-style fuel values in step with lc_fuel, so the job vehicles from Randolio's jobs, vehiclehandler, the vehicle push and the other scripts written for ox_fuel keep working.
- Police (all three departments) get 90% off fuel and EMS 80%.
- Files replaced with the pack's version: `config.lua`, `fxmanifest.lua`.

## Settings worth knowing

- Prices, tank sizes, consumption, diesel vehicles, pump and charger locations are in `config.lua`.
- Streams two small props (the electric charger and its plug, about 3 MB).

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `lc_utils`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `lc_fuel`): [the creator's GitHub issues](https://github.com/LeonardoSoares98/lc_fuel/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
