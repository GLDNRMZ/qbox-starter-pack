-- Qbox Starter Pack: the anchor key is J. The default, N, is FiveM's push-to-talk key.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
return {
    anchorKey = 'J',                -- Keybind to toggle anchor
    timeToLowerAndRaiseAnchor = 3,  -- How long it takes to raise/lower the anchor
    killEngineWhenLowered = true,   -- If the engine should be killed when anchor is lowered

    playSound = function(entity)    -- Trigger sound when using anchor

    end
}
