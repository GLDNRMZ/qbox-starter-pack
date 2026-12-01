-- Qbox Starter Pack: qbx_idcard compatibility shim.
-- This pack uses bl_idcard instead of qbx_idcard. Some Qbox resources still call qbx_idcard's exports
-- (qbx_cityhall issues ID cards with CreateMetaLicense), so this resource takes the qbx_idcard name and
-- forwards those calls to bl_idcard.

---Gives the player the card(s) and returns the first card's metadata (qbx_idcard behaviour).
---@param source integer
---@param licenses string | string[]
---@return table?
exports('CreateMetaLicense', function(source, licenses)
    return exports.bl_idcard:createLicense(source, licenses)
end)

---qbx_idcard returned metadata for an item the caller then adds itself. bl_idcard fills in blank cards the
---first time they are used, so an empty table is the correct answer here: the caller adds a blank card.
---@return table
exports('GetMetaLicense', function()
    return {}
end)
