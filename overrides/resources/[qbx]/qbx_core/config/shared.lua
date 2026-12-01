-- Qbox Starter Pack version of qbx_core/config/shared.lua.
-- Changes from Qbox's default:
--   * phone -> phone_black: the pack uses sd-phone, whose phones are one item per colour.
--   * id_card / driver_license are given blank. bl_idcard fills a blank card in with the character's
--     details and photo the first time it is used (qbx_idcard, which the default called, is replaced).
return {
    serverName = 'Server',
    defaultSpawn = vec4(-540.58, -212.02, 37.65, 208.88),
    notifyPosition = 'top-right', -- 'top' | 'top-right' | 'top-left' | 'bottom' | 'bottom-right' | 'bottom-left'
    ---@type { name: string, amount: integer, metadata: fun(source: number): table }[]
    starterItems = { -- Character starting items
        { name = 'phone_black', amount = 1 },
        { name = 'id_card', amount = 1 },
        { name = 'driver_license', amount = 1 },
        { name = 'water', amount = 2 },
        { name = 'sandwich', amount = 2 },
    }
}
