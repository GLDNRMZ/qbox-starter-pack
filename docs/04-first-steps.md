# 4. First steps

## Make yourself admin

txAdmin added your Cfx.re account as master admin during install, so the txAdmin menu (`/tx` in game) already works for you.

For Qbox admin commands and the admin menu (`/admin`), give yourself the `admin` permission. In the txAdmin **Live Console**:

```
add_principal identifier.fivem:YOUR_FIVEM_ID group.admin
```

Your FiveM ID is shown on your player page in txAdmin (`fivem:1234567`). Or, once you are in game and txAdmin knows you, use `/addpermission <your server id> admin`.

## Fill in your settings

Open `pack.cfg` in your server folder (txAdmin: **CFG Editor** can open it, or use a text editor). The first section is all yours:

- `qbx:discordLink`: your Discord invite.
- `qbx:motd`: the welcome message players see in chat.
- `sd_fivemanage_key`: lets the phone save photos, videos and voice memos. Free, see [optional keys](05-optional-keys.md).

Restart the server after changing it. Two rules for `.cfg` files: a line that starts with `#` is switched off (remove the `#` to switch it on), and never type a semicolon (`;`), not even in a comment, because FiveM reads it as the start of a new command.

Also worth a look:

| What | Where |
|---|---|
| Server name shown in game | `resources/[qbx]/qbx_core/config/shared.lua` (`serverName`) |
| Loading screen name, text, colours, tips, socials | `resources/[other]/nv_loadingscreen/html/config.js` |
| Shop prices and stock | `resources/[other]/ef_shops/config/shop_items.lua` |
| Inventory layout (slots or grid), equipment slots, rarities | `resources/[ox]/ox_inventory/data/ui.lua` |
| Starting items for new characters | `resources/[qbx]/qbx_core/config/shared.lua` (`starterItems`) |
| Starting money, character slots | `resources/[qbx]/qbx_core/config/server.lua` |
| Inventory size and keys | `ox.cfg` |
| Jobs and pay | `resources/[qbx]/qbx_core/shared/jobs.lua` |
| Bank name, colours, card fees, loans, interest | In game: `/bankconfig` (admins) |
| Houses for sale, starter apartments | In game: `/createhouse`, `/createapartment` (admins). Settings: `resources/[other]/LNS_Housing/shared/settings.lua` |
| Vehicle customs shops and prices | `resources/[bytelabs]/bl_customs/data/config.lua` |

## Try it out

A quick tour so you know everything works:

1. **Create a character** and design your look. You start with a phone, an ID card, a driver's licence, water, sandwiches and the key to your starter apartment at **WIWANG Apartments** (blip on the map).
2. **Use your ID card** from the inventory (**Tab**). The first use fills in your photo and details.
3. **Press F1** to open your phone.
4. **Type `/tutorial`** for a camera tour of useful places.
5. **Hold Left Alt** on people, vehicles and objects to interact with them.
6. **Press Z** for the radial menu, **F10** for your jobs.

## Keys and commands players should know

| Key / command | What it does |
|---|---|
| **Tab** | Inventory (**1-5** use hotbar items, **F2** shows the hotbar) |
| **Left Alt** (hold) | Interact (ox_target) |
| **F1** | Phone |
| **Z** | Radial menu |
| **F10** | Your jobs (multijob) |
| **B** | Seatbelt |
| **L** / **H** | Lock vehicle / hotwire |
| **=** | Radio |
| **`** | Voice range (whisper / normal / shout) |
| **K** | Crouch |
| **Home** | Scoreboard |
| **End** | Vehicle menu (doors, windows, seats) |
| `/hud` | HUD settings: show or hide parts, MPH/KMH, drag the layout around |
| **Left / Right / Down arrow** | Turn signals and hazards (in a vehicle) |
| `/tutorial` | New player tour |
| `/e <emote>` | Emotes |
| `/me`, `/do` | Roleplay actions in 3D text |
| `/911`, `/311` | Call police / non-emergency |
| `/help` | When downed with no EMS around: call the AI ambulance |
| `/report` | Contact staff (staff see the report queue here too) |

Each resource's `PACK_README.md` lists its own commands and keys.

## Before you open to the public

- Set up your server listing on the Cfx.re portal.
- Look through the job list and pay in `jobs.lua`, and shop prices in each resource's config.
- Make sure only your staff have admin. Check `permissions.cfg`.
- Database backups are made automatically every day at 06:00 (server time) into `resources/[other]/mps-cfx-db-backuper/backups/`. Copy them off the server now and then. Type `backup_database` in the Live Console for one right now.
- Give your staff `group.mod` or `group.admin` in `permissions.cfg` so they can answer `/report`s.
- Back up `resources/[samuel]/sd-phone/.secret`. sd-phone creates it on first start to encrypt saved passwords; if it is lost, every phone account has to reset its password.

Next: [5. Optional keys](05-optional-keys.md)
