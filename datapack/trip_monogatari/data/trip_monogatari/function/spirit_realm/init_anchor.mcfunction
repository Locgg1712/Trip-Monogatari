tag @s remove tm.sp_needs_init
execute if entity @s[tag=tm.spirit_gate_core] run function trip_monogatari:spirit_realm/gate/spawn_gate
execute if entity @s[tag=tm.spirit_cartographer_anchor] run function trip_monogatari:spirit_realm/cartographer/spawn
execute if entity @s[tag=tm.spirit_return_gate] run function trip_monogatari:spirit_realm/gate/spawn_return
execute if entity @s[tag=tm.spirit_anchor.cinderheart] run function trip_monogatari:spirit_realm/spirits/spawn_cinderheart
execute if entity @s[tag=tm.spirit_anchor.nymara] run function trip_monogatari:spirit_realm/spirits/spawn_nymara
execute if entity @s[tag=tm.spirit_anchor.zephyra] run function trip_monogatari:spirit_realm/spirits/spawn_zephyra
execute if entity @s[tag=tm.spirit_anchor.terrava] run function trip_monogatari:spirit_realm/spirits/spawn_terrava
execute if entity @s[tag=tm.spirit_pedestal.FIRE] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_fire
execute if entity @s[tag=tm.spirit_pedestal.WATER] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_water
execute if entity @s[tag=tm.spirit_pedestal.AIR] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_air
execute if entity @s[tag=tm.spirit_pedestal.EARTH] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_earth
