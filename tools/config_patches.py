"""Edits the pack makes to creators' config files. See tools/build_configs.py.

Keys are paths relative to the server's resources folder. `why` goes in the file's header comment.
"""

PATCHES = {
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

    '[ox]/ox_inventory/data/shops.lua': {
        'why': ("General, Liquor, YouTool and Ammunation removed: ef_shops runs the convenience, liquor, hardware and "
                "Ammu-Nation stores. Job, black-market and vending-machine shops stay here."),
        'edits': [
            ('re', r'(?s)\tGeneral = \{.*?\n(\tPoliceArmoury = \{)', r'\1'),
        ],
    },

    '[qbx]/qbx_core/config/server.lua': {
        'why': "npwd tables removed from the character-deletion list, because the pack uses sd-phone, not npwd (qbx_core warned about each missing table on start).",
        'edits': [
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

    '[projectsloth]/ps_lib/Config.lua': {
        'why': 'banking set to Renewed-Banking and emotes to scully_emotemenu, which this pack uses (defaults: qb-banking, rpemotes).',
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
        'why': ("Banking set to Renewed-Banking (the business-to-bank transfer reads Config.Banking, which the default config "
                "never sets), and no bank cashier peds, because Renewed-Banking already has them."),
        'edits': [
            ('Config = {', 'Config = {\n\tBanking = "renewed", -- Qbox Starter Pack: read by server/atmserver.lua'),
            ("		Peds = true, 			-- \"true\" to enable peds spawning in banks",
             "		Peds = false, 			-- \"true\" to enable peds spawning in banks"),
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
    ['burger-fries'] = true,
    ['burger-softdrink'] = true,"""),
        ],
    },
}
