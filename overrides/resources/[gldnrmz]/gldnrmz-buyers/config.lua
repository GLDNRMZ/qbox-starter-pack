-- Qbox Starter Pack version of gldnrmz-buyers/config.lua.
-- Same options as the original. What changed:
--   * Drug Dealer buys the finished drugs md-drugs makes (and Qbox's base drug items).
--   * Pawn Shop buys jim-mining jewellery and the loot from bl_houserobbery, sd-parceltheft and
--     qbx_jewelery. Its society cut is off: the pack has no "pawn" society account.
--   * Meat grinder, Rx buyer and fish buyer removed: xrb-hunting, md-drugs and wasabi_fishing
--     each have their own buyers.

Config = {}

-- Where society commission is paid.
-- Options: 'Renewed-Banking', 'qb-banking', 'qb-management', 'okokBanking', 'esx_banking', 'custom'
Config.BankScript = 'Renewed-Banking'

Config.MaxSellDistance = 10.0 -- Server-side max distance (meters) from the buyer to negotiate/sell
Config.SpawnDistance = 75.0   -- Peds only exist while a player is within this range
Config.QuoteTimeout = 120     -- Seconds a negotiated price list stays valid
Config.RelocateMinutes = 60   -- How often randomized buyers move (0 = only on restart)
Config.Logging = true         -- Log sales through ox_lib's logger (set up ox:logger convars)

--[[
    dispatch.call(shopId, coords) runs on the selling player's client.
    Errors are caught, so a missing dispatch resource won't break selling.
]]

Config.Shops = {
    ['drugdealer'] = {
        label = "Drug Dealer",
        model = 'cs_manuel',
        pedScenario = "WORLD_HUMAN_AA_SMOKE",
        randomizeLocations = true,
        locations = {
            vector4(-314.55, -1650.65, 30.85, 296.58),
            vector4(255.33, -1607.81, 30.52, 257.31),
            vector4(341.42, -1270.68, 31.09, 91.95),
            vector4(-156.28, -670.97, 33.5, 342.29),
            vector4(76.99, -871.88, 30.51, 56.77),
            vector4(-676.25, -995.57, 16.94, 230.28),
            vector4(-43.74, -1248.33, 28.34, 254.19),
            vector4(360.78, -1233.7, 31.51, 69.67),
            vector4(1004.5, -1573.01, 29.81, 6.29),
            vector4(871.63, -158.14, 77.34, 196.98),
            vector4(179.05, 293.17, 106.37, 336.12),
            vector4(-1518.39, 406.2, 106.88, 224.41),
            vector4(-1981.62, 203.78, 85.6, 136.78),
            vector4(-1952.47, -278.09, 40.97, 82.27),
            vector4(-1945.94, -547.59, 13.73, 132.09),
            vector4(-1477.58, -677.67, 28.04, 114.52),
            vector4(-787.36, -912.13, 17.09, 269.44),
            vector4(140.47, -286.61, 49.45, 32.48),
            vector4(262.42, 750.58, 198.7, 23.5),
            vector4(20.59, 338.08, 110.49, 125.43),
        },
        timeRestricted = true,
        open = 20,
        close = 7,
        restrictedJobs = { ['police'] = true, ['bcso'] = true, ['sasp'] = true },
        progress = {
            duration = 20000,
            label = 'Negotiating Price..',
        },
        animation = {
            dict = "amb@world_human_stand_guard@male@idle_a",
            anim = "idle_a",
        },
        blip = {
            enabled = false,
            sprite = 431,
            color = 5,
            scale = 0.8,
            label = "Drug Dealer"
        },
        dispatch = {
            enabled = true,
            chance = 90,
            -- community_bridge sends it to whatever dispatch you run (ps-dispatch in this pack).
            call = function(_shopId, coords)
                exports.community_bridge:Dispatch().SendAlert({
                    message = 'Solicitation', code = '10-82', coords = coords, jobs = { 'police' },
                    blipData = { sprite = 279, color = 8, scale = 1.0 },
                })
            end,
        },
        items = {
            ['cokebaggy']            = { price = { min = 100, max = 140 }, label = 'Bag of Coke' },
            ['cokebaggystagetwo']    = { price = { min = 130, max = 170 }, label = 'Bag of Coke (Tier 2)' },
            ['cokebaggystagethree']  = { price = { min = 160, max = 210 }, label = 'Bag of Coke (Tier 3)' },
            ['baggedcracked']        = { price = { min = 80, max = 120 },  label = 'Bag of Crack' },
            ['baggedcrackedstagetwo']   = { price = { min = 100, max = 140 }, label = 'Bag of Crack (Tier 2)' },
            ['baggedcrackedstagethree'] = { price = { min = 120, max = 170 }, label = 'Bag of Crack (Tier 3)' },
            ['heroin_ready']         = { price = { min = 110, max = 150 }, label = 'Heroin Syringe' },
            ['heroin_readystagetwo'] = { price = { min = 140, max = 180 }, label = 'Heroin Syringe (Tier 2)' },
            ['heroin_readystagethree'] = { price = { min = 170, max = 220 }, label = 'Heroin Syringe (Tier 3)' },
            ['methbags']             = { price = { min = 130, max = 170 }, label = 'Bag of Meth' },
            ['smiley_tabs']          = { price = { min = 60, max = 90 },   label = 'LSD Tabs' },
            ['shrooms']              = { price = { min = 40, max = 70 },   label = 'Shrooms' },
            ['cupoflean']            = { price = { min = 60, max = 90 },   label = 'Cup of Lean' },
            ['blunt']                = { price = { min = 40, max = 60 },   label = 'Blunt' },
            ['crack_baggy']          = { price = { min = 80, max = 120 },  label = 'Bag of Crack' },
            ['xtcbaggy']             = { price = { min = 60, max = 90 },   label = 'Bag of XTC' },
            ['oxy']                  = { price = { min = 120, max = 150 }, label = 'Oxycodone' },
            ['meth']                 = { price = { min = 130, max = 170 }, label = 'Meth' },
            ['joint']                = { price = { min = 30, max = 50 },   label = 'Joint' },
            ['weed_white-widow']     = { price = { min = 80, max = 120 },  label = 'White Widow' },
            ['weed_skunk']           = { price = { min = 80, max = 120 },  label = 'Skunk' },
            ['weed_purple-haze']     = { price = { min = 80, max = 120 },  label = 'Purple Haze' },
            ['weed_og-kush']         = { price = { min = 80, max = 120 },  label = 'OG Kush' },
            ['weed_amnesia']         = { price = { min = 80, max = 120 },  label = 'Amnesia Haze' },
            ['weed_ak47']            = { price = { min = 80, max = 120 },  label = 'AK-47 Weed' },
        }
    },

    ['pawnshop'] = {
        label = "Pawn Shop",
        model = 'a_m_m_paparazzi_01',
        pedScenario = "WORLD_HUMAN_STAND_IMPATIENT",
        randomizeLocations = false,
        locations = {
            vec4(-1457.73, -401.52, 34.84, 210.67),
        },

        timeRestricted = false,
        open = 8,
        close = 20,
        restrictedJobs = {},
        progress = {
            duration = 7000,
            label = 'Appraising Items..',
        },

        animation = {
            dict = "amb@world_human_stand_guard@male@idle_a",
            anim = "idle_a",
        },

        blip = {
            enabled = true,
            sprite = 431,
            color = 5,
            scale = 0.8,
            label = "Pawn Shop"
        },

        dispatch = {
            enabled = false,
            chance = 0,
            call = function() end
        },

        society = {
            enabled = false,    -- no "pawn" society exists in this pack; enable after you create one
            account = "pawn",
            percent = 10,
        },

        items = {
            -- jim-mining jewellery
            ['goldchain']                 = { price = { min = 350, max = 350 }, label = 'Gold Chain' },
            ['gold_ring']                 = { price = { min = 250, max = 250 }, label = 'Gold Ring' },
            ['diamond_ring']              = { price = { min = 800, max = 800 }, label = 'Diamond Ring' },
            ['ruby_ring']                 = { price = { min = 450, max = 450 }, label = 'Ruby Ring' },
            ['sapphire_ring']             = { price = { min = 500, max = 500 }, label = 'Sapphire Ring' },
            ['emerald_ring']              = { price = { min = 600, max = 600 }, label = 'Emerald Ring' },
            ['silver_ring']               = { price = { min = 50, max = 50 },   label = 'Silver Ring' },
            ['diamond_ring_silver']       = { price = { min = 550, max = 550 }, label = 'Silver Diamond Ring' },
            ['ruby_ring_silver']          = { price = { min = 250, max = 250 }, label = 'Silver Ruby Ring' },
            ['sapphire_ring_silver']      = { price = { min = 300, max = 300 }, label = 'Silver Sapphire Ring' },
            ['emerald_ring_silver']       = { price = { min = 400, max = 400 }, label = 'Silver Emerald Ring' },
            ['diamond_necklace']          = { price = { min = 900, max = 900 }, label = 'Diamond Necklace' },
            ['ruby_necklace']             = { price = { min = 500, max = 500 }, label = 'Ruby Necklace' },
            ['sapphire_necklace']         = { price = { min = 550, max = 550 }, label = 'Sapphire Necklace' },
            ['emerald_necklace']          = { price = { min = 650, max = 650 }, label = 'Emerald Necklace' },
            ['silverchain']               = { price = { min = 60, max = 60 },   label = 'Silver Chain' },
            ['diamond_necklace_silver']   = { price = { min = 600, max = 600 }, label = 'Silver Diamond Necklace' },
            ['ruby_necklace_silver']      = { price = { min = 300, max = 300 }, label = 'Silver Ruby Necklace' },
            ['sapphire_necklace_silver']  = { price = { min = 350, max = 350 }, label = 'Silver Sapphire Necklace' },
            ['emerald_necklace_silver']   = { price = { min = 450, max = 450 }, label = 'Silver Emerald Necklace' },
            ['goldearring']               = { price = { min = 200, max = 200 }, label = 'Gold Earring' },
            ['diamond_earring']           = { price = { min = 700, max = 700 }, label = 'Diamond Earring' },
            ['ruby_earring']              = { price = { min = 350, max = 350 }, label = 'Ruby Earring' },
            ['sapphire_earring']          = { price = { min = 400, max = 400 }, label = 'Sapphire Earring' },
            ['emerald_earring']           = { price = { min = 500, max = 500 }, label = 'Emerald Earring' },
            ['silverearring']             = { price = { min = 40, max = 40 },   label = 'Silver Earring' },
            ['diamond_earring_silver']    = { price = { min = 450, max = 450 }, label = 'Silver Diamond Earring' },
            ['ruby_earring_silver']       = { price = { min = 200, max = 200 }, label = 'Silver Ruby Earring' },
            ['sapphire_earring_silver']   = { price = { min = 250, max = 250 }, label = 'Silver Sapphire Earring' },
            ['emerald_earring_silver']    = { price = { min = 350, max = 350 }, label = 'Silver Emerald Earring' },

            -- store / jewellery robbery loot
            ['10kgoldchain']              = { price = { min = 400, max = 400 },   label = '10k Gold Chain' },
            ['rolex']                     = { price = { min = 1500, max = 1500 }, label = 'Golden Watch' },
            ['diamond']                   = { price = { min = 2500, max = 2500 }, label = 'Diamond' },
            ['goldbar']                   = { price = { min = 3500, max = 3500 }, label = 'Gold Bar' },

            -- bl_houserobbery furniture
            ['toaster']                   = { price = { min = 60, max = 60 },   label = 'Toaster' },
            ['microwave']                 = { price = { min = 60, max = 60 },   label = 'Microwave' },
            ['boombox']                   = { price = { min = 120, max = 120 }, label = 'Boombox' },
            ['television1']               = { price = { min = 150, max = 150 }, label = 'Old TV' },
            ['television2']               = { price = { min = 300, max = 300 }, label = 'TV' },
            ['small_tv']                  = { price = { min = 120, max = 120 }, label = 'Small TV' },
            ['vcr']                       = { price = { min = 60, max = 60 },   label = 'VCR' },
            ['console']                   = { price = { min = 250, max = 250 }, label = 'Games Console' },
            ['laptop']                    = { price = { min = 250, max = 250 }, label = 'Laptop' },
            ['printer']                   = { price = { min = 150, max = 150 }, label = 'Printer' },
            ['camera']                    = { price = { min = 200, max = 200 }, label = 'Camera' },
            ['telescope']                 = { price = { min = 300, max = 300 }, label = 'Telescope' },
            ['coffee_machine']            = { price = { min = 70, max = 70 },   label = 'Coffee Machine' },
            ['floor_lamp']                = { price = { min = 40, max = 40 },   label = 'Floor Lamp' },
            ['tall_plant_vase']           = { price = { min = 40, max = 40 },   label = 'Plant Vase' },
            ['wok']                       = { price = { min = 25, max = 25 },   label = 'Wok' },
            ['bong']                      = { price = { min = 50, max = 50 },   label = 'Bong' },

            -- sd-parceltheft loot
            ['gold_watch']                = { price = { min = 300, max = 300 }, label = 'Gold Watch' },
            ['purse']                     = { price = { min = 80, max = 80 },   label = 'Purse' },
            ['stolen_toaster_01']         = { price = { min = 80, max = 80 },   label = 'Boxed Toaster' },
            ['stolen_laptop_01a']         = { price = { min = 350, max = 350 }, label = 'Boxed Laptop' },
            ['stolen_mixer_01']           = { price = { min = 100, max = 100 }, label = 'Boxed Mixer' },
            ['stolen_coffemac_02']        = { price = { min = 120, max = 120 }, label = 'Boxed Coffee Machine' },

            -- tools
            ['WEAPON_GOLFCLUB']           = { price = { min = 80, max = 80 },   label = 'Golf Club' },
            ['WEAPON_WRENCH']             = { price = { min = 50, max = 50 },   label = 'Wrench' },
            ['WEAPON_POOLCUE']            = { price = { min = 50, max = 50 },   label = 'Pool Cue' },
        }
    },
}
