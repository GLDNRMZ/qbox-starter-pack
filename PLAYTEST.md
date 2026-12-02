# Play-test checklist

Run through this on a fresh install before each release. Note anything that fails with the **first** console error (server console and F8).

## Install
- [ ] txAdmin deploys the recipe with no failed task.
- [ ] Server starts; no red errors in the console after startup settles. Note any warnings.
- [ ] `bl_bridge` reports Qbox (not ox_core) on start.

## New character
- [ ] Character creation and appearance editor work; the new character spawns, has a `house_key`, and can enter their starter apartment at WIWANG Apartments (LNS_Housing).
- [ ] Real estate: as `realestate`, `/housing` opens; an admin can `/createhouse`; buying a house works. Console shows LNS_Housing's Node packages installed by yarn (first start only).
- [ ] Spawned with `phone_black`, `id_card`, `driver_license`, water, sandwiches.
- [ ] Using the ID card fills in name/photo and shows it to nearby players.
- [ ] **F1** opens sd-phone. Messages and calls between two players work. (Photos only with a Fivemanage key.)
- [ ] `/tutorial` runs and can be skipped.
- [ ] **Z** radial menu, **F10** multijob, **Left Alt** targeting, **Tab** inventory, **F2** hotbar.

## Qbox basics
- [ ] City Hall: get an ID card / licence (goes through the `qbx_idcard` shim to bl_idcard).
- [ ] Buy a car at the dealership, store and take it out at a garage, keys work (**L**).
- [ ] Fuel, seatbelt (**B**), vehicle menu (**End**).
- [ ] Bank / ATM (lwk_bank): get a card, set a PIN, use an ATM. A police/EMS boss sees the job account. jim-payments receipts cash in at the Pacific Bank window. A sale at the dealership pays the dealership account.
- [ ] Customs (bl_customs) charges at public shops and is free for police at Mission Row. Car wash (randol_carwash) charges $50.
- [ ] Businesses (md-jobs): `setjob <id> vu 3`, then at the Vanilla Unicorn buy ingredients, make a cocktail, use the till, open the boss menu from the till and hire a second player. Catering spawns the van. Same at Tequi-la-la (pour beer, till, boss menu).
- [ ] Fuel (lc_fuel): refuel at a pump (pick type, pay, nozzle), charge an electric car at a charger, buy a jerry can. A Randolio job vehicle spawns with fuel (pack_fuelstate bridge). Admin menu refuel works.
- [ ] 24/7 robbery (lation_247robbery): lockpick a register (ps-dispatch alert), computer code, safe. Dirty money washes at the money wash.
- [ ] Crash two cars: both players see the same dents (VehicleDeformation).
- [ ] Civilian jobs: hunting (buy knife + musket, skin, sell for cash), lumberjack (rent van, chop, sell), IT repair (part from Digital Den), food delivery, car delivery (keys work), parcel delivery (ox_target pick-up pays).
- [ ] Eating a sandwich while sitting keeps you seated (jim-consumables). Mechanic job vehicles at Benny's (jim-jobgarage).
- [ ] Item images show for items from every category (phone, mining, bar drinks, chairs, fishing, trash).

## Jobs
- [ ] Pizza, newspaper (newspaper throwable works), city worker, trucking, cargo.
- [ ] Mining: buy pickaxe, mine, smelt; sell jewellery at the gldnrmz-buyers pawn shop.
- [ ] Recycling, fishing (and the Del Perro fish buyer), housekeeper, greenskeeper.
- [ ] Hold two jobs and switch with **F10**.

## Police / EMS
- [ ] Police: on duty, MRPD doors lock/unlock for police only, MDT (**F11**), radar, tape, fingerprint (`policetablet`), dispatch alerts arrive from robberies.
- [ ] Police starter kit (`pdstarterbox`, give it as admin) opens for police only.
- [ ] EMS: revive, pulse check. With no EMS on duty: `/help` brings the AI ambulance; Grandma revives.

## Crime
- [ ] Store robbery, house robbery (bl_houserobbery), parcel theft, pickpocket, car heist, money wash. Rob a local at gunpoint (xt-robnpcs).
- [ ] Drugs (md-drugs): meth lab (biker interior via bob74_ipl), coke, weed harvest and blunts, corner selling to NPCs, a delivery. Dispatch alerts reach police.
- [ ] Police: taser runs out and reloads with cartridges from the armoury; lights (Q), siren (G) and horn (E) in a police car; night vision (F5) with goggles on.
- [ ] Trains run (jim-trains): buy a metro ticket at a station, ride, press G to get off.
- [ ] Emergency vehicle lights and sirens work (Renewed-Sirensync: Q lights, G siren, E horn). Before 0.1.17 its config did not load.
- [ ] Buy a Kurkakola or Twerks at a 24/7 and use it (jim-consumables).
- [ ] First join downloads the game build 3570 data once; the Money Fronts cars (e.g. `hardy`, `l352`) spawn from the dealership or `/car`. F8 shows no `gameName` warnings.
- [ ] Weapons show on your back; carrying a stolen TV plays the carry animation. Metal detecting at Vespucci Beach. Anchor a boat (J).
- [ ] Dumpster diving gives loot with images; sell trash to a homeless ped.
- [ ] Drug dealer (night) buys drugs; pawn shop buys robbery loot.
- [ ] Trap phone, vehicle hacking, hostage.

## Activities and the rest
- [ ] Skydiving, car meet interior loads, ghost hunting camera, claw machine prizes, boombox.
- [ ] Rent a car at the Strawberry Ave rental desk (pickle_rental): keys work, then return it at the desk and get the deposit back.
- [ ] Chairs, sitting, `/me`, signs, self storage, gun racks, notes, elevators.
- [ ] Admin: `/admin` (ps-adminmenu), sd-itemspawner.

## After a restart
- [ ] Characters, items, vehicles, doors and placed objects persist.
