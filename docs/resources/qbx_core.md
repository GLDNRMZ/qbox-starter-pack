# qbx_core

> Part of the **Qbox Starter Pack**. This page explains how `qbx_core` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [qbox-project](https://github.com/qbox-project) |
| Source | [github.com/qbox-project/qbx_core](https://github.com/qbox-project/qbx_core) |
| Version in this pack | commit `5e43f63e9c` |
| License | GPL-3.0 |
| Installed at | `resources/[qbx]/qbx_core` |

## What it does

The Qbox framework core: characters, jobs, gangs, money, permissions and the qb-core compatibility bridge many pack resources rely on.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/addjob`, `/addpermission`, `/car`, `/changejob`, `/cleanplayergroups`, `/closeserver`, `/convertjobs`, `/convertqbinventory`, `/convertqbitems`, `/deletechar`, `/dv`, `/gang`, `/givemoney`, `/id`, `/job` and 13 more (mostly admin/debug)

## Set up by this pack

- `config/shared.lua`: new characters start with a black sd-phone, a blank ID card and driver's licence (bl_idcard fills them in the first time they are used), plus water and sandwiches.
- `shared/jobs.lua`: Qbox's jobs plus the Vanilla Unicorn and Tequi-la-la jobs (md-jobs). Qbox's hot dog job is removed, since no script in the pack runs it.
- `server.cfg` allows 3 jobs per player for randol_multijob.
- Database tables imported during install: `qbx_core.sql`.
- Files replaced with the pack's version: `config/client.lua`, `config/server.lua`, `config/shared.lua`, `shared/jobs.lua`.

## Settings worth knowing

- Starting money, character slots and spawn are in `config/server.lua` and `config/shared.lua`.
- Give yourself admin with txAdmin, or `/addpermission <id> admin`.

Config files: `config/client.lua`, `config/queue.lua`, `config/server.lua`, `config/shared.lua`, `data/nationalities.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `qbx_core`): [the creator's GitHub issues](https://github.com/qbox-project/qbx_core/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
