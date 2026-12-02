# jim-jobgarage

> Part of the **Qbox Starter Pack**. This page explains how `jim-jobgarage` is set up in the pack. The creator's own README is in the same folder.

| | |
|---|---|
| Creator | [jimathy](https://github.com/jimathy) |
| Source | [github.com/jimathy/jim-jobgarage](https://github.com/jimathy/jim-jobgarage) |
| Version in this pack | commit `03bdda8f4a` |
| License | Not stated in the release files. Check the repository, and ask the creator before sharing it. |
| Installed at | `resources/[jimathy]/jim-jobgarage` |

## What it does

Job vehicle garages: on-duty workers take out and return job vehicles at a parking stand, with liveries, extras, colours and items in the trunk set per vehicle.

## How players use it

- Mechanics: use the parking stand at Benny's to take out a van, tow truck or flatbed. Return it at the same stand.

## Set up by this pack

- Only the mechanic garage is set up. The creator's police and EMS examples are removed, because those jobs already have vehicle garages in qbx_police and qbx_ambulancejob.
- Fuel set to ox_fuel.
- Files replaced with the pack's version: `config.lua`, `shared/locations.lua`.

## Settings worth knowing

- **Add garages for other jobs** in `shared/locations.lua`: a job name, a spawn point, a parking stand and a list of vehicles. The comments at the top of the file explain every option.

Config files: `config.lua`

## Needs these resources

Removing any of these breaks this resource: `jim_bridge`.

## Getting help

- Something wrong **inside the resource** (a bug, an error naming `jim-jobgarage`): [the creator's GitHub issues](https://github.com/jimathy/jim-jobgarage/issues) or their Discord (linked in their README).
- Something wrong with **how the pack set it up** (missing item, wrong config): [the Qbox Starter Pack's issues](https://github.com/GLDNRMZ/qbox-starter-pack/issues).
- First check `docs/troubleshooting.md` in your server folder.
