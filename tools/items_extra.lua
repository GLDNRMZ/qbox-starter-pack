-- Items the pack's resources use whose creators do not publish ox_inventory definitions.
-- Written for the Qbox Starter Pack. Merged into items.lua by tools/build_items.py.

-- bl_houserobbery: furniture you can carry out of robbed houses (the README lists the rest)
return {
['bong'] = { label = 'Bong', weight = 1500, stack = false, description = 'Stolen from a house.' },
['camera'] = { label = 'Camera', weight = 1000, stack = false, description = 'Stolen from a house.' },
['coffee_machine'] = { label = 'Coffee Machine', weight = 4000, stack = false, description = 'Stolen from a house.' },
['floor_lamp'] = { label = 'Floor Lamp', weight = 3000, stack = false, description = 'Stolen from a house.' },
['laptop'] = { label = 'Laptop', weight = 2000, stack = false, description = 'Stolen from a house.' },
['printer'] = { label = 'Printer', weight = 4000, stack = false, description = 'Stolen from a house.' },
['tall_plant_vase'] = { label = 'Plant Vase', weight = 3000, stack = false, description = 'Stolen from a house.' },
['telescope'] = { label = 'Telescope', weight = 5000, stack = false, description = 'Stolen from a house.' },
['wok'] = { label = 'Wok', weight = 1500, stack = false, description = 'Stolen from a house.' },


-- sd-parceltheft: what you find in stolen parcels
['gold_watch'] = { label = 'Gold Watch', weight = 200, stack = true, description = 'Probably not yours.' },
['gang-keychain'] = { label = 'Gang Keychain', weight = 50, stack = true, description = 'Someone will want this back.' },
['purse'] = { label = 'Purse', weight = 400, stack = false, description = 'Probably not yours.' },
['stolen_toaster_01'] = { label = 'Boxed Toaster', weight = 2000, stack = false, description = 'Still in the box.' },
['stolen_laptop_01a'] = { label = 'Boxed Laptop', weight = 2500, stack = false, description = 'Still in the box.' },
['stolen_mixer_01'] = { label = 'Boxed Mixer', weight = 2500, stack = false, description = 'Still in the box.' },
['stolen_coffemac_02'] = { label = 'Boxed Coffee Machine', weight = 4000, stack = false, description = 'Still in the box.' },

-- sd-phone: the Racing app is unlocked by using this (configs/apps.lua)
['racing_usb'] = {
    label = 'Racing USB',
    weight = 50,
    stack = false,
    close = true,
    consume = 0,
    description = 'Plug it into your phone to unlock the Racing app.',
    server = { export = 'sd-phone.useRacing_usb' },
},

-- gldnrmz-openables: items that open into rewards (images ship with gldnrmz-openables)
['pistolammobox'] = { label = 'Pistol Ammo Box', weight = 1000, stack = true, close = true, description = 'Open it for pistol ammo.' },
['smgammobox'] = { label = 'SMG Ammo Box', weight = 1000, stack = true, close = true, description = 'Open it for SMG ammo.' },
['rifleammobox'] = { label = 'Rifle Ammo Box', weight = 1500, stack = true, close = true, description = 'Open it for rifle ammo.' },
['shotgunammobox'] = { label = 'Shotgun Ammo Box', weight = 1500, stack = true, close = true, description = 'Open it for shotgun shells.' },
['pdstarterbox'] = { label = 'Police Starter Kit', weight = 2000, stack = false, close = true, description = 'Everything a new officer needs. Open it on duty.' },
['emsstarterbox'] = { label = 'EMS Starter Kit', weight = 2000, stack = false, close = true, description = 'Everything a new medic needs. Open it on duty.' },
['redwoodcigs'] = { label = 'Redwood Cigarettes', weight = 100, stack = true, close = true, description = 'A pack of 20.' },
['cardiaquecigs'] = { label = 'Cardiaque Cigarettes', weight = 100, stack = true, close = true, description = 'A pack of 20.' },
['yukoncigs'] = { label = 'Yukon Cigarettes', weight = 100, stack = true, close = true, description = 'A pack of 20.' },
['cigarette'] = { label = 'Cigarette', weight = 5, stack = true, description = 'Bad for you.' },
['giftbox'] = { label = 'Gift Box', weight = 500, stack = true, close = true, description = 'What could be inside?' },

-- LNS_Housing: keys, the push lawnmower and the police stash-breach tool (shared/settings.lua). Keys carry the property in their metadata.
['house_key'] = { label = 'House Key', weight = 10, stack = false, close = true, description = 'Opens a door. Which one is written on the tag.' },
['blank_house_key'] = { label = 'Blank Key', weight = 10, stack = true, close = true, description = 'A locksmith can cut this into a house key.' },
['lawnmower'] = { label = 'Push Lawnmower', weight = 15000, stack = false, close = true, description = 'Keeps the lawn tidy.' },
['police_access_tool'] = { label = 'Police Access Tool', weight = 3000, stack = false, close = true, description = 'Opens locked property storage during a raid.' },

-- anox-itservice: computer parts bought at its Digital Den counters and fitted on repair jobs (shared/config.lua)
['graphics_card'] = { label = 'Graphics Card', weight = 1000, stack = true, close = true, description = 'A replacement GPU for a repair job.' },
['ram_stick'] = { label = 'RAM Stick', weight = 100, stack = true, close = true, description = 'A replacement memory module.' },
['processor'] = { label = 'Processor', weight = 200, stack = true, close = true, description = 'A replacement CPU.' },
['power_supply'] = { label = 'Power Supply', weight = 1500, stack = true, close = true, description = 'A replacement PSU.' },
['motherboard'] = { label = 'Motherboard', weight = 800, stack = true, close = true, description = 'A replacement motherboard.' },
['thermal_paste'] = { label = 'Thermal Paste', weight = 50, stack = true, close = true, description = 'For CPU cooling repairs.' },

-- md-jobs: Vanilla Unicorn's cocktail mixer (no md-jobs item file defines it)
['soda_water'] = { label = 'Soda Water', weight = 300, stack = true, close = true, description = 'Fizzy water for mixed drinks.' },

-- jim-consumables: snacks and drinks it makes usable that Qbox does not define (shared/consumables.lua). Images come from the pack's icon set.
['tosti'] = { label = 'Grilled Cheese Sandwich', weight = 200, stack = true, close = true, description = 'Toasted, cheesy, still warm.' },
['twerks_candy'] = { label = 'Twerks', weight = 100, stack = true, close = true, description = 'A chocolate bar.' },
['snikkel_candy'] = { label = 'Snikkel', weight = 100, stack = true, close = true, description = 'A chocolate bar with peanuts.' },
['water_bottle'] = { label = 'Bottle of Water', weight = 500, stack = true, close = true, description = 'Still water.' },
['kurkakola'] = { label = 'Kurkakola', weight = 500, stack = true, close = true, description = 'A cold can of cola.' },
}
