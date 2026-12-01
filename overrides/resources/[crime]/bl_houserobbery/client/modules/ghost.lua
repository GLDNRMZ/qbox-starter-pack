-- Qbox Starter Pack: its own modules are required by full name (`@bl_houserobbery/...`). ox_lib's require picks the resource from the call stack, and inside an ox_lib callback that is ox_lib itself, so `require 'data.houses'` failed with "module 'data.houses' not found". Every require is changed, so each module still loads once.
-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.
local store = require '@bl_houserobbery/client.modules.store'
local currentHouse = store.currentHouse
local utils = require '@bl_houserobbery/client.utils'

return function(coords)
    local ghostData = require '@bl_houserobbery/data.ghosts'

    local ghost = utils.spawnLocalObject(ghostData.models[math.random(#ghostData.models)], coords)
    currentHouse.objects[#currentHouse.objects + 1] = ghost
    SetEntityCollision(ghost, false, false)
    SetEntityHeading(ghost, coords.w-180.0)

    local anim = ghostData.anim
    lib.requestAnimDict(anim.dict)
    PlayEntityAnim(ghost, anim.name, anim.dict, 1000.0, true, true, true, 0, 136704)
    RemoveAnimDict(anim.dict)

    local ptfx = ghostData.ptfx
    lib.requestNamedPtfxAsset(ptfx.name)
    UseParticleFxAsset(ptfx.name)
    local ptfxId = StartParticleFxLoopedOnEntity(ptfx.effect, ghost, 0.0, 0.0, 0.7, 0.0, 0.0, 0.0, 1.0, false, false, false)

    currentHouse.ptfx[#currentHouse.ptfx + 1] = ptfxId
    SetParticleFxLoopedEvolution(ptfxId, 'smoke', 10.0, true)
    RemoveNamedPtfxAsset(ptfx.name)
end
