# Zero-Tick Signature Ability: Vạc Độc Tam Tỷ (Ngẫu Nhiên 3 Chị Em)
particle minecraft:witch ~ ~1 ~ 0.5 0.5 0.5 0.08 18 force
playsound minecraft:entity.witch.throw player @a[distance=..16] ~ ~ ~ 0.5 1.25
execute store result score #hex tm.misc run random value 1..3
execute if score #hex tm.misc matches 1 run function trip_monogatari:item/passive/sub_witch_kaidaia
execute if score #hex tm.misc matches 2 run function trip_monogatari:item/passive/sub_witch_malificaia
execute if score #hex tm.misc matches 3 run function trip_monogatari:item/passive/sub_witch_sylvanaia
