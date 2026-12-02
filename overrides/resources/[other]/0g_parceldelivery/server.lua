-- Qbox Starter Pack: loads the QBCore object. The original never did, so every reward and job check errored.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
local QBCore = Config.Framework == 'qb' and exports['qb-core']:GetCoreObject() or nil
local playerReputation = {} -- [src] = rep
local playerState = {}      -- [src] = "none" / "hasParcel"
local lastDelivery = {}     -- [src] = timestamp

-- ====================
-- Framework utils
-- ====================
local function GetPlayer(src)
    if Config.Framework == 'esx' then
        return ESX.GetPlayerFromId(src)
    elseif Config.Framework == 'qb' then
        return QBCore.Functions.GetPlayer(src)
    end
    return nil
end

local function GetPlayerJob(src)
    local player = GetPlayer(src)
    if player then
        if Config.Framework == 'esx' then
            return player.job.name
        elseif Config.Framework == 'qb' then
            return player.PlayerData.job.name
        end
    end
    return "unemployed"
end

-- ====================
-- Reputation
-- ====================
local function GetReputation(src)
    if not playerReputation[src] then playerReputation[src] = 0 end
    return playerReputation[src]
end

local function AddReputation(src, amount)
    local rep = GetReputation(src) + amount
    playerReputation[src] = rep
    return rep
end

local function GetLevel(rep)
    local currentLevel = 1
    for _, lvl in ipairs(Config.Levels) do
        if rep >= lvl.requiredRep then
            currentLevel = lvl.level
        end
    end
    return currentLevel
end

local function GetMultiplier(level)
    for _, lvl in ipairs(Config.Levels) do
        if level == lvl.level then
            return lvl.rewardMultiplier
        end
    end
    return 1.0
end

-- ====================
-- Mission handlers
-- ====================
RegisterNetEvent("parcel:startMission")
AddEventHandler("parcel:startMission", function()
    local src = source

    -- Job restriction
    if Config.RequireJob then
        local job = GetPlayerJob(src)
        local allowed = false
        for _, j in ipairs(Config.AllowedJobs) do
            if job == j then allowed = true break end
        end
        if not allowed then
            TriggerClientEvent("parcel:notify", src, "You cannot take this job with your current occupation.")
            return
        end
    end

    -- Cooldown check
    if lastDelivery[src] and (os.time() - lastDelivery[src]) < Config.Cooldown then
        local remain = Config.Cooldown - (os.time() - lastDelivery[src])
        TriggerClientEvent("parcel:notify", src, "You must wait "..remain.."s before starting another delivery.")
        return
    end

    -- Mark player as "on mission"
    playerState[src] = "hasParcel"
    TriggerClientEvent("parcel:notify", src, "Mission started, deliver the parcel!")
end)

RegisterNetEvent("parcel:rewardPlayer")
AddEventHandler("parcel:rewardPlayer", function()
    local src = source

    -- Validate mission state
    if playerState[src] ~= "hasParcel" then
        print(("⚠️ [AntiCheat] Player %s tried to claim reward without parcel!"):format(src))
        return
    end

    -- Cooldown check
    if lastDelivery[src] and (os.time() - lastDelivery[src]) < Config.Cooldown then
        print(("⚠️ [AntiCheat] Player %s tried to bypass cooldown!"):format(src))
        return
    end

    -- Reset state
    playerState[src] = "none"
    lastDelivery[src] = os.time()

    -- Reputation system
    local rep = AddReputation(src, Config.RepPerDelivery)
    local level = GetLevel(rep)
    local multiplier = GetMultiplier(level)

    -- Rewards
    if Config.RewardType == 'money' then
        local baseReward = math.random(Config.RewardAmount.min, Config.RewardAmount.max)
        local finalReward = math.floor(baseReward * multiplier)

        if Config.Framework == 'esx' then
            local xPlayer = ESX.GetPlayerFromId(src)
            if Config.RewardMoneyType == 'bank' then
                xPlayer.addAccountMoney('bank', finalReward)
            else
                xPlayer.addMoney(finalReward)
            end
        elseif Config.Framework == 'qb' then
            local Player = QBCore.Functions.GetPlayer(src)
            Player.Functions.AddMoney(Config.RewardMoneyType, finalReward)
        else
            print(("Player %s earned $%s from delivery"):format(src, finalReward))
        end

        TriggerClientEvent("parcel:notify", src,
            ("You earned $%s | Rep: %s | Level: %s"):format(finalReward, rep, level))

    elseif Config.RewardType == 'item' then
        local count = math.random(Config.RewardCount.min, Config.RewardCount.max)
        local finalCount = math.floor(count * multiplier)

        if Config.Framework == 'esx' then
            local xPlayer = ESX.GetPlayerFromId(src)
            xPlayer.addInventoryItem(Config.RewardItem, finalCount)
        elseif Config.Framework == 'qb' then
            local Player = QBCore.Functions.GetPlayer(src)
            Player.Functions.AddItem(Config.RewardItem, finalCount)
            TriggerClientEvent('inventory:client:ItemBox', src, QBCore.Shared.Items[Config.RewardItem], "add")
        elseif Config.Framework == 'ox' then
            exports.ox_inventory:AddItem(src, Config.RewardItem, finalCount)
        end

        TriggerClientEvent("parcel:notify", src,
            ("You received %sx %s | Rep: %s | Level: %s"):format(finalCount, Config.RewardItem, rep, level))
    end
end)

-- Cleanup on disconnect
AddEventHandler("playerDropped", function()
    local src = source
    playerState[src] = nil
    lastDelivery[src] = nil
    playerReputation[src] = nil
end)
