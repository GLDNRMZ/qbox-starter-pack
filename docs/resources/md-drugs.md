# md-drugs

> Part of the **Qbox Starter Pack**. This page explains how `md-drugs` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Mustachedom](https://github.com/Mustachedom) |
| Source | [github.com/Mustachedom/md-drugs](https://github.com/Mustachedom/md-drugs) |
| Version in this pack | commit `0e55a18676` |
| License | CC-BY-NC-SA-4.0 |
| Installed at | `resources/[mustache]/md-drugs` |
| Replaces | `qbx_drugs, qbx_weed and randol_meth` from Qbox's default recipe |

> **Note:** Non-commercial license: free to use on your server. If you sell anything on your server (Tebex perks, priority queue), read the license or ask the creator first.

## What it does

The drug trade: grow and process weed (blunts, edibles, dabs), cook meth, cocaine, crack and heroin, make LSD, XTC, shrooms, mescaline and lean, run oxy deliveries and pharmacy scams, then sell on corners, to wholesale buyers, a travelling merchant or by delivery. Higher reputation unlocks better product tiers and prices.

## How players use it

- Meth, cocaine and weed are made in GTA Online's biker labs (bob74_ipl loads them). Each drug has its own ingredient pick-ups, processing steps and skill checks; the creator's docs walk through each one.
- Corner sell: carry product, approach locals and sell. Police get an alert on ps-dispatch.
- Reputation per drug raises your tier, which unlocks stronger product and better prices.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/DrugRep`, `/cornersell`, `/newdealer`, `/offset`, `/testTroll`

## Set up by this pack

- Replaces qbx_drugs, qbx_weed and randol_meth: one system for all drugs, like md-jobs is for restaurants and bars.
- Police alerts go to ps-dispatch; animations use scully_emotemenu.
- Its ~240 items and images are added to ox_inventory. Its database tables are imported during install (its `DROP TABLE` is made safe).
- Its balloon props for whippits are installed as their own small resource, `ate_balloon`.
- The night-time Drug Dealer (gldnrmz-buyers) buys md-drugs' finished products too.
- Database tables imported during install: `mddrugs.sql`.
- Files replaced with the pack's version: `shared/config.lua`.

## Settings worth knowing

- **Non-commercial license** (CC-BY-NC-SA-4.0).
- Turn single drugs on or off in `shared/config.lua` (`Config.Drugs`). Recipes, locations and prices are in `shared/DrugData/`.
- Separate from the trap phone (sd-trapphone), which runs its own buy-and-bag supply chain.

Config files: `shared/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `md-drugs`): [the creator's GitHub issues](https://github.com/Mustachedom/md-drugs/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
