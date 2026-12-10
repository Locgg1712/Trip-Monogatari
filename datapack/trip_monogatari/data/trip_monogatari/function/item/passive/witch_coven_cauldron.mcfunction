# Zero-Tick V2 Ability: Tam Nguyền Cận Chiến (Luân Phiên 3 Chị Em)
particle minecraft:witch ~ ~1 ~ 0.45 0.45 0.45 0.06 14 force
playsound minecraft:entity.witch.throw player @a[distance=..16] ~ ~ ~ 0.5 1.2
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 4.. run scoreboard players set @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 1 run function trip_monogatari:item/passive/sub_witch_kaidaia
execute if score @p[distance=..7] tm.combo matches 2 run function trip_monogatari:item/passive/sub_witch_malificaia
execute if score @p[distance=..7] tm.combo matches 3 run function trip_monogatari:item/passive/sub_witch_sylvanaia
