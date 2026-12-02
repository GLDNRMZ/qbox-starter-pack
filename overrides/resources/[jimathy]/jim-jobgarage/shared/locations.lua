-- Qbox Starter Pack: only the mechanic garage at Benny's is kept, with work vehicles. The creator's police and EMS examples are removed: qbx_police and qbx_ambulancejob already have vehicle garages, the EMS one pointed at the old hospital, and the police one put heavy armour and a door ram in every car. Add garages for other jobs here.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
--[[	LIST OF POSSIBLE VEHICLE MODIFIERS   ]]--
-- Using these will change how each vehicle spawns
-- This can be used for making sure the vehicles comes out exactly how you want it to

-- CustomName = "Police Car", this will show a custom override name for your vehicles so you don't need to add them to your vehicles.lua
-- rank = { 2, 4 }, -- This specifes which grades can see it, and only these grades
-- grade = 4, -- This specifies the lowest grade and above that can see the vehicle
-- colors = { 136, 137 }, -- This is the colour index id of the vehicle, Primary and Secondary in that order
-- bulletproof = true, -- This determines if the tyres are bullet proof (don't ask me why, I was asked to add this)
-- livery = 1, -- This sets the livery id of the vehicle, (most mod menus would number them or have them in number order) 0 = stock
-- extras = { 1, 5 }, -- This enables the selected extras on the vehicle
-- performance = "max", this sets the stats to max if available
-- performance = { 2, 3, 3, 2, 4, true }, -- This allows more specific settings for each upgrade level, in order: engine, brakes, suspension, transmission, armour, turbo
-- trunkItems = { }, -- Use this to add items to the trunk of the vehicle when it is spawned

-- ANY VEHICLE, BOATS, POLICE CARS, EMS VEHICLES OR EVEN PLANES CAN BE ADDED.

Locations = {
    { 	zoneEnable = true,
        job = "mechanic",
        garage = {
            spawn = vec4(-179.34, -1285.27, 30.83, 89.24),  -- Where the car will spawn
            out = vec4(-177.1, -1282.25, 31.3, 179.01),	-- Where the parking stand is
            list = {
                ["burrito3"] = { },
                ["towtruck"] = { },
                ["flatbed"] = { },
            },
        },
    },
}
