execute if score #ws_landed tm.misc matches 1 run return 0
execute if block ~ ~ ~ #trip_monogatari:waystone_passable if block ~ ~1 ~ #trip_monogatari:waystone_passable unless block ~ ~-1 ~ #trip_monogatari:waystone_hazard run function trip_monogatari:survival/waystones/commit_tp
