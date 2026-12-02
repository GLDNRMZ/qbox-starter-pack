-- Qbox Starter Pack: loads Qbox's player data (needed in qbx mode), and runs only the two businesses set in GTA's own interiors, Vanilla Unicorn and Tequi-la-la. The other locations need custom interiors (MLOs), and its default Burger Shot would clash with randol_burgershot.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
fx_version 'cerulean'
game 'gta5'

description 'md-jobs'
version '1.0.0'

shared_scripts {
    'shared/**.lua',
    '@ox_lib/init.lua',
}

client_script {
    'client/**.lua',
    '@qbx_core/modules/playerdata.lua',
}
server_script{
    '@oxmysql/lib/MySQL.lua',
    'server/unusedLocations.lua/vu_base.lua',
    'server/unusedLocations.lua/tequilala_base.lua',
    'server/functions.lua',
    'server/jobs.lua',
    'server/catering.lua',
    'server/closedshops.lua',
    'server/consumables.lua',
    'server/server.lua',
    'server/sql.lua'
}

dependencies {
    'oxmysql',
    'ox_lib'
}

lua54 'yes'
