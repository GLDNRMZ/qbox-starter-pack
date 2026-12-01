"""Edits the pack makes to creators' config files. See tools/build_configs.py.

Keys are paths relative to the server's resources folder. `why` goes in the file's header comment.
"""

PATCHES = {
    '[qol]/gldnrmz-smallresources/config.lua': {
        'why': 'noHelmet off, because qbx_smallresources already does it (as the original comment notes).',
        'edits': [
            ("    noHelmet      = true,   -- Stops the automatic motorcycle helmet (qbx_smallresources has the same feature)",
             "    noHelmet      = false,  -- Stops the automatic motorcycle helmet (qbx_smallresources has the same feature)"),
        ],
    },

    '[qol]/jim-payments/config.lua': {
        'why': "no bank cashier peds, because Renewed-Banking already puts peds in the banks. Receipts still cash in at bank windows.",
        'edits': [
            ("		Peds = true, 			-- \"true\" to enable peds spawning in banks",
             "		Peds = false, 			-- \"true\" to enable peds spawning in banks"),
        ],
    },

    '[jobs]/gldnrmz-housekeeper/config.lua': {
        'why': 'loot uses items that exist in this pack.',
        'edits': [
            ("{ item = 'bank_card',  amount = { min = 1, max = 1 },     chance = 25 },",
             "{ item = 'rolex',      amount = { min = 1, max = 1 },     chance = 10 },"),
        ],
    },

    '[crime]/gldnrmz-dumpsters/config.lua': {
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
