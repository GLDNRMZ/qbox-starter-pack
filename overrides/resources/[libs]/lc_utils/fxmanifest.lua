-- Qbox Starter Pack: uses oxmysql's MySQL library (the pack has no mysql-async; oxmysql provides the same functions).
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
fx_version 'cerulean'
game 'gta5'
author 'LixeiroCharmoso'

ui_page "nui/index.html"

lua54 'yes'

client_scripts {
	"functions/client/*.lua",
	"custom_scripts/client/*.lua",
	"frameworks/qbcore/client.lua",
	"frameworks/esx/client.lua",
	"frameworks/qbox/client.lua",
	"frameworks/standalone/client.lua",
}

server_scripts {
	"@oxmysql/lib/MySQL.lua",
	"functions/server/*.lua",
	"functions/server/*.js",
	"custom_scripts/server/*.lua",
	"frameworks/qbcore/server.lua",
	"frameworks/esx/server.lua",
	"frameworks/qbox/server.lua",
	"frameworks/standalone/server.lua",
}

shared_scripts {
	"config.lua",
	"functions/shared.lua",
	"lang/*.lua"
}

files {
	"version",
	"functions/loader.lua",
	"nui/index.html",
	"nui/index.js",
	"nui/js/*",
	"nui/css/*"
}
