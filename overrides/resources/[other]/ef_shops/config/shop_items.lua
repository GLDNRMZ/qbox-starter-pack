-- Qbox Starter Pack version of ef_shops/config/shop_items.lua (ef_shops is GPL-3.0).
-- Same format as the original; every item is one this pack defines. Change prices and stock freely.
-- The store each list belongs to is set in config/locations.lua (shopItems = "normal", "bar", ...).

---@class ShopItem
---@field id? number internal id number, do not set
---@field name? string item name as referenced in ox_inventory
---@field price number base price of the item
---@field defaultStock? integer the amount of items available in the shop by default
---@field category? string the category of the item in the shop (e.g. 'Snacks', 'Tools', 'Firearms', 'Ammunition', 'Drinks')
---@field license? string the license required to purchase the item
---@field jobs? table<string, number> map of group names to min grade required to access the shop
---@field metadata? table | string metadata for item

---@type table<string, table<string | number, ShopItem>>
local ITEMS = {
	-- 24/7 convenience stores
	normal = {
		water = { price = 2, defaultStock = 100, category = 'Drinks' },
		sprunk = { price = 3, defaultStock = 100, category = 'Drinks' },
		kurkakola = { price = 3, defaultStock = 100, category = 'Drinks' },
		water_bottle = { price = 2, defaultStock = 100, category = 'Drinks' },
		coffee = { price = 4, defaultStock = 50, category = 'Drinks' },
		sandwich = { price = 5, defaultStock = 100, category = 'Food' },
		burger = { price = 8, defaultStock = 50, category = 'Food' },
		tosti = { price = 5, defaultStock = 50, category = 'Food' },
		twerks_candy = { price = 2, defaultStock = 100, category = 'Food' },
		snikkel_candy = { price = 2, defaultStock = 100, category = 'Food' },
		bandage = { price = 15, defaultStock = 50, category = 'Medical' },
		lighter = { price = 2, defaultStock = 50, category = 'General' },
		rolling_paper = { price = 1, defaultStock = 500, category = 'General' },
		redwoodcigs = { price = 25, defaultStock = 50, category = 'General' },
		cardiaquecigs = { price = 25, defaultStock = 50, category = 'General' },
		yukoncigs = { price = 30, defaultStock = 50, category = 'General' },
		notepad = { price = 10, defaultStock = 50, category = 'General' },
		giftbox = { price = 150, defaultStock = 10, category = 'General' },
	},
	-- Rob's Liquor
	bar = {
		water = { price = 2, defaultStock = 50, category = 'Drinks' },
		sprunk = { price = 3, defaultStock = 50, category = 'Drinks' },
		beer = { price = 6, defaultStock = 100, category = 'Alcohol' },
		wine = { price = 15, defaultStock = 50, category = 'Alcohol' },
		vodka = { price = 12, defaultStock = 50, category = 'Alcohol' },
		whiskey = { price = 20, defaultStock = 50, category = 'Alcohol' },
	},
	-- Hardware stores
	hardware = {
		{ name = 'lockpick', price = 20, defaultStock = 50, category = 'Tools' },
		{ name = 'screwdriverset', price = 150, defaultStock = 25, category = 'Tools' },
		{ name = 'repairkit', price = 250, defaultStock = 25, category = 'Vehicle' },
		{ name = 'cleaningkit', price = 40, defaultStock = 50, category = 'Vehicle' },
		{ name = 'tirekit', price = 120, defaultStock = 25, category = 'Vehicle' },
		{ name = 'jerry_can', price = 60, defaultStock = 25, category = 'Vehicle' },
		{ name = 'binoculars', price = 80, defaultStock = 10, category = 'General' },
		{ name = 'boombox', price = 300, defaultStock = 10, category = 'General' },
		{ name = 'spraypaint', price = 60, defaultStock = 50, category = 'Paint' },
		{ name = 'spraycloth', price = 15, defaultStock = 50, category = 'Paint' },
		{ name = 'skining_knife', price = 150, defaultStock = 25, category = 'Hunting' },
		{ name = 'fishingrod', price = 100, defaultStock = 25, category = 'Fishing' },
		{ name = 'fishbait', price = 3, defaultStock = 500, category = 'Fishing' },
		{ name = 'backpack_small', price = 250, defaultStock = 20, category = 'Bags' },
		{ name = 'backpack_medium', price = 600, defaultStock = 10, category = 'Bags' },
		{ name = 'duffel_bag', price = 1500, defaultStock = 5, category = 'Bags' },
		{ name = 'WEAPON_HAMMER', price = 40, defaultStock = 25, category = 'Tools' },
		{ name = 'WEAPON_WRENCH', price = 40, defaultStock = 25, category = 'Tools' },
		{ name = 'WEAPON_CROWBAR', price = 60, defaultStock = 25, category = 'Tools' },
		{ name = 'WEAPON_FLASHLIGHT', price = 30, defaultStock = 25, category = 'Tools' },
	},
	-- Ammu-Nation (firearms need a weapon licence, from City Hall)
	weapons = {
		{ name = 'WEAPON_KNIFE',      price = 80,   defaultStock = 250, category = 'Point Defense' },
		{ name = 'WEAPON_BAT',        price = 45,   defaultStock = 250, category = 'Point Defense' },
		{ name = 'WEAPON_KNUCKLE',    price = 950,  defaultStock = 250, category = 'Point Defense' },
		{ name = 'WEAPON_PISTOL',     price = 2450, defaultStock = 5,    license = "weapon", category = 'Firearms' },
		{ name = 'WEAPON_SNSPISTOL',  price = 1850, defaultStock = 5,    license = "weapon", category = 'Firearms' },
		{ name = 'ammo-9',            price = 4,    defaultStock = 9500, license = "weapon", category = 'Ammunition' },
		{ name = 'ammo-45',           price = 7,    defaultStock = 5500, license = "weapon", category = 'Ammunition' },
		{ name = 'WEAPON_MUSKET',     price = 1650, defaultStock = 10,   license = "weapon", category = 'Hunting' },
		{ name = 'ammo-musket',       price = 10,   defaultStock = 2500, license = "weapon", category = 'Hunting' },
		{ name = 'armour',            price = 800,  defaultStock = 25,   category = 'Protection' },
	},
	-- Digital Den (sd-phone's own phone stores sell every colour; these are the basics)
	electronics = {
		{ name = 'phone_black', price = 400 },
		{ name = 'phone_white', price = 400 },
		{ name = 'radio', price = 85 },
		{ name = 'racing_usb', price = 2500 },
	},
}

local newFormatItems = {}
for category, categoryItems in pairs(ITEMS) do
	local newCategoryItems = {}

	for item, data in pairs(categoryItems) do
		if not data.name then
			data.name = tostring(item)
		end

		newCategoryItems[#newCategoryItems + 1] = data
	end

	table.sort(newCategoryItems, function(a, b)
		return a.name < b.name
	end)

	newFormatItems[category] = newCategoryItems
end

return newFormatItems
