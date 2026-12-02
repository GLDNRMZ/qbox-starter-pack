# VehicleDeformation

> Part of the **Qbox Starter Pack**. This page explains how `VehicleDeformation` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Kiminaze](https://github.com/Kiminaze) |
| Source | [github.com/Kiminaze/VehicleDeformation](https://github.com/Kiminaze/VehicleDeformation) |
| Version in this pack | release `v3.0.1` |
| License | Custom (see LICENSE file) |
| Installed at | `resources/[other]/VehicleDeformation` |

## What it does

Synced vehicle damage: dents and crash damage look the same for every player, not only the driver.

## Set up by this pack

- Downloaded as released. During install, its debug printing is switched off (`local DEBUG = false` in `client/deformation.lua`); its license does not allow the pack to host a changed copy.

## Settings worth knowing

- Vehicles do not yet keep their dents after being stored in a garage; that would need qbx_garages to save and reapply them through this resource's exports.

Config files: `config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `VehicleDeformation`): [the creator's GitHub issues](https://github.com/Kiminaze/VehicleDeformation/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
