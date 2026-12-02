-- Qbox Starter Pack: GTA's vehicle-name popup (component 6) is hidden as well, as cx-hud recommends: cx-hud shows the vehicle name itself.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
return {
    disable = {
        -- https://docs.fivem.net/natives/?_0x6806C51AD12B83B8
        hudComponents = {1, 2, 3, 4, 6, 7, 9, 13, 19, 20, 21, 22},

        -- https://docs.fivem.net/docs/game-references/controls/
        controls = {37},

        -- the small white dot in the middle of the screen when aiming with a weapon.
        recticle = true,
    }
}
