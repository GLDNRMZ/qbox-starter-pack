"""Edits the recipe makes on the server owner's machine during install, with txAdmin's replace_string.

Used for resources whose license does not let the pack host a modified copy of their files
(nv_loadingscreen: "download only from the original GitHub repository", no modified redistribution;
VehicleDeformation: no publishing of modified files except a fork of the official repository;
pickle_rental: changed copies only under the Pickle License).
The pack repository holds only these search/replace rules; the resource itself is downloaded untouched
from its creator and edited locally, like a server owner editing their own config.

Each edit: (file relative to the resource, JavaScript regex, literal replacement).
txAdmin runs `text.replace(new RegExp(search, 'g'), replace)`, so never put `$` in a replacement.
tools/run_recipe.py fails the build when a search matches nothing, so creator changes are caught.
"""

NV_TIPS = '''const tipsConfig = [
    {
        title: "Welcome to the city",
        text: "New here? Type /tutorial once you have loaded in for a tour of the places worth knowing.",
        img: "",
        timeout: 10
    },
    {
        title: "Your phone",
        text: "Press F1 to open your phone. Messages, calls, banking, maps, garages and more are all in there.",
        img: "",
        timeout: 10
    },
    {
        title: "Interacting",
        text: "Hold Left Alt and look at people, vehicles and objects to see what you can do with them.",
        img: "",
        timeout: 10
    },
    {
        title: "Getting a job",
        text: "Visit City Hall for legal jobs, or look for job blips on the map. Press F10 to switch between your jobs.",
        img: "",
        timeout: 10
    },
    {
        title: "Quick menus",
        text: "Tab opens your inventory, Z opens the radial menu, and B buckles your seatbelt.",
        img: "",
        timeout: 10
    },
];'''

INSTALL_EDITS = {
    'pickle_rental': [
        # Pickle License: changed copies may only be shared under the Pickle License, so the pack edits on install
        # instead of hosting a changed config.
        ('config.lua', r'Config\.Debug = true', 'Config.Debug = false'),
        # Rented vehicles get keys from qbx_vehiclekeys (its qb-compatible client event).
        ('config.lua', r'-- Replace this line with your export / event to give keys for your vehicle\.', 'TriggerEvent("vehiclekeys:client:SetOwner", plate)'),
        # An everyday car instead of the Adder supercar for $400.
        # (Three single-line edits: replacements cannot use $1, and the lookahead picks the Adder's price only.)
        ('config.lua', r'label = "Adder",', 'label = "Asea",'),
        ('config.lua', r'model = `adder`,', 'model = `asea`,'),
        ('config.lua', r'price = 400,(?=\s*groups = nil[^\n]*\s*\},\s*\{\s*label = "Blade")', 'price = 150,'),
    ],
    'VehicleDeformation': [
        # License: no publishing of modified files. The creator ships debug printing on, which logged every
        # damaged vehicle it loaded to each player's F8 console.
        ('client/deformation.lua', r'local DEBUG = true', 'local DEBUG = false'),
    ],
    'nv_loadingscreen': [
        # The default config advertises the creator's own server and staff; start neutral instead.
        ('html/config.js', r'var staff_team = \[[\s\S]*?\n\]', 'var staff_team = []'),
        ('html/config.js', r'const showStaffTeam = true', 'const showStaffTeam = false'),
        ('html/config.js', r'const tipsConfig = \[[\s\S]*?\n\];', NV_TIPS),
        ('html/config.js', r'const name = "[^"\n]*"', 'const name = "<strong>YOUR</strong> SERVER"'),
        ('html/config.js', r'const underName = "[^"\n]*"', 'const underName = "ROLE<b>PLAY</b>"'),
        ('html/config.js', r'const desc = "[^"\n]*"', 'const desc = "Change this text in resources/[other]/nv_loadingscreen/html/config.js"'),
        ('html/config.js', r'const discord = "[^"\n]*"', 'const discord = ""'),
    ],
}
