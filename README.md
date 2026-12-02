# Qbox Starter Pack

A free, ready-to-play FiveM roleplay server built on [Qbox](https://qbox.re) and the Overextended (ox) resources, with around 140 free community resources already installed, connected and configured.

You bring a computer to run it on and a free Cfx.re license key. The pack does the rest: it downloads every resource, sets up the database, adds every item and job, and gives you a server you can join and play on.

## What you get

- **Qbox core**: characters, jobs, money, inventory (ox_inventory), targeting (ox_target), garages, dealerships, police, EMS, mechanics, City Hall, robberies and Qbox's other default resources.
- **Housing and banking**: starter apartments for every player, houses sold and rented through a real estate job, furniture, power, lawns and police raids (LNS_Housing), and a full bank with cards, ATMs, savings, loans and business accounts (lwk_bank).
- **A full phone and tablet** (sd-phone): calls, messages, photos, banking, maps, garages, social apps, racing and more.
- **Police and EMS tools**: dispatch (ps-dispatch), MDT (ps-mdt), radar, police tape, fingerprint scanner, reloadable tasers, night vision and thermal goggles, proper lights and siren controls, pulse checks, an AI paramedic and Grandma's backwoods revives.
- **Legal jobs**: pizza, newspaper, food, parcel and car delivery, city worker, trucking, cargo, mining and jewellery crafting, recycling, fishing, hunting, lumberjack, IT repair, house cleaning, greenskeeper, plus Qbox's own.
- **Businesses to work at**: the Vanilla Unicorn and Tequi-la-la bars (hire staff, make and sell drinks, take catering orders, all run by md-jobs), mechanic shops, real estate and the car dealership.
- **Crime**: a full drug trade (md-drugs: weed, coke, crack, heroin, meth, LSD, XTC, shrooms, lean and pills, with corner selling, deliveries and wholesale), store, car, submarine and house heists, robbing locals at gunpoint, parcel theft, pickpocketing, money washing, vehicle hacking, exporting, a trap phone business, hostages, dumpster diving, graffiti (peak-sprays) and a fence to sell it all to.
- **Things to do**: metro and freight trains, skydiving, the LS Car Meet, ghost hunting, metal detecting, collectibles, claw machines, boomboxes, and car, boat, plane and helicopter rentals.
- **Running the server**: an admin menu, a `/report` system so players can reach staff (sws-report), and automatic daily database backups.
- **Quality of life**: a customisable HUD (cx-hud: drag it into your own layout with `/hud`), weapons shown on your back and bulky items carried in your hands, boat anchors, a new-player tour, ID cards with photos, multiple jobs, portable chairs, sitting, /me, signs, self storage, gun racks, notes, payment terminals, elevators and more.

The full list, with what each one does and how to use it, is in [docs/resources/INDEX.md](docs/resources/INDEX.md).

## Install it

1. **Get somewhere to run it.** A VPS or dedicated server (recommended) or your own PC. See [docs/01-hosting.md](docs/01-hosting.md).
2. **Get a free license key** from Cfx.re. See [docs/02-license-key.md](docs/02-license-key.md).
3. **Start txAdmin and paste this recipe URL** when it asks for a template:

   ```
   https://raw.githubusercontent.com/GLDNRMZ/qbox-starter-pack/0.1.20/recipe.yaml
   ```

   Step-by-step: [docs/03-install.md](docs/03-install.md).
4. **Join, make yourself admin and look around.** See [docs/04-first-steps.md](docs/04-first-steps.md).

Optional extras (phone photos, video calls, logging): [docs/05-optional-keys.md](docs/05-optional-keys.md). Adding your own maps, cars, doors, jobs and prices: [docs/06-making-it-yours.md](docs/06-making-it-yours.md). Problems: [docs/troubleshooting.md](docs/troubleshooting.md).

## How it works

This repository holds a **txAdmin recipe**, not a copy of anyone's resources. When you install, txAdmin downloads each resource from its creator's own GitHub at the exact version listed in [`pack.lock.json`](pack.lock.json), then lays the pack's settings on top: the combined item list, extra jobs, and config changes that connect the resources to each other. Every resource is pinned to a version, so everyone gets the same set that was tested together.

Resources are sorted into one folder per creator (`[qbx]`, `[ox]`, `[randolio]`, `[samuel]`, `[gldnrmz]` and so on), with shared libraries and bridges in `[libs]` and single resources from other creators in `[other]`. Every resource folder gets a `PACK_README.md` beside the creator's own README, explaining how it is set up in this pack. The guides from `docs/` are copied into your server folder too.

## Credits and licenses

Everything here exists because of the creators listed in [CREDITS.md](CREDITS.md): Qbox, Overextended, Samuels-Development, Randolio, Jimathy, Byte Labs, Project Sloth, Snipe, Wasabi, GLDNRMZ, The Order (community_bridge) and others. Please star their repositories and support them.

Each resource keeps its creator's license. A few (for example ps-mdt, ps-adminmenu and tr-lumberjack) are **non-commercial**: free to use, but if you sell anything on your server, read their licenses first.

The pack's own files (tools, settings, guides and the small `qbx_idcard` compatibility resource) are MIT licensed, see [LICENSE](LICENSE).

## For maintainers

How the recipe is built, tested and updated: [MAINTAINING.md](MAINTAINING.md).
