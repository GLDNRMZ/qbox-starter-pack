# cx-hud

> Part of the **Qbox Starter Pack**. This page explains how `cx-hud` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [JustCxsper](https://github.com/JustCxsper) |
| Source | [github.com/JustCxsper/cx-hud](https://github.com/JustCxsper/cx-hud) |
| Version in this pack | commit `f397af6d76` |
| License | GPL-3.0 |
| Installed at | `resources/[standalone]/cx-hud` |
| Replaces | `qbx_hud` from Qbox's default recipe |

## What it does

The on-screen HUD: a player card (name, ID, job, cash, voice), health, armour, hunger, thirst and stress rings, a square minimap with street names, compass and clock, a speedometer with RPM, gear, fuel and engine, turn signals, and a weapon and ammo display.

## How players use it

- **`/hud`** opens the settings: show or hide each part, switch MPH/KMH, and click **Edit Layout** to drag the HUD pieces where you want them. Settings are saved per player.
- In a vehicle: **Left / Right arrow** for turn signals, **Down arrow** for hazards (rebind in Settings > Key Bindings > FiveM).
- The belt indicator shows your seatbelt (**B**, from qbx_seatbelt) or racing harness.

## Commands and keys

Commands found in the code (some are admin-only or need a job): `/cx_resetdefault`, `/cxhud_hazards`, `/cxhud_indicator_left`, `/cxhud_indicator_right`

Default keys (players can rebind them in Settings > Key Bindings > FiveM):

- **DOWN** - Vehicle hazards
- **LEFT** - Vehicle indicator: left
- **RIGHT** - Vehicle indicator: right

## Set up by this pack

- Replaces qbx_hud.
- cx-hud's own seatbelt is turned off so it does not clash with qbx_seatbelt on **B**. Its belt indicator shows qbx_seatbelt's state instead.
- Stress (gained from shooting, speeding without a belt and robberies, lowered by eating, smoking and similar) comes from jg-stress-addon.
- GTA's own vehicle-name popup is hidden (in qbx_smallresources), since the HUD shows it.
- The creator's logo is removed. The logo slot stays empty until you set your own image URL.
- Files replaced with the pack's version: `client/seatbelt.lua`, `client/vehicle.lua`, `config.lua`.

## Settings worth knowing

- Colours, warning levels and which parts are shown by default are in `config.lua` (`Config.Colors`, `Config.DefaultVisible`). Set an option in `Config.MenuOptions` to `false` to stop players from changing it.
- Your own logo: put an `https://` image URL in `Config.Logo.url` and set `logo = true` in `Config.DefaultVisible`.
- On start it checks GitHub for a newer version and prints a notice in the server console. The pack pins a tested version, so you can ignore that.

Config files: `config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `cx-hud`): [the creator's GitHub issues](https://github.com/JustCxsper/cx-hud/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
