# qbx_smallresources

> Part of the **Qbox Starter Pack**. This page explains how `qbx_smallresources` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [qbox-project](https://github.com/qbox-project) |
| Source | [github.com/qbox-project/qbx_smallresources](https://github.com/qbox-project/qbx_smallresources) |
| Version in this pack | commit `2d295d2155` |
| License | GPL-3.0 |
| Installed at | `resources/[qbx]/qbx_smallresources` |

## What it does

Many small gameplay features: consumables, crouch (**K**), cruise control, AFK kick, no NPC dispatch, tackling, vehicle push, recoil and more.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/clip`, `/delclip`, `/editor`, `/record`, `/saveclip`, `/staticemitters`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **E** - Interact with an elevator
- **E** - Tackle
- **E** - first keybind to push vehicle
- **K** - Crouch
- **LSHIFT** - second keybind to push vehicle
- **Y**

## Set up by this pack

- Files replaced with the pack's version: `qbx_consumables/server.lua`, `qbx_hudcomponents/config.lua`.

## Settings worth knowing

- Each feature has its own folder and config.

Config files: `qbx_consumables/config.lua`, `qbx_disableservices/config.lua`, `qbx_entitiesblacklist/config.lua`, `qbx_hudcomponents/config.lua`, `qbx_ignore/config.lua`, `qbx_recoils/config.lua`, `qbx_staticemitters/config.lua`

## Needs these resources

Removing any of these breaks this resource: `qbx_core`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `qbx_smallresources`): [the creator's GitHub issues](https://github.com/qbox-project/qbx_smallresources/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
