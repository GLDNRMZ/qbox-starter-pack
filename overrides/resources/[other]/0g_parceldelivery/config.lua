-- Qbox Starter Pack: set up for Qbox: QBCore mode through Qbox's bridge, open to everyone (the default needed a `courier` job, which does not exist), and pick-ups and drop-offs use ox_target.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
Config = {}

-- ====================
-- FRAMEWORK / NOTIFY
-- ====================
Config.Framework = 'qb'      -- 'esx', 'qb', 'ox', 'none'
Config.Notify    = 'ox'       -- 'esx', 'qb', 'ox', 'chat'

-- ====================
-- JOB RESTRICTION
-- ====================
Config.RequireJob  = false
Config.AllowedJobs = {"courier", "unemployed"}

-- ====================
-- REPUTATION & LEVELS
-- ====================
Config.RepPerDelivery = 10
Config.Levels = {
    {level = 1, requiredRep = 0,   rewardMultiplier = 1.0},
    {level = 2, requiredRep = 50,  rewardMultiplier = 1.5},
    {level = 3, requiredRep = 150, rewardMultiplier = 2.0},
    {level = 4, requiredRep = 300, rewardMultiplier = 2.5},
}

-- ====================
-- REWARDS
-- ====================
Config.RewardType      = 'money' -- 'money' or 'item'
Config.RewardMoneyType = 'cash'  -- 'cash' or 'bank'
Config.RewardItem      = 'bread'
Config.RewardCount     = {min = 1, max = 3}
Config.RewardAmount    = {min = 50, max = 150}

-- ====================
-- INTERACTION
-- ====================
Config.Interact        = 'ox_target' -- 'press' or 'ox_target'
Config.InteractKey     = 38      -- [E]
Config.InteractDistance= 2.5

-- ====================
-- COOLDOWN
-- ====================
Config.Cooldown = 120 -- seconds between deliveries (server-side secure!)

-- ====================
-- PROPS & ANIMATIONS
-- ====================
Config.UseParcelProp = true
Config.ParcelProp    = 'prop_cs_cardbox_01'

Config.AnimPickup  = {"pickup_object", "pickup_low"} -- dict, anim
Config.AnimDeliver = {"anim@heists@narcotics@trash", "drop_off"}

-- ====================
-- PROGRESS BAR
-- ====================
Config.UseProgress     = true
Config.PickupProgress  = 5000 -- ms
Config.DeliverProgress = 5000 -- ms

-- ====================
-- PICKUP & DELIVERY POINTS
-- ====================
Config.Pickups = {
    {x = -43.21, y = -1096.64, z = 26.42},
    {x = 379.12, y = -793.23, z = 29.27},
}

Config.Deliveries = {
    {x = 215.12, y = -810.17, z = 29.73},
    {x = -703.56, y = -864.65, z = 23.35},
    {x = 112.30, y = -1034.27, z = 28.36},
    {x = -34.57, y = -1461.68, z = 31.28},
}
