# Triggered when a player tosses Forge Altar Core onto Smithing Table / Lodestone / Chiseled Polished Blackstone
execute align xyz positioned ~0.5 ~0.65 ~0.5 unless entity @e[type=marker,tag=tm.forge_altar,distance=..2] run function trip_monogatari:altar/activate_from_core_exec
