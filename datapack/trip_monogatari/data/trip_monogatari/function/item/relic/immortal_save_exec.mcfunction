execute store result score @s tm.soul_cd run time query gametime
effect give @s minecraft:absorption 6 1 true
effect give @s minecraft:resistance 3 1 true
particle minecraft:totem_of_undying ~ ~1 ~ 0.5 0.6 0.5 0.12 28 force
playsound minecraft:item.totem.use player @a[distance=..20] ~ ~ ~ 0.75 1.2
tellraw @s [{"text":"✦ [LÕI BẤT TỬ] ","color":"green","bold":true},{"text":"Kích hoạt Khiên Hộ Mệnh! (Hồi chiêu: 45s)","color":"gray"}]
