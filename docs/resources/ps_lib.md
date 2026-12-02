# ps_lib

> Part of the **Qbox Starter Pack**. This page explains how `ps_lib` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Project-Sloth](https://github.com/Project-Sloth) |
| Source | [github.com/Project-Sloth/ps_lib](https://github.com/Project-Sloth/ps_lib) |
| Version in this pack | commit `03ef1861d3` |
| License | CC-BY-NC-SA-4.0 |
| Installed at | `resources/[libs]/ps_lib` |

> **Note:** Non-commercial license: free to use on your server. If you sell anything on your server (Tebex perks, priority queue), read the license or ask the creator first.

## What it does

Project Sloth's library, required by ps-mdt.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/coordGrab`, `/hideDrawText`, `/testCircle`, `/testContext`, `/testCopyClipboard`, `/testDrawText`, `/testMaze`, `/testNotify`, `/testScrambler`, `/testThermite`, `/testVarHack`, `/testanput`

## Set up by this pack

- Banking set to "Renewed", which the pack's bank (lwk_bank) answers, and emotes to scully_emotemenu (the defaults expect qb-banking and rpemotes).
- Database tables imported during install: `modules/ORM/server/orm.sql`.
- Files replaced with the pack's version: `Config.lua`.

## Settings worth knowing

- On start it prints "Vehicle Keys Module Loaded: MrNewb Vehicle Keys". That is a wrong label in ps_lib: the module it loads uses qb-vehiclekeys events, which qbx_vehiclekeys answers.

Config files: `Config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `ps_lib`): [the creator's GitHub issues](https://github.com/Project-Sloth/ps_lib/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
