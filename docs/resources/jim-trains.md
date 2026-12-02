# jim-trains

> Part of the **Qbox Starter Pack**. This page explains how `jim-trains` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [jimathy](https://github.com/jimathy) |
| Source | [github.com/jimathy/jim-trains](https://github.com/jimathy/jim-trains) |
| Version in this pack | commit `ea6d29ee8d` |
| License | Not stated in the release files. Check the repository, and ask the creator before sharing it. |
| Installed at | `resources/[jimathy]/jim-trains` |

## What it does

Trains on the map: metro and freight trains run on GTA's tracks, with station blips. Metro rides need a ticket from the machine at the station.

## How players use it

- Buy a metro ticket at a station ticket machine (charged to your bank), board, and you are seated for the ride. Press **G** to get off at the next station.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/getoffnext`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **G** - Get Off Next Stop

## Set up by this pack

- Ticket money is not paid into a `cityhall` society account (the pack has none); the fee simply leaves the economy.
- Fixed: the server now charges the configured ticket price. The original charged whatever price the player's game sent.
- Files replaced with the pack's version: `config.lua`, `server.lua`.

## Settings worth knowing

- Ticket price, blips and seating are in `config.lua`. Its creator notes that train syncing can drift on very busy servers (150+ players).

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `jim_bridge`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `jim-trains`): [the creator's GitHub issues](https://github.com/jimathy/jim-trains/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
