-- Qbox Starter Pack: ticket money is not paid into a `cityhall` society account, which this pack does not create; the fee simply leaves the economy.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
Config = {
	Lan = "en",

	System = {
		Debug = false,
		Notify = "gta",
		drawText = "gta",
	},

	General = {
		ShowTrainBlips = true,			-- Show nearby train blips
		showStationBlips = true,
		requireMetroTicket = true,		-- Do metro trains require tickets
		chargeBank = true,				-- charge players bank account
		chargeAmount = 100,				-- amount per ticket
		societyAccount = "",	-- Society account to fund when

		seatPlayer = true,				-- Forcibly seat player in train saet, if false they are allowed to walk around
	},
}
