# Only sweeps unanchored naturally decaying leaves (distance=7, persistent=false) around a player holding an axe
scoreboard players set @s tm.fld_cd 2
execute positioned ~-3 ~1 ~-3 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~0 ~1 ~-3 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~3 ~1 ~-3 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~-3 ~1 ~0 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~0 ~1 ~0 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~3 ~1 ~0 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~-3 ~1 ~3 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~0 ~1 ~3 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
execute positioned ~3 ~1 ~3 run function trip_monogatari:mechanic/fast_leaf_decay/check_column
