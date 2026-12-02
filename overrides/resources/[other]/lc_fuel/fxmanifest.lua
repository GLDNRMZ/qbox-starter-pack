-- Qbox Starter Pack: uses oxmysql's MySQL library (the pack has no mysql-async; oxmysql provides the same functions).
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
fx_version 'cerulean'
game 'gta5'
author 'LixeiroCharmoso'
name 'lc_fuel'

ui_page "nui/ui.html"

lua54 'yes'

escrow_ignore {
	'**'
}

client_scripts {
	"client/client.lua",
	"client/client_gas.lua",
	"client/client_electric.lua",
	"client/client_refuel.lua",
	"client/client_fuel_chart.lua",
	"client/client_fuel_type.lua",
}

server_scripts {
	"@oxmysql/lib/MySQL.lua",
	"server/server.lua",
}

shared_scripts {
	"lang/*.lua",
	"config.lua",
	"@lc_utils/functions/loader.lua",
}

files {
	"version",
	"nui/lang/*",
	"nui/ui.html",
	"nui/panel.js",
	"nui/scripts/*",
	"nui/css/*",
	"nui/images/*",
	"nui/fonts/Technology.woff",
}

dependency "lc_utils"
provides 'LegacyFuel'

data_file 'DLC_ITYP_REQUEST' 'stream/prop_electric_01.ytyp'
data_file 'DLC_ITYP_REQUEST' 'stream/prop_eletricpistol.ytyp'
