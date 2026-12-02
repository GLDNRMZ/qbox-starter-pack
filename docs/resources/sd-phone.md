# sd-phone

> Part of the **Qbox Starter Pack**. This page explains how `sd-phone` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [Samuels-Development](https://github.com/Samuels-Development) |
| Source | [github.com/Samuels-Development/sd-phone](https://github.com/Samuels-Development/sd-phone) |
| Version in this pack | release `v1.1.2` |
| License | GPL-3.0 |
| Installed at | `resources/[samuel]/sd-phone` |

## What it does

The pack's phone: calls, messages, mail, maps, banking, photos, social apps, garages, services, racing, games and more. It replaces Qbox's default npwd phone.

## How players use it

- Press **F1** (or use a phone item) to open the phone. Players can rebind it in Settings > Key Bindings > FiveM.
- New characters start with a black phone. More colours are sold at the Digital Den phone stores.
- The Racing app unlocks with a `racing_usb` item.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/answerPhoneCall`, `/appunlock`, `/birdyverify`, `/cctvplace`, `/cherryseed`, `/cherryseedwipe`, `/delphone`, `/endPhoneCall`, `/fakecall`, `/fakering`, `/fold`, `/garagediag`, `/givesim`, `/importtracks`, `/mapcal` and 20 more (mostly admin/debug)

## Set up by this pack

- All 164 phone items (every colour and design), the phone case and the racing USB are in items.lua, from sd-phone's official item list.
- Item images from `images/` are copied into ox_inventory.

## Settings worth knowing

- **Camera, Photos and Voice Memos need a free Fivemanage Media token**: set `sd_fivemanage_key` in `pack.cfg` (see docs/05-optional-keys.md).
- **Back up the `.secret` file** in this folder. sd-phone creates it on first start to encrypt saved passwords; losing it forces every phone account through a password reset.
- Video calls between players on different networks need a TURN server (optional, Cloudflare's is free).
- Also answers to the lb-phone, qb-phone and other phone export names, so scripts written for those phones work.

Config files: `configs/accounts.lua`, `configs/apps.lua`, `configs/banking.lua`, `configs/birdy.lua`, `configs/bluetooth.lua`, `configs/bodycam.lua`, `configs/calendar.lua`, `configs/callrec.lua`, `configs/cases.lua`, `configs/casino.lua`, `configs/cctv.lua`, `configs/celltowers.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `sd-phone`): [the creator's GitHub issues](https://github.com/Samuels-Development/sd-phone/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
