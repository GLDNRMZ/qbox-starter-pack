# lwk_bank

> Part of the **Qbox Starter Pack**. This page explains how `lwk_bank` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [lwkjacob](https://github.com/lwkjacob) |
| Source | [github.com/lwkjacob/lwk_bank](https://github.com/lwkjacob/lwk_bank) |
| Version in this pack | release `v1.5.0` |
| License | GPL-3.0 |
| Installed at | `resources/[other]/lwk_bank` |
| Replaces | `Renewed-Banking` from Qbox's default recipe |

## What it does

The bank: an animated 3D interface at every bank counter and ATM, debit cards with PINs, savings goals with interest, loans with a credit score, bills, shared and business accounts, receipts and transfers.

## How players use it

- Walk up to a bank counter (Fleeca, Pacific Standard) or any ATM and use **Left Alt**.
- ATMs need a bank card: get one at a bank counter, then set its PIN.
- Job bosses manage their business account at the bank.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/atm`, `/bank`, `/bankadmin`, `/bankconfig`, `/bankimport`, `/bankpin`, `/bankscore`, `/bankunfreeze`

## Set up by this pack

- Replaces Renewed-Banking. It answers Renewed-Banking's exports, so Qbox's job accounts (police, EMS, dealership), sd-phone, jim-payments and the other scripts set to "Renewed" keep working with it.
- jim-payments' own ATMs and bank counters are off, so each ATM has one bank.
- `bank_card` and `bank_receipt` items added. Their images load from this resource.
- Admins get `/bankconfig` and the bank admin commands through `add_ace group.admin lwk_bank.admin allow` in `permissions.cfg`.
- Its database tables are imported during install.
- Database tables imported during install: `sql/install.sql`.

## Settings worth knowing

- **`/bankconfig`** (admins) changes almost every setting in game: name, colour, card fees, loan plans, interest. Those changes are saved in the database and win over `config/config.lua`.
- A player's main balance is their Qbox bank money, so salaries and purchases show up here automatically.
- GPL-3.0, unlike Renewed-Banking, which is non-commercial.

Config files: `config/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `lwk_bank`): [the creator's GitHub issues](https://github.com/lwkjacob/lwk_bank/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
