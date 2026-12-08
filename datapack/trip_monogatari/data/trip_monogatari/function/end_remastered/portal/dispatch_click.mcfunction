tag @s add tm.acting_player
execute at @s as @e[type=minecraft:interaction,tag=tm.portal_slot,distance=..7,nbt={interaction:{}},limit=1] at @s run function trip_monogatari:end_remastered/portal/try_socket_frame
tag @s remove tm.acting_player
