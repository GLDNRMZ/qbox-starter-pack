fx_version 'cerulean'
game 'gta5'
lua54 'yes'

name 'pack_fuelstate'
author 'Qbox Starter Pack'
description 'Fuel bridge: keeps the ox_fuel-style vehicle state bag (Entity(vehicle).state.fuel) and lc_fuel in step, so scripts written for ox_fuel keep working with lc_fuel.'
version '1.0.0'

client_script 'client.lua'

dependency 'lc_fuel'
