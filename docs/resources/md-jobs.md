# md-jobs

> Part of the **Qbox Starter Pack**. This page explains how `md-jobs` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Mustachedom](https://github.com/Mustachedom) |
| Source | [github.com/Mustachedom/md-jobs](https://github.com/Mustachedom/md-jobs) |
| Version in this pack | commit `863d0fb097` |
| License | GPL-3.0 |
| Installed at | `resources/[mustache]/md-jobs` |

## What it does

Player-run businesses: hireable jobs at the **Vanilla Unicorn** (cocktail bar) and **Tequi-la-la** (rock bar), with crafting stations, ingredient stores, tills, stashes, NPC catering orders and an after-hours shop.

## How players use it

- **Staff:** clock in, make drinks at the bar stations (Vanilla Unicorn: cocktails, coffee and ice from ingredients bought behind the bar; Tequi-la-la: draught beers), and sell them at the till.
- **Catering:** from the till, take a big NPC order, collect the catering van, deliver it and earn a commission.
- **Customers:** when nobody is working, an NPC by the door runs the after-hours shop.
- **Managers:** hire, fire, promote and manage the business account from the boss menu at the till.

## Set up by this pack

- Runs the two businesses that are set in GTA's own interiors. md-jobs' other locations, Burger Shot included, need custom interiors (MLOs), so they are off. md-jobs is the pack's one system for restaurants and bars.
- Jobs `vu` and `tequilala` added to `jobs.lua` (4 ranks each; the top rank is the boss).
- Its drink and ingredient items and images are added to ox_inventory.
- Fixed in its location files: both catering vans were filed under the wrong key, so catering could not spawn a van, and Tequi-la-la's tills used the wrong key, so it had no till or boss menu.
- Set to Qbox mode; business money goes through the bank (lwk_bank). Cocktails use scully_emotemenu's Bartender emote.
- Database tables imported during install: `mdjobs.sql`.
- Files replaced with the pack's version: `fxmanifest.lua`, `server/unusedLocations.lua/tequilala_base.lua`, `server/unusedLocations.lua/vu_base.lua`, `shared/config.lua`.

## Settings worth knowing

- **Give a business its first manager:** in the txAdmin Live Console, `setjob <player id> vu 3` (or `tequilala 3`). The manager then hires everyone else from the till.
- Recipes, prices, stations and catering are in `server/unusedLocations.lua/vu_base.lua` and `tequilala_base.lua`. Its own settings are in `shared/config.lua`.
- **Adding more businesses later:** md-jobs has ready-made Bean Machine, Pop's Diner, Limey's, uWu Café, Pizza This and more in `server/unusedLocations.lua/`. Each needs its custom interior (MLO) installed, then the file added to `fxmanifest.lua` and its items from `items/`.

Config files: `shared/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `md-jobs`): [the creator's GitHub issues](https://github.com/Mustachedom/md-jobs/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
