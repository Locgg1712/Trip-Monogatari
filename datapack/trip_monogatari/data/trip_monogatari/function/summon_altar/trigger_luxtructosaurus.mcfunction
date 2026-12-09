scoreboard players set #sa_used tm.misc 1
scoreboard players set @s tm.sa_cd 300
execute as @n[type=item,distance=..1.8,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:summon_boss":"TRIP_BOSS_LUXTRUCTOSAURUS"}}}}] run function trip_monogatari:altar/consume_one
summon minecraft:marker ~ ~0.5 ~ {Tags:["tm.marker","tm.summon_ritual","tm.summon_luxtructosaurus","smithed.entity"]}
summon minecraft:lightning_bolt ~ ~0.5 ~
particle minecraft:flame ~ ~1.0 ~ 1.4 1.2 1.4 0.18 65 force
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 1.2 0.85
tellraw @a[distance=..64] [{"text":"⚠ [NGHI THỨC TRIỆU HỒI] ","color":"red","bold":true},{"text":"Bàn Tế đang thức tỉnh ","color":"gray"},{"text":"Luxtructosaurus — Khủng Long Nhật Thực (Tier 5)","color":"#F97316","bold":true},{"text":" trong 3 giây! Hãy lùi ra đấu trường!","color":"yellow"}]
