# sws-report

> Part of the **Qbox Starter Pack**. This page explains how `sws-report` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [SwisserDev](https://github.com/SwisserDev) |
| Source | [github.com/SwisserDev/sws-report](https://github.com/SwisserDev/sws-report) |
| Version in this pack | release `v2.0.0` |
| License | MIT |
| Installed at | `resources/[other]/sws-report` |

## What it does

Player reports and staff support: players open a report, staff pick it up from a queue and chat with the player, then teleport, heal, revive, spectate, freeze or kick them from the same window.

## How players use it

- Players type **`/report`**, pick a category and describe the problem. Replies show up in the same window.
- Staff type `/report` too and get the **Admin Panel** tab with the queue.

## Set up by this pack

- Staff groups are switched on. In `permissions.cfg`, `group.mod` gets moderator access (reports, chat, teleport, heal, spectate) and `group.admin` also gets delete, freeze, kick, inventory editing and statistics.
- Screenshots use the pack's `screencapture` resource. Notifications use ox_lib.
- Database tables imported during install: `sql/install.sql`.
- Files replaced with the pack's version: `config/main.lua`.

## Settings worth knowing

- **Make someone staff:** `add_principal identifier.fivem:THEIR_ID group.mod` (or `group.admin`) in `permissions.cfg`, then restart.
- Discord logging, screenshots and voice messages to Discord need a webhook: set `Config.Discord.enabled = true` and `webhook` in `config/main.lua`.

Config files: `config/main.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `sws-report`): [the creator's GitHub issues](https://github.com/SwisserDev/sws-report/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
