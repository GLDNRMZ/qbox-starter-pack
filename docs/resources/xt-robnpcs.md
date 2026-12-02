# xt-robnpcs

> Part of the **Qbox Starter Pack**. This page explains how `xt-robnpcs` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [xT-Development](https://github.com/xT-Development) |
| Source | [github.com/xT-Development/xt-robnpcs](https://github.com/xT-Development/xt-robnpcs) |
| Version in this pack | commit `61d5842653` |
| License | Not stated in the release files. Check the repository, and ask the creator before sharing it. |
| Installed at | `resources/[xt]/xt-robnpcs` |

## What it does

Rob locals at gunpoint: aim at a pedestrian, they put their hands up (or run, or fight back), and you take their cash and valuables.

## How players use it

- Aim an allowed weapon at a local and target them to rob them. Some will run or fight; police may get called.

## Set up by this pack

- Police (all three departments) and EMS cannot rob locals. Needs Renewed-Lib (in `[libs]`).
- Files replaced with the pack's version: `configs/shared.lua`.

## Settings worth knowing

- Payouts, loot, cooldowns, chances and the minimum police online (default 0) are in `configs/`.

Config files: `configs/client.lua`, `configs/server.lua`, `configs/shared.lua`

## Needs these resources

Removing any of these breaks this resource: `Renewed-Lib`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `xt-robnpcs`): [the creator's GitHub issues](https://github.com/xT-Development/xt-robnpcs/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
