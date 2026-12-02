# jg-stress-addon

> Part of the **Qbox Starter Pack**. This page explains how `jg-stress-addon` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [jgscripts](https://github.com/jgscripts) |
| Source | [github.com/jgscripts/jg-stress-addon](https://github.com/jgscripts/jg-stress-addon) |
| Version in this pack | commit `7599c7bb9c` |
| License | None stated. The code is Qbox's qbx_hud stress system (qbx_hud has no license file either), packaged by JG Scripts, who ask that the Qbox project is credited |
| Installed at | `resources/[standalone]/jg-stress-addon` |

## What it does

Stress: Qbox's stress system (from qbx_hud) as its own resource. Shooting and fast driving without a seatbelt raise stress, and high stress blurs and shakes the screen.

## How players use it

- Stress shows as a ring on the HUD once it is above 5.
- Eat, drink, smoke or use relaxing items to lower it.

## Set up by this pack

- It takes Qbox's stress events (`hud:server:GainStress` / `RelieveStress`), so robberies, carjacking and food that change stress keep working. Qbox saves stress with the character.

## Settings worth knowing

- Settings are in `config/config.lua`: stress chance when shooting, speed limits, screen effects, and `WhitelistedJobs` (police get no stress by default).
- The code is Qbox's (from qbx_hud), packaged by JG Scripts. Credit goes to the Qbox project.

Config files: `config/config.lua`

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `jg-stress-addon`): [the creator's GitHub issues](https://github.com/jgscripts/jg-stress-addon/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
