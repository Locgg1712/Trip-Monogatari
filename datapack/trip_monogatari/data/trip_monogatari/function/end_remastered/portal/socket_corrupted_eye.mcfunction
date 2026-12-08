# Reject duplicate Eye type in this portal (all 12 frames require 12 DIFFERENT Eyes!)
execute if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,tag=tm.eye_corrupted_eye,distance=..9] run playsound minecraft:block.note_block.bass master @p[tag=tm.acting_player] ~ ~ ~ 0.9 0.6
execute if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,tag=tm.eye_corrupted_eye,distance=..9] run tellraw @p[tag=tm.acting_player] [{"text":"[Cổng The End] ","color":"red","bold":true},{"text":"Mắt Tha Hóa đã được lắp vào khung khác rồi! Hãy dùng 1 Mắt khác trong 16 Mắt Ender.","color":"gray"}]
execute if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,tag=tm.eye_corrupted_eye,distance=..9] run return 0

# Consume 1 Eye from acting player
clear @p[tag=tm.acting_player] minecraft:echo_shard[minecraft:custom_data~{"trip_monogatari:item":"corrupted_eye"}] 1

# Summon glowing 3D Eye Block flush in end_portal_frame socket
summon minecraft:item_display ~ ~0.5 ~ {item:{id:"minecraft:echo_shard",count:1,components:{"minecraft:item_model":"trip_monogatari:eye_block/corrupted_eye"}},item_display:"none",brightness:{block:15,sky:15},Tags:["tm.socketed_eye","tm.eye_corrupted_eye","smithed.entity","smithed.strict"]}

# Feedback VFX & Sound
playsound minecraft:block.end_portal_frame.fill block @a[distance=..24] ~ ~ ~ 1.0 1.05
particle minecraft:end_rod ~ ~0.95 ~ 0.15 0.15 0.15 0.03 18 force
particle minecraft:enchant ~ ~1.05 ~ 0.2 0.2 0.2 0.3 15 force

# Count total unique socketed eyes around this portal (1..12) and record exact chosen Eye Orb for slot k!
execute store result score #portal_eyes tm.misc if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..9]
data modify storage trip_monogatari:portal cur_model set value "trip_monogatari:eye_orb/corrupted_eye"
function trip_monogatari:end_remastered/portal/record_orb_slot

tellraw @a[distance=..24] [{"text":"✦ ","color":"#B33BFF","bold":true},{"text":"Đã lắp ","color":"gray"},{"text":"Mắt Tha Hóa","color":"#B33BFF","bold":true},{"text":" vào khung Cổng End! (","color":"gray"},{"score":{"name":"#portal_eyes","objective":"tm.misc"},"color":"gold","bold":true},{"text":"/12 Mắt)","color":"gold"}]

# On the 12th unique Eye -> trigger Stellarity 6.0.1 Cinematic Opening!
execute if score #portal_eyes tm.misc matches 12.. run function trip_monogatari:end_remastered/portal/ignite_portal

kill @s
