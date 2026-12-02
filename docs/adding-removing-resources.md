# Adding and removing resources

## Removing a resource

1. Check its `PACK_README.md` for the **"Needs these resources"** section of *other* resources: search the `resources` folder's `PACK_README.md` files for its name. Libraries and bridges (ox_lib, community_bridge, bl_bridge, jim_bridge, sd_lib, ps_lib, PolyZone and the others started near the top of `server.cfg`) are used by many resources; leave them in.
2. Stop the server.
3. Delete (or move out) the resource's folder.
4. Start the server and read the console for errors.

Its items stay in `ox_inventory/data/items.lua`, which is harmless. Its database tables stay too; you can drop them if you are sure.

**Swapping a resource for another one** (for example a different phone or HUD): remove the old one first, then add the new one following its creator's install guide. Other resources may expect the old one; check their configs.

## Adding a resource

1. Read the resource's install guide. Make sure it supports **Qbox** (or QBCore, which Qbox's bridge covers in most cases) and **ox_inventory**.
2. Put its folder in its creator's folder, for example `resources/[randolio]/randol_newthing`, or in `resources/[other]` if you have nothing else from that creator. Every `[folder]` is started by `server.cfg`, so nothing else is needed there. For a creator you will add several resources from, make a new `[creator]` folder and add `ensure [creator]` at the end of the resource list in `server.cfg`.
3. Do its install steps:
   - **Items**: add them at the bottom of `resources/[ox]/ox_inventory/data/items.lua` in ox_inventory format, and copy its images to `resources/[ox]/ox_inventory/web/images`.
   - **Jobs**: add them to `resources/[qbx]/qbx_core/shared/jobs.lua`.
   - **SQL**: import its `.sql` file into your database (HeidiSQL, or the `mysql` command line).
4. Restart the server and read the console.

**Tip:** if a resource asks you to `ensure` it after something, add a plain `ensure resource_name` line at the end of the resource list in `server.cfg`. If it is a library other resources need, add it to the libraries list near the top instead.

## Paid or escrowed resources

They work like any other resource. Follow the creator's instructions. Never use leaked resources: they often contain backdoors, and Cfx.re can ban your server for them.
