-- Qbox Starter Pack: items that make the player carry them in both hands (carry animation and a prop) while they are
-- in the inventory. Set up for this pack's bulky stolen goods: bl_houserobbery's TVs and appliances, and
-- sd-parceltheft's boxed goods. Prop placements are taken from the creator's example config.
-- (The creator's `boombox` entry is left out: the boombox item places snipe-boombox's speaker.)

local boxCarry = {
    dict = 'anim@heists@box_carry@',
    clip = 'idle',
    flag = 51
}

local function box(model, pos, rot)
    return {
        blockVehicle = true,
        anim = boxCarry,
        prop = {
            bone = 60309,
            model = model,
            placement = { pos = pos, rot = rot },
        },
    }
end

local heistBox = box(`hei_prop_heist_box`, vector3(0.025000, 0.080000, 0.255000), vector3(-145.000000, 290.000000, 0.000000))

local config = {
    -- bl_houserobbery
    ['small_tv'] = box(`prop_tv_06`, vector3(0.115, 0.33000, 0.26), vector3(-130.0, 114.0, 2.0)),
    ['television1'] = box(`prop_tv_flat_01`, vector3(-0.015, 0.21, 0.325), vector3(-126.0, 107.0, 6.0)),
    ['television2'] = box(`prop_tv_flat_01`, vector3(-0.015, 0.21, 0.325), vector3(-126.0, 107.0, 6.0)),
    ['microwave'] = box(`prop_microwave_1`, vector3(0.14, -0.005, 0.26), vector3(-132.00, 111.0, 0.0)),
    ['printer'] = box(`prop_printer_01`, vector3(0.12, -0.025, 0.275), vector3(44.0, -77.0, 168.0)),
    ['coffee_machine'] = box(`prop_coffee_mac_02`, vector3(0.12, -0.025, 0.275), vector3(44.0, -77.0, 168.0)),

    -- sd-parceltheft: boxed goods
    ['stolen_toaster_01'] = heistBox,
    ['stolen_laptop_01a'] = heistBox,
    ['stolen_mixer_01'] = heistBox,
    ['stolen_coffemac_02'] = heistBox,
}

return config
