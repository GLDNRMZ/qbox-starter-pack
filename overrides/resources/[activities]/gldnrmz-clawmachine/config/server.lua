-- Qbox Starter Pack version of gldnrmz-clawmachine/config/server.lua.
-- Same options as the original; prizes use only items that exist in this pack.
-- Server-only settings. This file is never sent to clients.
return {
    winChance = 40,      -- % chance a play wins anything (decimals allowed)
    cooldown = 2000,     -- ms a player must wait between plays
    maxDistance = 3.0,   -- max metres between player and machine, checked on start and finish
    timeTolerance = 750, -- ms of network slack allowed when checking the play actually lasted playTime

    logging = true,      -- send plays to ox_lib's logger (only does anything if `ox:logger` is configured)
    versionCheck = true,

    -- Weighted prize pool. `chance` is a weight, not a percent: a prize's odds are chance / sum of all chances.
    -- Use `item` for inventory items, or `account` to pay straight into a framework account.
    prizes = {
        -- Cash weights are tuned so cash pays out about $4 per $10 play on average (the resource warns if
        -- cash alone pays more than a play costs).
        { account = 'money',          chance = 75, amount = 10,   label = 'Cash' },
        { account = 'money',          chance = 30, amount = 50,   label = 'Cash' },
        { account = 'money',          chance = 10, amount = 100,  label = 'Cash' },
        { item = 'sprunk',            chance = 50, amount = 1,    label = 'Sprunk' },
        { item = 'burger-fries',      chance = 40, amount = 1,    label = 'Fries' },
        { item = 'burger-softdrink',  chance = 40, amount = 1,    label = 'Soft Drink' },
        { item = 'burger-mshake',     chance = 25, amount = 1,    label = 'Milkshake' },
        { item = 'giftbox',           chance = 15, amount = 1,    label = 'Gift Box' },
        { item = 'goldchain',         chance = 8,  amount = 1,    label = 'Gold Chain' },
        { item = 'rolex',             chance = 5,  amount = 1,    label = 'Rolex' },
        { item = 'racing_usb',        chance = 4,  amount = 1,    label = 'Racing USB' },
        { item = 'goldbar',           chance = 2,  amount = 1,    label = 'Gold Bar' },
    },
}
