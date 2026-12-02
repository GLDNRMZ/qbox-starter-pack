-- Qbox Starter Pack: the ticket is charged at the configured price. The original charged whatever price the player's game sent, so a cheater could send any amount, including a negative one.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
RegisterNetEvent(getScript()..":server:buyTicket", function(price, chargeType)
    local src = source
    price = Config.General.chargeAmount
    chargePlayer(price, chargeType, src)

    if Config.General.societyAccount and Config.General.societyAccount ~= "" then
        fundSociety(Config.General.societyAccount, price)
    end
end)
