# lation_247robbery

> Part of the **Qbox Starter Pack**. This page explains how `lation_247robbery` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [iamlation](https://github.com/iamlation) |
| Source | [github.com/iamlation/lation_247robbery](https://github.com/iamlation/lation_247robbery) |
| Version in this pack | commit `1c0c34418c` |
| License | GPL-3.0 |
| Installed at | `resources/[other]/lation_247robbery` |
| Replaces | `qbx_storerobbery` from Qbox's default recipe |

## What it does

24/7 store robbery: pick the register lock, crack the back-office computer for the safe code, then empty the safe.

## How players use it

- Bring a **lockpick**, target a 24/7 register and pass the skill check. Registers pay dirty money (`black_money`).
- Find the code on the computer in the back, then open the safe for a bigger payout.
- Wash dirty money at the money wash (randol_moneywash).

## Set up by this pack

- Replaces qbx_storerobbery.
- Police alerts go to ps-dispatch, for the pack's police jobs (police, bcso, sasp).
- Files replaced with the pack's version: `config/shared.lua`.

## Settings worth knowing

- Rewards, cooldowns, the minimum number of police online (default 0) and the skill checks are in `config/shared.lua`.

Config files: `config/client.lua`, `config/icons.lua`, `config/server.lua`, `config/shared.lua`, `data/default.lua`, `data/fmshop.lua`, `data/gabz.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `lation_247robbery`): [the creator's GitHub issues](https://github.com/iamlation/lation_247robbery/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
