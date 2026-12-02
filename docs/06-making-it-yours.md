# 6. Making it yours

The pack gives you a working server. What makes it *your* server is up to you: the maps, the cars, which doors lock, how gangs work, what things cost. This page shows where each of those lives.

One habit first: **change one thing, restart, and read the console.** When something breaks, you will know what did it.

## Keep your own resources separate

Put everything you add in its own folder, so you always know what is yours and what came with the pack:

1. Create `resources/[local]`.
2. Add `ensure [local]` as the **last** line of the resource list in `server.cfg`.
3. Put your maps, cars and scripts in there. Sub-folders are fine: `[local]/[maps]`, `[local]/[cars]`.

Resources in `[local]` start after everything else, so anything they need is already running.

## Name and branding

| What | Where |
|---|---|
| Name in the server list, description, tags, banner | The Cfx.re portal: <https://portal.cfx.re/servers> |
| Loading screen: name, text, colours, tips, links | `resources/[other]/nv_loadingscreen/html/config.js` |
| Server name shown in game | `resources/[qbx]/qbx_core/config/shared.lua` (`serverName`) |
| Logo on the HUD | `resources/[other]/cx-hud/config.lua`: put an image link in `Config.Logo.url`, set `logo = true` in `Config.DefaultVisible` |
| Bank name and colours | In game, as admin: `/bankconfig` |
| Discord link and welcome message | `pack.cfg` |

## Maps and interiors (MLOs)

Custom buildings and interiors ("MLOs") are the biggest visual upgrade, and the most personal choice, so the pack ships none.

- Drop the MLO's folder into `resources/[local]/[maps]` and restart. Most MLOs need nothing else; read the one you download.
- **Mind the size.** Players download every map on their first join. A few large MLOs can add minutes of loading for new players on a small host.
- **Watch for clashes.** Two maps for the same spot will overlap. Some MLOs also need a line turned off in `bob74_ipl` (their readme says so).
- **Turning an interior into a business:** md-jobs already has ready-made setups for Burger Shot, Bean Machine, Pop's Diner, Limey's, uWu Café, Pizza This and more, each made for a specific MLO. Install that MLO, then follow "Adding more businesses later" in `resources/[mustache]/md-jobs/PACK_README.md`.

## Vehicles

Every GTA vehicle is already in the dealership. To add your own:

1. Put the car's folder in `resources/[local]/[cars]` (most car downloads say "FiveM ready" and include an `fxmanifest.lua`).
2. Add it to `resources/[qbx]/qbx_core/shared/vehicles.lua`, copying an existing entry. `model` is the spawn name. `category` and `price` decide which dealership sells it and for how much.
3. **Police and EMS cars:** add them to the job's vehicle list. Police: `authorizedVehicles` in `resources/[qbx]/qbx_police/config/client.lua`. Other jobs: `resources/[jimathy]/jim-jobgarage/shared/locations.lua`.

Same warning as maps: every car is downloaded by every player. Lore-friendly cars (no real brands) avoid copyright trouble.

## Doors

Only Mission Row police station has locked doors out of the box. To lock more, stand by a door as an admin and type **`/doorlock`**: you pick the door, who can open it (a job, an item, a code) and whether it starts locked. Doors are saved in the database, so they survive restarts and updates.

## Jobs and gangs

| What | Where |
|---|---|
| Jobs, ranks and pay | `resources/[qbx]/qbx_core/shared/jobs.lua` |
| Gangs and ranks | `resources/[qbx]/qbx_core/shared/gangs.lua` |
| Jobs anyone can take at City Hall | `resources/[qbx]/qbx_cityhall/config/shared.lua` (`employment`) |
| Boss menu locations (hire, fire, business account) | `resources/[qbx]/qbx_management/config/server.lua` |
| Restaurants and bars | md-jobs (see above) |
| Job vehicle garages | `resources/[jimathy]/jim-jobgarage/shared/locations.lua` |

After adding a job, give its first boss the job from the txAdmin Live Console (`setjob <id> <job> <rank>`); they can hire everyone else.

## Prices and economy

| What | Where |
|---|---|
| Starting money | `resources/[qbx]/qbx_core/config/server.lua` |
| Job pay | `jobs.lua` (above) |
| Shops | `resources/[other]/ef_shops/config/shop_items.lua` |
| Fuel prices | `resources/[other]/lc_fuel/config.lua` |
| Bank fees, loans, interest | `/bankconfig` in game |
| Drug prices and recipes | `resources/[mustache]/md-drugs/shared/DrugData/` |
| What criminals can sell, and for how much | `resources/[gldnrmz]/gldnrmz-buyers/config.lua` |

Each resource's `PACK_README.md` lists its own settings.

## Items

New items go at the bottom of `resources/[ox]/ox_inventory/data/items.lua`, with a picture of the same name in `resources/[ox]/ox_inventory/web/images`. See [adding and removing resources](adding-removing-resources.md).

## Before you charge money for anything

A few resources are **non-commercial**: ps-mdt, ps-adminmenu, md-drugs, md-metaldetecting and tr-lumberjack, among others. Each `PACK_README.md` shows its license, and [CREDITS.md](../CREDITS.md) lists them all. If you sell anything on your server (Tebex perks, priority queue), read those licenses or ask the creator first.

Back to: [4. First steps](04-first-steps.md) · Problems: [troubleshooting](troubleshooting.md)
