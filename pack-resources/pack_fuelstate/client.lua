-- Qbox Starter Pack fuel bridge.
--
-- Many resources in the pack were written for ox_fuel. They set or read a vehicle's fuel through its
-- replicated state bag: Entity(vehicle).state.fuel. lc_fuel keeps fuel in the game's own fuel level
-- instead. This keeps the two in step:
--   1. When any script sets state.fuel, the vehicle's owner applies it through lc_fuel.
--   2. The driver's vehicle reports its real fuel level back to state.fuel every few seconds, so
--      scripts that read state.fuel (vehicle push, job checks) see the right value.

local THRESHOLD = 0.5 -- litres; smaller differences are ignored so the two directions do not ping-pong

AddStateBagChangeHandler('fuel', nil, function(bagName, _, value)
    if type(value) ~= 'number' then return end
    local vehicle = GetEntityFromStateBagName(bagName)
    if vehicle == 0 or not DoesEntityExist(vehicle) or not NetworkHasControlOfEntity(vehicle) then return end
    if math.abs(GetVehicleFuelLevel(vehicle) - value) < THRESHOLD then return end
    exports.lc_fuel:SetFuel(vehicle, value + 0.0)
end)

CreateThread(function()
    while true do
        local ped = PlayerPedId()
        local vehicle = GetVehiclePedIsIn(ped, false)
        if vehicle ~= 0 and GetPedInVehicleSeat(vehicle, -1) == ped and NetworkHasControlOfEntity(vehicle) then
            local level = GetVehicleFuelLevel(vehicle)
            local state = Entity(vehicle).state.fuel
            if type(state) ~= 'number' or math.abs(state - level) >= 1.0 then
                Entity(vehicle).state:set('fuel', level, true)
            end
            Wait(2000)
        else
            Wait(1000)
        end
    end
end)
