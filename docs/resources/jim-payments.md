# jim-payments

> Part of the **Qbox Starter Pack**. This page explains how `jim-payments` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [jimathy](https://github.com/jimathy) |
| Source | [github.com/jimathy/jim-payments](https://github.com/jimathy/jim-payments) |
| Version in this pack | commit `d05d8626c4` |
| License | Not stated in the release files. Check the repository, and ask the creator before sharing it. |
| Installed at | `resources/[jimathy]/jim-payments` |

## What it does

Payment terminals for businesses and receipts that pay commission.

## Set up by this pack

- `terminal` and `payticket` items added.
- Its own ATMs, bank counters and cashier peds are off: lwk_bank runs every ATM and bank. Job receipts cash in at the Pacific Bank window.
- `Banking = "renewed"` added to the config (lwk_bank answers Renewed-Banking's exports): business transfers read it, and the default config never set it.
- Item images from `images/` are copied into `ox_inventory/web/images`.
- Files replaced with the pack's version: `config.lua`.

## Settings worth knowing

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `jim_bridge`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `jim-payments`): [the creator's GitHub issues](https://github.com/jimathy/jim-payments/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
