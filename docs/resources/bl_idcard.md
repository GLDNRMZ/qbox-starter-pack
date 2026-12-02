# bl_idcard

> Part of the **Qbox Starter Pack**. This page explains how `bl_idcard` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Byte-Labs-Studio](https://github.com/Byte-Labs-Studio) |
| Source | [github.com/Byte-Labs-Studio/bl_idcard](https://github.com/Byte-Labs-Studio/bl_idcard) |
| Version in this pack | release `v2.0.0` |
| License | GPL-3.0 |
| Installed at | `resources/[bytelabs]/bl_idcard` |
| Replaces | `qbx_idcard` from Qbox's default recipe |

## What it does

Physical ID cards and licences with the character's photo, shown in hand.

## How players use it

- Use your ID card item to show it to people nearby.
- New cards fill in your details and photo the first time you use them.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/closeidcard`, `/giveidcard`, `/idcardcleanup`, `/idcardphoto`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **G**

## Set up by this pack

- Replaces qbx_idcard. A small pack resource named `qbx_idcard` forwards Qbox's calls (City Hall) to bl_idcard.
- Items and images added; its database tables are imported.
- Database tables imported during install: `sql/schema.sql`.

## Settings worth knowing

Config files: `configs/client.lua`, `configs/server.lua`, `configs/shared.lua`

## Needs these resources

Removing any of these breaks this resource: `bl_bridge`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `bl_idcard`): [the creator's GitHub issues](https://github.com/Byte-Labs-Studio/bl_idcard/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
