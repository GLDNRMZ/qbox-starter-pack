-- Qbox Starter Pack: the last stop shows WIWANG Apartments, where LNS_Housing gives every player a starter apartment (the creator's stop was the Pink Cage Motel, which has no rooms to rent in this pack).
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
return {
    Tutorials = {
        {
            title = 'Premium Deluxe Motorsport',
            desc = 'Need a new whip to zoom in? or maybe you\'re just a degenerate that uses a vehicle trunk as storage!',
            camCoords = vec4(-71.48, -1107.41, 29.15, 289.75),
        },
        {
            title = 'Police Department',
            desc = 'Need a weapons license? Feel like being a snitch? Hit up your local police department.',
            camCoords = vec4(414.04, -965.19, 31.92, 226.37),
        },
        {
            title = 'Pillbox Medical',
            desc = 'If you suck at driving, you will probably be here a lot. Be sure not to treat EMS like bandage bots.',
            camCoords = vec4(282.46, -554.34, 44.34, 204.76),
        },
        {
            title = 'WIWANG Apartments',
            desc = 'Your starter apartment is here, and the key is already in your pockets. Talk to the receptionist inside. Want a real house? Ask a real estate agent.',
            camCoords = vec4(-813.0, -673.0, 34.5, 143.7),
        }
    },
    EndCoords = vec4(196.54, -932.88, 29.7, 330.3), -- this is where it will put you after the tutorial.
    EnableTestCommand = true,
}
