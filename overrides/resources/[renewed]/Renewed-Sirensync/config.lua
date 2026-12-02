-- Qbox Starter Pack: the siren toggle is on G. Its default, Left Alt, is the pack's interact key (ox_target).
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
return {
    Controls = {
        PoliceLights = 'Q',
        policeHorn   = 'E',
        sirenToggle  = 'G',
        sirenCycle   = 'R',
    },
    addonHorns = {
        [`firetruk`] = 'VEHICLES_HORNS_FIRETRUCK_WARNING'
    },

    sirenShutOff = true -- Set to true if you want the siren to automatically shut off when the player exits the vehicle
}
