fx_version 'cerulean'
game 'gta5'
lua54 'yes'

name 'qbx_idcard'
author 'Qbox Starter Pack'
description 'Compatibility shim: answers qbx_idcard exports with bl_idcard, so Qbox resources that call qbx_idcard (qbx_cityhall) work with bl_idcard.'
version '1.0.0'

server_script 'server.lua'

dependency 'bl_idcard'
