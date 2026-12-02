-- Qbox Starter Pack: the creator's example config made every shop free. Public shops now charge (from bank), and the Mission Row police garage shop stays free for police only.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
return {
    moneyType = 'bank',
    locations = {
        {
            pos = vector4(727.74, -1088.95, 22.17, 90.0),
            blip = { sprite = 72, color = 1, shortRange = true, label = 'Customs' },
            free = false,
            -- group = {
            --     mechanic = 0 -- [job] = [grade]
            -- },
        },

        { pos = vector4(-206.109, -1328.886, 30.67899, 90.0), blip = { sprite = 72, color = 1, shortRange = true, label = 'Customs' }, free = false },
        { pos = vector4(868.22, -1350.14, 25.97, 90.0),       blip = { sprite = 72, color = 1, shortRange = true, label = 'Customs' }, free = false },
        { pos = vector4(450.25, -975.71, 25.7, 90.0),         blip = { sprite = 72, color = 1, shortRange = true, label = 'Police Customs' }, free = true, group = { police = 0 } },
        { pos = vector4(110.8, 6626.46, 31.89, 90.0),         blip = { sprite = 72, color = 1, shortRange = true, label = 'Customs' }, free = false },
        { pos = vector4(1695.14, 3588.98, 35.29, 90.0),       blip = { sprite = 72, color = 1, shortRange = true, label = 'Customs' }, free = false },
        { pos = vector4(-1269.103, -3376.59, 13.94014, 90.0), blip = { sprite = 72, color = 1, shortRange = true, label = 'Customs' }, free = false },
    },
    -- highest price | means the last mod of spoiler (for ex) gonna cost $2000 / if you want to make the price higher or lower just increase price then all spoiler mods gonna price increase
}
