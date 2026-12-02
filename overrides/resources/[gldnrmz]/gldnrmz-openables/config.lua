-- Qbox Starter Pack version of gldnrmz-openables/config.lua.
-- Same options as the original; the openables and rewards use only items that exist in this pack.

Config = {}

Config.Debug = false              -- Extra console output
Config.Logging = true             -- Send opens/rewards to lib.logger (set the ox:logger convar to enable a backend)
Config.VersionCheck = true        -- Check GitHub for a newer version on start
Config.Cooldown = 1000            -- Milliseconds a player must wait between opens
Config.CheckInventorySpace = true -- Refuse to open if the rewards will not fit

-- Used by every openable unless the entry overrides it.
Config.Defaults = {
    duration = 5000,
    label = 'Opening %s...', -- %s = item label
    anim = { dict = 'mp_arresting', clip = 'a_uncuff', flag = 1 },
    prop = { bone = 60309, pos = vec3(0.1, 0.0, 0.0), rot = vec3(-90.0, 90.0, 0.0) },
}

--[[
    Config.Openables[itemName] = {
        prop     = 'model_name' or { model = 'x', bone = 60309, pos = vec3(...), rot = vec3(...) },
        anim     = { dict = 'x', clip = 'y', flag = 1 },   -- optional
        duration = 5000,                                   -- optional, ms
        job      = 'police' | { 'police', 'sheriff' } | { police = 2 }, -- optional (name or min grade)
        rewards  = {
            pick = 3,  -- optional: roll each chance, then pick this many at random from what passed
            { item = 'name', amount = 5 | { min, max }, chance = 1-100 (default 100) },
        },
    }
]]

-- Gift boxes: found in dumpsters, won from claw machines, handed out at events.
local giftLoot = {
    pick = 2,
    { item = 'sandwich',          amount = 2,             chance = 60 },
    { item = 'water',             amount = 2,             chance = 60 },
    { item = 'lockpick',          amount = { 1, 3 },      chance = 40 },
    { item = 'plastic',           amount = { 10, 25 },    chance = 40 },
    { item = 'rubber',            amount = { 10, 25 },    chance = 40 },
    { item = 'glass',             amount = { 10, 25 },    chance = 40 },
    { item = 'aluminum',          amount = { 10, 25 },    chance = 40 },
    { item = 'iron',              amount = { 10, 25 },    chance = 40 },
    { item = 'money',             amount = { 250, 1000 }, chance = 30 },
    { item = 'advancedlockpick',  amount = 1,             chance = 15 },
    { item = 'goldchain',         amount = 1,             chance = 10 },
    { item = 'rolex',             amount = 1,             chance = 8 },
    { item = 'racing_usb',        amount = 1,             chance = 5 },
    { item = 'electronickit',     amount = 1,             chance = 5 },
    { item = 'trojan_usb',        amount = 1,             chance = 3 },
    { item = 'goldbar',           amount = 1,             chance = 2 },
    { item = 'money',             amount = 10000,         chance = 1 },
}

---@class OpenableReward
---@field item string
---@field amount? integer | integer[]
---@field chance? number

---@class Openable
---@field prop string | { model: string, bone?: integer, pos?: vector3, rot?: vector3 }
---@field anim? { dict: string, clip: string, flag?: integer }
---@field duration? integer
---@field job? string | string[] | table<string, integer>
---@field rewards OpenableReward[] | { pick?: integer }

---@type table<string, Openable>
Config.Openables = {
    ----------------
    -- AMMO BOXES --
    ----------------
    pistolammobox  = { prop = 'v_ret_gc_ammo5',       rewards = { { item = 'ammo-9',       amount = 50 } } },
    smgammobox     = { prop = 'v_ret_gc_ammo5',       rewards = { { item = 'ammo-45',      amount = 60 } } },
    rifleammobox   = { prop = 'v_ret_gc_ammo4',       rewards = { { item = 'ammo-rifle',   amount = 60 } } },
    shotgunammobox = { prop = 'prop_ld_ammo_pack_02', rewards = { { item = 'ammo-shotgun', amount = 20 } } },

    ------------------
    -- STARTER KITS --
    ------------------
    -- Hand these to new hires (e.g. from a police / EMS armory or an ox_inventory shop).
    pdstarterbox = {
        job = { 'police', 'bcso', 'sasp' },
        prop = 'bkr_prop_duffel_bag_01a',
        rewards = {
            { item = 'WEAPON_COMBATPISTOL', amount = 1 },
            { item = 'ammo-9',              amount = 60 },
            { item = 'WEAPON_STUNGUN',      amount = 1 },
            { item = 'WEAPON_NIGHTSTICK',   amount = 1 },
            { item = 'WEAPON_FLASHLIGHT',   amount = 1 },
            { item = 'handcuffs',           amount = 1 },
            { item = 'armour',              amount = 3 },
            { item = 'ifaks',               amount = 5 },
            { item = 'radio',               amount = 1 },
            { item = 'empty_evidence_bag',  amount = 20 },
            { item = 'police_tape',         amount = 2 },
            { item = 'policetablet',        amount = 1 },
            { item = 'binoculars',          amount = 1 },
        },
    },
    emsstarterbox = {
        job = 'ambulance',
        prop = 'xm_prop_x17_bag_med_01a',
        rewards = {
            { item = 'firstaid',          amount = 10 },
            { item = 'ifaks',             amount = 10 },
            { item = 'bandage',           amount = 20 },
            { item = 'painkillers',       amount = 10 },
            { item = 'radio',             amount = 1 },
            { item = 'WEAPON_FLASHLIGHT', amount = 1 },
        },
    },

    ----------------
    -- CIGARETTES --
    ----------------
    redwoodcigs   = { prop = 'v_ret_ml_cigs',  rewards = { { item = 'cigarette', amount = 20 } } },
    cardiaquecigs = { prop = 'v_ret_ml_cigs5', rewards = { { item = 'cigarette', amount = 20 } } },
    yukoncigs     = { prop = 'v_ret_ml_cigs3', rewards = { { item = 'cigarette', amount = 20 } } },

    ---------------
    -- GIFT BOX --
    ---------------
    giftbox = { prop = 'xm3_prop_xm3_present_01a', rewards = giftLoot },
}
