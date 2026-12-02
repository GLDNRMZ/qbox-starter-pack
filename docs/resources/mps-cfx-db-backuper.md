# mps-cfx-db-backuper

> Part of the **Qbox Starter Pack**. This page explains how `mps-cfx-db-backuper` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Maximus7474](https://github.com/Maximus7474) |
| Source | [github.com/Maximus7474/mps-cfx-db-backuper](https://github.com/Maximus7474/mps-cfx-db-backuper) |
| Version in this pack | release `v1.0.0` |
| License | MIT |
| Installed at | `resources/[other]/mps-cfx-db-backuper` |

## What it does

Database backups made by the server itself: a full copy of your database saved as an `.sql` file, automatically every day.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/backup_database`, `/clear_kvp`, `/dump_kvp`, `/load_kvp`

## Set up by this pack

- Automatic backups are switched on: every day at **06:00 server time**. Backups older than 7 days are deleted, but the newest 3 are always kept.
- Files replaced with the pack's version: `config.lua`.

## Settings worth knowing

- Backups are saved in this resource's `backups/` folder. **Copy them somewhere off the server now and then**: a backup on the same machine does not help if that machine fails.
- Make one by hand any time from the txAdmin **Live Console**: `backup_database` (or `backup_database before_update` to name it).
- To restore, import the `.sql` file into an empty database with HeidiSQL or your host's phpMyAdmin.
- Change the time in `config.lua` (`Cron.Interval` is the hour, 0-23).

Config files: `config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `mps-cfx-db-backuper`): [the creator's GitHub issues](https://github.com/Maximus7474/mps-cfx-db-backuper/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
