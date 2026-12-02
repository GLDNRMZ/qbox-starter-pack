# ps-mdt

> Part of the **Qbox Starter Pack**. This page explains how `ps-mdt` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Project-Sloth](https://github.com/Project-Sloth) |
| Source | [github.com/Project-Sloth/ps-mdt](https://github.com/Project-Sloth/ps-mdt) |
| Version in this pack | release `3.1.4` |
| License | CC-BY-NC-SA-4.0 |
| Installed at | `resources/[projectsloth]/ps-mdt` |

> **Note:** Non-commercial license: free to use on your server. If you sell anything on your server (Tebex perks, priority queue), read the license or ask the creator first.

## What it does

The police MDT: profiles, reports, warrants, BOLOs, vehicles, evidence, cases and court.

## How players use it

- Officers press **F11** to open it while on duty.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/complaint`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **BACK** - cancel gizmo (discard changes)
- **LMENU** - snap current gizmo object to floor/surface
- **MOUSE_LEFT** - Selects the currently highlighted gizmo
- **Q** - toggle gizmo to be local to the entity instead of world
- **R** - Sets mode for the gizmo to rotation
- **RETURN** - close gizmo
- **S** - Sets mode for the gizmo to scale
- **W** - Sets mode of the gizmo to translation

## Set up by this pack

- Database tables imported during install: `sql/qbx.sql`.

## Settings worth knowing

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `ps_lib`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `ps-mdt`): [the creator's GitHub issues](https://github.com/Project-Sloth/ps-mdt/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
