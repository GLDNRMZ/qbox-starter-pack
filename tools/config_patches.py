"""Edits the pack makes to creators' config files. See tools/build_configs.py.

Keys are paths relative to the server's resources folder. `why` goes in the file's header comment.
"""

PATCHES = {
    '[other]/VehicleDeformation/client/deformation.lua': {
        'why': "debug printing off: the creator ships it on, so every player's F8 console logged each damaged vehicle it loaded.",
        'edits': [("local DEBUG = true", "local DEBUG = false")],
    },
    '[other]/sleepless_inventory_addons/itemCarry/client/main.lua': {
        'why': "a leftover debug print removed: every player's F8 console logged `change handle` whenever anyone picked up or put down a carried item.",
        'edits': [("    print('change handle', carryItem)\n", "")],
    },
    '[jimathy]/jim-trains/config.lua': {
        'why': "ticket money is not paid into a `cityhall` society account, which this pack does not create; the fee simply leaves the economy.",
        'edits': [('societyAccount = "cityhall",', 'societyAccount = "",')],
    },

    '[jimathy]/jim-trains/server.lua': {
        'why': "the ticket is charged at the configured price. The original charged whatever price the player's game sent, so a cheater could send any amount, including a negative one.",
        'edits': [
            ("    chargePlayer(price, chargeType, src)", "    price = Config.General.chargeAmount\n    chargePlayer(price, chargeType, src)"),
        ],
    },

    '[mustache]/md-drugs/shared/config.lua': {
        'why': "police alerts go to ps-dispatch and animations use scully_emotemenu, which this pack uses (defaults: ox dispatch, rpemotes).",
        'edits': [
            ("Config.Dispatch = 'ox'", "Config.Dispatch = 'ps'"),
            ("Config.Emotes = 'rpemotes'", "Config.Emotes = 'scully'"),
        ],
    },

    '[renewed]/Renewed-Sirensync/Config.lua': {
        'why': "the siren toggle is on G. Its default, Left Alt, is the pack's interact key (ox_target).",
        'edits': [("sirenToggle  = 'LMENU',", "sirenToggle  = 'G',")],
    },

    '[xt]/xt-tacvision/configs/client.lua': {
        'why': "night vision and thermal are on F5 and F6. The defaults clashed: F10 opens the multijob menu.",
        'edits': [
            ("toggleNightVision = 'F9',", "toggleNightVision = 'F5',"),
            ("toggleThermal = 'F10'", "toggleThermal = 'F6'"),
        ],
    },

    '[xt]/xt-anchors/config.lua': {
        'why': "the anchor key is J. The default, N, is FiveM's push-to-talk key.",
        'edits': [("anchorKey = 'N',", "anchorKey = 'J',")],
    },

    '[xt]/xt-robnpcs/configs/shared.lua': {
        'why': "the pack's other police departments (bcso, sasp) cannot rob locals either.",
        'edits': [("        'police',\n        'ambulance'", "        'police',\n        'bcso',\n        'sasp',\n        'ambulance'")],
    },

    '[other]/sleepless_inventory_addons/backItems/config.lua': {
        'why': "the hunting musket, pump shotgun and lumberjack battleaxe also show on the player's back.",
        'edits': [("Config.BackItems = {", """Config.BackItems = {
    ['WEAPON_MUSKET'] = { prio = 3, group = 'back' },
    ['WEAPON_PUMPSHOTGUN'] = { prio = 3, group = 'back' },
    ['WEAPON_BATTLEAXE'] = { prio = 1, group = 'back' },""")],
    },

    '[other]/sleepless_inventory_addons/dragCraft/config.lua': {
        'why': "the example recipe (garbage + metal scrap = lockpick) uses this pack's item name for metal scrap (`metalscrap`).",
        'edits': [("['scrapmetal'] = { need = 0.1, remove = true },", "['metalscrap'] = { need = 0.1, remove = true },")],
    },

    '[mustache]/md-jobs/shared/config.lua': {
        'why': "Qbox mode, and business money goes through the bank's Renewed-Banking exports, which lwk_bank answers (defaults: qb, qb banking).",
        'edits': [
            ("Config.Framework = 'qb'", "Config.Framework = 'qbx'"),
            ("Config.Banking = 'qb'", "Config.Banking = 'renewed'"),
        ],
    },

    '[mustache]/md-jobs/fxmanifest.lua': {
        'why': ("loads Qbox's player data (needed in qbx mode), and runs only the two businesses set in GTA's own interiors, "
                "Vanilla Unicorn and Tequi-la-la. The other locations need custom interiors (MLOs), and its Burger Shot "
                "needs a custom interior too."),
        'edits': [
            ("    -- '@qbx_core/modules/playerdata.lua', -- uncomment out if you're using qbx",
             "    '@qbx_core/modules/playerdata.lua',"),
            ("    'server/locations/**.lua',",
             "    'server/unusedLocations.lua/vu_base.lua',\n    'server/unusedLocations.lua/tequilala_base.lua',"),
        ],
    },

    '[mustache]/md-jobs/server/unusedLocations.lua/vu_base.lua': {
        'why': ("the catering van is keyed by job name, as md-jobs reads it (the original had no key, so catering could not spawn a van), "
                "and cocktails use scully_emotemenu's Bartender emote (the `cocktail` emote is not in scully)."),
        'edits': [
            ('re', r"Van = (\{model = 'burrito'[^\n]*?VUCATER[^\n]*?\})", r"Van = { vu = \1 }"),
            ('re', r"anim = 'cocktail'", "anim = 'bartender'"),
        ],
    },

    '[mustache]/md-jobs/server/unusedLocations.lua/tequilala_base.lua': {
        'why': ("the catering van is keyed `tequilala` (it was `vu`), the tills use the `Tills` key md-jobs reads (as `till` they never appeared, "
                "so there was no till or boss menu), and beer is left to jim-consumables, which already handles it."),
        'edits': [
            ("            vu = {model = 'burrito', label = 'Burrito', plate = 'TEQCATER',",
             "            tequilala = {model = 'burrito', label = 'Burrito', plate = 'TEQCATER',"),
            ("        till = {", "        Tills = {"),
            ("        beer = {anim = 'drink', label = 'Drinking', add = {thirst = 10}},\n", ""),
        ],
    },

    '[other]/xrb-hunting/server.lua': {
        'why': "selling pays into Qbox's cash item (`money`). The original added an item named `cash`, which does not exist in Qbox, so sellers lost their goods and got nothing.",
        'edits': [
            ("local moneyAdded = ox_inventory:AddItem(src, 'cash', total)", "local moneyAdded = ox_inventory:AddItem(src, 'money', total)"),
        ],
    },

    '[other]/xrb-hunting/client.lua': {
        'why': ("the \"not in a hunting zone\" warning only shows to players carrying a skinning knife. Without this, anyone holding a rifle or "
                "shotgun outside a hunting zone (police included) got the warning every 7 seconds."),
        'edits': [
            ("if now - lastAlert >= 7000 and not getPlayerZone() then",
             "if now - lastAlert >= 7000 and not getPlayerZone() and (ox_inventory:Search('count', 'skining_knife') or 0) > 0 then"),
        ],
    },

    '[other]/tr-lumberjack/shared/config.lua': {
        'why': "notifications, progress bars and menus use ox_lib like the rest of the pack, and fuel uses lc_fuel, the pack's fuel script (defaults: qbcore UI, cdn-fuel).",
        'edits': [
            ('Config.notification = "qbcore"', 'Config.notification = "ox"'),
            ('Config.progress = "qbcore"', 'Config.progress = "ox"'),
            ('Config.menu = "qbcore"', 'Config.menu = "ox"'),
            ('Config.fuel = "cdn-fuel"', 'Config.fuel = "lc_fuel"'),
        ],
    },

    '[libs]/lc_utils/config.lua': {
        'why': "set up for this pack: Qbox, lc_fuel, ox_inventory, ox_target, ox_lib notifications and ps-mdt (defaults: QBCore, markers, no integrations).",
        'edits': [
            ('Config.framework = "QBCore"', 'Config.framework = "Qbox"'),
            ("\t['fuel'] = \"default\",", "\t['fuel'] = \"lc_fuel\","),
            ("\t['inventory'] = \"default\",", "\t['inventory'] = \"ox_inventory\","),
            ("\t['mdt'] = \"default\",", "\t['mdt'] = \"ps-mdt\","),
            ("\t['target'] = \"disabled\",", "\t['target'] = \"ox_target\","),
            ("\t['notification'] = \"default\",", "\t['notification'] = \"ox_lib\","),
        ],
    },

    '[libs]/lc_utils/fxmanifest.lua': {
        'why': "uses oxmysql's MySQL library (the pack has no mysql-async; oxmysql provides the same functions).",
        'edits': [('"@mysql-async/lib/MySQL.lua",', '"@oxmysql/lib/MySQL.lua",')],
    },

    '[other]/lc_fuel/fxmanifest.lua': {
        'why': "uses oxmysql's MySQL library (the pack has no mysql-async; oxmysql provides the same functions).",
        'edits': [('"@mysql-async/lib/MySQL.lua",', '"@oxmysql/lib/MySQL.lua",')],
    },

    '[other]/lc_fuel/config.lua': {
        'why': "the fuel discount for police covers the pack's other police departments too (bcso, sasp).",
        'edits': [
            ('    ["police"] = 90, ', '    ["police"] = 90,\n    ["bcso"] = 90,\n    ["sasp"] = 90, '),
        ],
    },

    '[projectsloth]/ps-adminmenu/shared/config.lua': {
        'why': "fuel set to lc_fuel, the pack's fuel script. The default (ps-fuel) is not in the pack, so the admin refuel and spawn options failed.",
        'edits': [('Config.Fuel = "ps-fuel"', 'Config.Fuel = "lc_fuel"')],
    },

    '[other]/lation_247robbery/config/shared.lua': {
        'why': "police alerts go to ps-dispatch, and the police jobs are the pack's (police, bcso, sasp; the default listed a `sheriff` job that does not exist).",
        'edits': [
            ("jobs = { 'police', 'sheriff' },", "jobs = { 'police', 'bcso', 'sasp' },"),
            ("dispatch = 'custom',", "dispatch = 'ps-dispatch',"),
        ],
    },

    '[other]/tr-lumberjack/server/sv.lua': {
        'why': "money is paid and taken as Qbox's cash item (`money`). The original used an item named `cash`, which does not exist in Qbox (van rental, deposits and sales all failed).",
        'edits': [
            ('re', r"'cash'", "'money'"),
        ],
    },

    '[anox]/anox-cardelivery/shared/config.lua': {
        'why': "job vehicles get keys through qbx_vehiclekeys (its qb key event), and debug logging is off (the release shipped with it on).",
        'edits': [
            ("Config.Debug = true", "Config.Debug = false"),
            ("Config.Keys = 'none'", "Config.Keys = 'qb'"),
        ],
    },

    '[other]/0g_parceldelivery/config.lua': {
        'why': ("set up for Qbox: QBCore mode through Qbox's bridge, open to everyone (the default needed a `courier` job, which does not "
                "exist), and pick-ups and drop-offs use ox_target."),
        'edits': [
            ("Config.Framework = 'esx'", "Config.Framework = 'qb'"),
            ("Config.RequireJob  = true", "Config.RequireJob  = false"),
            ("Config.Interact        = 'press'", "Config.Interact        = 'ox_target'"),
        ],
    },

    '[other]/0g_parceldelivery/server.lua': {
        'why': "loads the QBCore object. The original never did, so every reward and job check errored.",
        'edits': [
            ("local playerReputation = {} -- [src] = rep",
             "local QBCore = Config.Framework == 'qb' and exports['qb-core']:GetCoreObject() or nil\nlocal playerReputation = {} -- [src] = rep"),
        ],
    },

    '[other]/0g_parceldelivery/fxmanifest.lua': {
        'why': "loads ox_lib, which the client uses for notifications, progress bars and targets but the original manifest never loaded.",
        'edits': [
            ("shared_script 'config.lua'", "shared_scripts {\n    '@ox_lib/init.lua',\n    'config.lua',\n}"),
        ],
    },

    '[other]/sws-report/config/main.lua': {
        'why': ("staff groups switched on and mapped to the pack's ACE groups in permissions.cfg (mods handle reports, "
                "admins also get kick, freeze and inventory tools); screenshots use the pack's screencapture resource; "
                "messages use ox_lib notifications."),
        'edits': [
            ('--[[\nConfig.Permissions = {', 'Config.Permissions = {'),
            ('        -- ["license:xxx"] = "admin",\n    }\n}\n]]\n', '        -- ["license:xxx"] = "admin",\n    }\n}\n'),
            ('Config.CustomNotify = nil\n', ("Config.CustomNotify = function(source, message, type)\n"
                                             "    TriggerClientEvent('ox_lib:notify', source, { title = 'Reports', description = message, type = type })\n"
                                             "end\n")),
            ('provider = "screenshot-basic",  -- "screenshot-basic" or "screencapture"',
             'provider = "screencapture",  -- "screenshot-basic" or "screencapture"'),
        ],
    },

    '[other]/mps-cfx-db-backuper/config.lua': {
        'why': "automatic daily backup switched on (06:00 server time). Backups older than 7 days are deleted, keeping at least 3.",
        'edits': [
            ('\t\tEnabled = false,\n', '\t\tEnabled = true,\n'),
        ],
    },

    '[other]/cx-hud/config.lua': {
        'why': ("cx-hud's own seatbelt is off because the pack uses qbx_seatbelt (B), and the HUD shows qbx_seatbelt's state "
                "instead (see client/seatbelt.lua). The creator's logo URL is removed, so the optional logo slot stays empty until you set your own."),
        'edits': [
            ('Config.EnableSeatbelt    = true', 'Config.EnableSeatbelt    = false'),
            ("url            = 'https://cxsper.dev/assets/branding/logo.png',", "url            = '', -- your logo's https URL"),
        ],
    },

    '[other]/cx-hud/client/seatbelt.lua': {
        'why': "with cx-hud's own seatbelt off, the HUD's belt indicator follows qbx_seatbelt (seatbelt or harness) instead of staying off.",
        'edits': [
            ("""                if not beltEnabled and State.seatbeltOn then
                    State.seatbeltOn = false
                end""",
             """                if not beltEnabled then
                    State.seatbeltOn = LocalPlayer.state.seatbelt == true or LocalPlayer.state.harness == true
                end"""),
        ],
    },

    '[other]/cx-hud/client/vehicle.lua': {
        'why': "the belt indicator is sent to the HUD even with cx-hud's own seatbelt off (it shows qbx_seatbelt's state).",
        'edits': [
            ('seatbelt = Config.EnableSeatbelt ~= false and State.seatbeltOn or false,', 'seatbelt = State.seatbeltOn,'),
        ],
    },

    '[qbx]/qbx_smallresources/qbx_hudcomponents/config.lua': {
        'why': "GTA's vehicle-name popup (component 6) is hidden as well, as cx-hud recommends: cx-hud shows the vehicle name itself.",
        'edits': [
            ('hudComponents = {1, 2, 3, 4, 7, 9, 13, 19, 20, 21, 22},', 'hudComponents = {1, 2, 3, 4, 6, 7, 9, 13, 19, 20, 21, 22},'),
        ],
    },

    '[randolio]/randol_tutorial/config.lua': {
        'why': "the last stop shows WIWANG Apartments, where LNS_Housing gives every player a starter apartment (the creator's stop was the Pink Cage Motel, which has no rooms to rent in this pack).",
        'edits': [
            ("""            title = 'Pink Cage Motel',
            desc = 'Need a place to stay whilst you get on your feet? Or maybe you just need a temporary spot to lay some pipe. Affordable rooms!',
            camCoords = vec4(329.26, -253.38, 57.4, 4.68),""",
             """            title = 'WIWANG Apartments',
            desc = 'Your starter apartment is here, and the key is already in your pockets. Talk to the receptionist inside. Want a real house? Ask a real estate agent.',
            camCoords = vec4(-813.0, -673.0, 34.5, 143.7),"""),
        ],
    },

    '[ox]/ox_inventory/data/shops.lua': {
        'why': ("General, Liquor, YouTool and Ammunation removed: ef_shops runs the convenience, liquor, hardware and "
                "Ammu-Nation stores. Job, black-market and vending-machine shops stay here. The police armoury also sells "
                "taser cartridges (xt-taser)."),
        'edits': [
            ('re', r'(?s)\tGeneral = \{.*?\n(\tPoliceArmoury = \{)', r'\1'),
            ("\t\t\t{ name = 'WEAPON_STUNGUN', price = 500, metadata = { registered = true, serial = 'POL'} }",
             "\t\t\t{ name = 'WEAPON_STUNGUN', price = 500, metadata = { registered = true, serial = 'POL'} },\n\t\t\t{ name = 'ammo-taser', price = 10 }"),
        ],
    },

    '[qbx]/qbx_core/config/server.lua': {
        'why': "npwd tables and qbx_properties' `properties` table removed from the character-deletion list: the pack uses sd-phone and LNS_Housing instead, and qbx_core warned about each missing table on start.",
        'edits': [
            ("        {'properties', 'owner'},\n", ""),
            ("""        {'npwd_calls', 'identifier'},
        {'npwd_darkchat_channel_members', 'user_identifier'},
        {'npwd_marketplace_listings', 'identifier'},
        {'npwd_messages_participants', 'participant'},
        {'npwd_notes', 'identifier'},
        {'npwd_phone_contacts', 'identifier'},
        {'npwd_phone_gallery', 'identifier'},
        {'npwd_twitter_profiles', 'identifier'},
        {'npwd_match_profiles', 'identifier'},
""", ""),
        ],
    },

    '[libs]/ps_lib/Config.lua': {
        'why': 'banking set to "Renewed" (the pack\'s bank, lwk_bank, answers Renewed-Banking\'s exports) and emotes to scully_emotemenu, which this pack uses (defaults: qb-banking, rpemotes).',
        'edits': [
            ('Config.Banking = "qb" -- qb, okok, Renewed, none', 'Config.Banking = "Renewed" -- qb, okok, Renewed, none'),
            ('Config.EmoteMenu = "rpemotes"', 'Config.EmoteMenu = "scully"'),
        ],
    },

    'bl_houserobbery requires': {
        'why': ("its own modules are required by full name (`@bl_houserobbery/...`). ox_lib's require picks the resource "
                "from the call stack, and inside an ox_lib callback that is ox_lib itself, so `require 'data.houses'` "
                "failed with \"module 'data.houses' not found\". Every require is changed, so each module still loads once."),
        'files': [
            '[bytelabs]/bl_houserobbery/client/init.lua',
            '[bytelabs]/bl_houserobbery/client/utils.lua',
            '[bytelabs]/bl_houserobbery/client/modules/camera.lua',
            '[bytelabs]/bl_houserobbery/client/modules/ghost.lua',
            '[bytelabs]/bl_houserobbery/client/modules/interior.lua',
            '[bytelabs]/bl_houserobbery/server/init.lua',
            '[bytelabs]/bl_houserobbery/server/modules/class.lua',
        ],
        'edits': [
            ('re', r"""require\s*(\(?)\s*'((?:data|client|server)\.[\w.]+)'""", r"""require \1'@bl_houserobbery/\2'"""),
        ],
    },

    '[snipe]/snipe-boombox/client/cl_target.lua': {
        'why': "uses ox_target's qtarget compatibility. It called qb-target, which this pack does not have (ox_target only answers qtarget calls).",
        'edits': [
            ('exports["qb-target"]:AddTargetModel(props, {', 'exports.qtarget:AddTargetModel(props, {'),
        ],
    },

    '[jimathy]/jim-payments/config.lua': {
        'why': ("Banking set to \"renewed\": the pack's bank, lwk_bank, answers Renewed-Banking's exports (the business-to-bank "
                "transfer reads Config.Banking, which the default config never sets). jim-payments' own ATMs, bank counters and "
                "cashier peds are off because lwk_bank runs every ATM and bank. Job receipts are still cashed in at the Pacific Bank window."),
        'edits': [
            ('Config = {', 'Config = {\n\tBanking = "renewed", -- Qbox Starter Pack: read by server/atmserver.lua'),
            ("		Peds = true, 			-- \"true\" to enable peds spawning in banks",
             "		Peds = false, 			-- \"true\" to enable peds spawning in banks"),
            ("\t\tenable = true,\t\t\t-- Enable this if wanting to use jim-payments atm systems",
             "\t\tenable = false,\t\t\t-- Enable this if wanting to use jim-payments atm systems"),
            ("\t\tenable = true,\t\t\t-- Enable this if wanting to use jim-payments banking systems",
             "\t\tenable = false,\t\t\t-- Enable this if wanting to use jim-payments banking systems"),
        ],
    },

    '[qbx]/qbx_core/config/client.lua': {
        'why': ("Qbox's own apartment picker is off: qbx_properties is replaced by LNS_Housing, which gives every new player a starter "
                "apartment (and its key) by itself. New characters spawn at the default spawn after creating their look."),
        'edits': [
            ('startingApartment = true,', 'startingApartment = false,'),
        ],
    },

    '[qbx]/qbx_smallresources/qbx_consumables/server.lua': {
        'why': ("the food and drink jim-consumables handles are left to it, so the two scripts do not both register them "
                "(whichever started last would win). Everything else here (other food, drugs, armour, smoking) stays."),
        'edits': [
            ("local config = require 'qbx_consumables.config'\n",
             "local config = require 'qbx_consumables.config'\n"
             "for _, name in ipairs({ 'sandwich', 'tosti', 'twerks_candy', 'snikkel_candy', 'coffee', 'water_bottle', 'kurkakola', 'beer', 'whiskey', 'vodka' }) do\n"
             "    config.consumables.food[name], config.consumables.drink[name], config.consumables.alcohol[name] = nil, nil, nil\n"
             "end\n"),
        ],
    },

    '[bytelabs]/bl_customs/data/config.lua': {
        'why': ("the creator's example config made every shop free. Public shops now charge (from bank), and the Mission Row "
                "police garage shop stays free for police only."),
        'edits': [
            ("moneyType = 'cash',", "moneyType = 'bank',"),
            ('            mods = {\'decals\', \'paint\'},\n            free = true,', "            free = false,"),
            ('re', r"(\{ pos = vector4\(450\.25, -975\.71, 25\.7, 90\.0\),\s+blip = \{[^}]*?)label = 'Customs' \}, free = true \}",
             r"\1label = 'Police Customs' }, free = true, group = { police = 0 } }"),
            ('re', r"(label = 'Customs' \}, )free = true \}", r"\1free = false }"),
        ],
    },

    '[jimathy]/jim-jobgarage/config.lua': {
        'why': "fuel set to lc_fuel, the pack's fuel script (default: ps-fuel).",
        'edits': [
            ('Fuel = "ps-fuel",', 'Fuel = "lc_fuel",'),
        ],
    },

    '[jimathy]/jim-jobgarage/shared/locations.lua': {
        'why': ("only the mechanic garage at Benny's is kept, with work vehicles. The creator's police and EMS examples are removed: "
                "qbx_police and qbx_ambulancejob already have vehicle garages, the EMS one pointed at the old hospital, and the police "
                "one put heavy armour and a door ram in every car. Add garages for other jobs here."),
        'edits': [
            ('re', r'(?s)(            list = \{\n)                \["cheburek"\] = \{.*?\n                \},\n                \["burrito3"\] = \{ \},',
             r'\1                ["burrito3"] = { },\n                ["towtruck"] = { },\n                ["flatbed"] = { },'),
            ('re', r'(?s)\n    \{ \tzoneEnable = true,\n        job = "police",.*\n\}', '\n}'),
        ],
    },

    '[jimathy]/jim-mining/config.lua': {
        'why': "the mining store sells Qbox's `water` item (this pack has no `water_bottle`).",
        'edits': [
            ('{ name = "water_bottle", price = 2,', '{ name = "water", price = 2,'),
        ],
    },

    '[gldnrmz]/gldnrmz-elevators/config.lua': {
        'why': 'PaletoBayMedical removed: it was a copy of LosSantosMedical (same coordinates), so the two overlapped.',
        'edits': [
            ("""    PaletoBayMedical = {
        {
            coords = vector3(90.68, -399.31, 84.4),
            heading = 160.0,
            level = "Floor 7",
            label = "Helipad",
            prompt = "Use Elevator",
            jobs = {
                ["police"] = 0,
                ["ambulance"] = 0,
            },
        },
        {
            coords = vector3(96.86, -419.29, 39.38),
            heading = 340.0,
            level = "Floor 0",
            label = "Ground Floor",
            prompt = "Use Elevator",
            jobs = {
                ["police"] = 0,
                ["ambulance"] = 0,
            },
        },
    },

""", ""),
        ],
    },

    '[gldnrmz]/gldnrmz-smallresources/config.lua': {
        'why': 'noHelmet off, because qbx_smallresources already does it (as the original comment notes).',
        'edits': [
            ("    noHelmet      = true,   -- Stops the automatic motorcycle helmet (qbx_smallresources has the same feature)",
             "    noHelmet      = false,  -- Stops the automatic motorcycle helmet (qbx_smallresources has the same feature)"),
        ],
    },


    '[gldnrmz]/gldnrmz-housekeeper/config.lua': {
        'why': 'loot uses items that exist in this pack.',
        'edits': [
            ("{ item = 'bank_card',  amount = { min = 1, max = 1 },     chance = 25 },",
             "{ item = 'rolex',      amount = { min = 1, max = 1 },     chance = 10 },"),
        ],
    },

    '[gldnrmz]/gldnrmz-dumpsters/config.lua': {
        'why': 'loot, sell and steal lists use items that exist in this pack.',
        'edits': [
            ("{item = 'tosti',            min = 1,    max = 3},", "{item = 'sandwich',         min = 1,    max = 3},"),
            ("{item = 'water_bottle',     min = 1,    max = 3},", "{item = 'water',            min = 1,    max = 3},"),
            ("{ item = 'debonairecigs',   min = 1,    max = 1 },", "{ item = 'yukoncigs',       min = 1,    max = 1 },"),
            ("{ item = 'pistol_ammo',      min = 1,    max = 1 },", "{ item = 'ammo-9',           min = 6,    max = 12 },"),
            ("{ item = 'weapon_bfknife',            min = 1,    max = 1 },", "{ item = 'WEAPON_KNIFE',     min = 1,    max = 1 },"),
            ("{ item = 'skateboard',            min = 1,    max = 1 },", "{ item = 'giftbox',          min = 1,    max = 1 },"),
            ("{ item = 'weapon_pistol',      min = 1,    max = 1 },", "{ item = 'WEAPON_PISTOL',      min = 1,    max = 1 },"),
            ("{ item = 'weapon_knuckle',     min = 1,    max = 1 },", "{ item = 'WEAPON_KNUCKLE',     min = 1,    max = 1 },"),
            ("""    ['ambeer'] = true,
    ['dusche-beer'] = true,
    ['logger-beer'] = true,
    ['stronzo-beer'] = true,
    ['meth'] = true,
    ['coke'] = true,
    ['lsd'] = true,
    ['heroin'] = true,
    ['weed_joint'] = true,
    ['tosti'] = true,
    ['twerks_candy'] = true,
    ['snikkel_candy'] = true,
    ['sandwich'] = true,""",
             """    ['beer'] = true,
    ['vodka'] = true,
    ['whiskey'] = true,
    ['meth'] = true,
    ['cokebaggy'] = true,
    ['joint'] = true,
    ['sandwich'] = true,
    ['ecola'] = true,
    ['sprunk'] = true,"""),
        ],
    },
}
