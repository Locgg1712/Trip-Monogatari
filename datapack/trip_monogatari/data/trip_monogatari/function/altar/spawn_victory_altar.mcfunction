# Called automatically when any of the 20 Bosses is defeated!
# Places a glowing Boss Forge Altar pedestal at the Boss's death spot (skip if an Altar already exists within 4b)
execute align xyz positioned ~0.5 ~ ~0.5 unless entity @e[type=marker,tag=tm.forge_altar,distance=..4] run function trip_monogatari:altar/spawn_victory_altar_exec
