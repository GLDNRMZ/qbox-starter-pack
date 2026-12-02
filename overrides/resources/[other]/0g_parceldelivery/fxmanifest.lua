-- Qbox Starter Pack: loads ox_lib, which the client uses for notifications, progress bars and targets but the original manifest never loaded.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
fx_version 'cerulean'
game 'gta5'

author 'ZerOGravity Freebie'
description 'Parcel Delivery Job - Multi Framework (ESX/QB/OX/None) with Reputation, Cooldown, Props, Animations, Progress'
version '1.0.0'

shared_scripts {
    '@ox_lib/init.lua',
    'config.lua',
}
client_script 'client.lua'
server_script 'server.lua'

lua54 'yes'
