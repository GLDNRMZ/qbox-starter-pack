# LNS_Housing

> Part of the **Qbox Starter Pack**. This page explains how `LNS_Housing` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [LumaNodeStudios](https://github.com/LumaNodeStudios) |
| Source | [github.com/LumaNodeStudios/LNS_Housing](https://github.com/LumaNodeStudios/LNS_Housing) |
| Version in this pack | commit `bbb18bbd70` |
| License | GPL-3.0 |
| Installed at | `resources/[other]/LNS_Housing` |
| Replaces | `qbx_properties` from Qbox's default recipe |

## What it does

Housing and real estate: starter apartments for every player, houses for sale or rent through a real estate job, furniture placement, power and climate in each home, lawns that grow and need mowing, upgradable locks, burglar alarms, doorbell cameras, a locksmith and police raids with a battering ram.

## How players use it

- **Starter apartment:** every player gets one at **WIWANG Apartments** (blip on the map), with its key in their inventory. Talk to the receptionist inside.
- **Buying or renting a house:** a real estate agent (job `realestate`, from City Hall) lists houses and drafts contracts on **`/housing`**, the agency tablet. Players sign paper contracts.
- **Inside a home:** furnish it, place storage and a wardrobe, manage power and keys from the property tablet.
- **Spare keys:** buy a blank key and have the locksmith in Davis (south Los Santos, map blip) cut it.
- **Police:** a battering ram breaks doors, and the police access tool opens locked storage.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/checkfurniture`, `/cleantrash`, `/cutpower`, `/droptrash`, `/migratenolag`, `/restorepower`, `/settrash`, `/takeshots`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **C** - Add/Remove Point
- **K** - Edit Point

## Set up by this pack

- Replaces qbx_properties. Qbox's own apartment picker at character creation is switched off (`startingApartment = false` in qbx_core), because this resource gives every player a starter apartment by itself.
- Its items (house key, blank key, push lawnmower, police access tool) and the battering ram weapon are added to ox_inventory, with images.
- `ensure yarn` was added to `server.cfg`: FXServer's built-in builder installs the Node packages its furniture photo tool needs, on first start.
- It creates its own database tables on first start.

## Settings worth knowing

- **Create houses in game** with `/createhouse` (admins), and starter apartment buildings with `/createapartment` / `/editapartment`. Everything else is in `shared/settings.lua`.
- Real estate jobs allowed to sell are set in `shared/settings.lua` (`Jobs = { 'realestate', ... }`). Qbox's `realestate` job is already in `jobs.lua`.
- `/takeshots` (admins) photographs furniture for the catalogue. Uploading those needs a key for Qbox CDN, Fivemanage or Cloudflare R2 in `shared/sv_settings.lua`. Not needed to play.
- The pack's first version of this resource is 1.0.0. Its creator marks the battering ram as experimental.

## Needs these resources

Removing any of these breaks this resource: `bob74_ipl`, `ox_doorlock`, `ox_target`, `screencapture`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `LNS_Housing`): [the creator's GitHub issues](https://github.com/LumaNodeStudios/LNS_Housing/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
