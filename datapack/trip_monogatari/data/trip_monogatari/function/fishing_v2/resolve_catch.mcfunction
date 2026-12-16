# Roll base rarity (1..100) + Rod & Luck bonuses
execute store result score #f_roll tm.misc run random value 1..100
execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"iron_fishing_rod"}] run scoreboard players add #f_roll tm.misc 4
execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"diamond_fishing_rod"}] run scoreboard players add #f_roll tm.misc 9
execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"neptunium_fishing_rod"}] run scoreboard players add #f_roll tm.misc 16
execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"lava_fishing_rod"}] run scoreboard players add #f_roll tm.misc 9
execute store result score #f_luck tm.misc run attribute @s minecraft:luck get 2
execute if score #f_luck tm.misc matches 11.. run scoreboard players set #f_luck tm.misc 10
execute if score #f_luck tm.misc matches 1.. run scoreboard players operation #f_roll tm.misc += #f_luck tm.misc
# Map roll -> 4 Rarity Tiers (Thường 60% / Hiếm 26% / Sử Thi 11% / Huyền Thoại 3%)
scoreboard players set @s tm.fish_rarity 1
execute if score #f_roll tm.misc matches 61..86 run scoreboard players set @s tm.fish_rarity 2
execute if score #f_roll tm.misc matches 87..97 run scoreboard players set @s tm.fish_rarity 3
execute if score #f_roll tm.misc matches 98.. run scoreboard players set @s tm.fish_rarity 4
# Apply Minigame Sweet Spot boost (+1 Rarity Tier, capped at 4!)
scoreboard players set #f_was_sweet tm.misc 0
execute if score @s tm.fish_sweet matches 1 run scoreboard players set #f_was_sweet tm.misc 1
execute if score #f_was_sweet tm.misc matches 1 if score @s tm.fish_rarity matches ..3 run scoreboard players add @s tm.fish_rarity 1
scoreboard players set @s tm.fish_sweet 0
scoreboard players set @s tm.fish_grace 0
# Roll Dynamic Length (18..240 cm) scaled by rarity
execute if score @s tm.fish_rarity matches 1 store result score @s tm.fish_cm run random value 18..62
execute if score @s tm.fish_rarity matches 2 store result score @s tm.fish_cm run random value 58..115
execute if score @s tm.fish_rarity matches 3 store result score @s tm.fish_cm run random value 110..175
execute if score @s tm.fish_rarity matches 4 store result score @s tm.fish_cm run random value 170..240
# Sweet Spot +25% size bonus (clamped to 240 cm)
scoreboard players set #c125 tm.misc 125
scoreboard players set #c100 tm.misc 100
execute if score #f_was_sweet tm.misc matches 1 run scoreboard players operation @s tm.fish_cm *= #c125 tm.misc
execute if score #f_was_sweet tm.misc matches 1 run scoreboard players operation @s tm.fish_cm /= #c100 tm.misc
execute if score @s tm.fish_cm matches 241.. run scoreboard players set @s tm.fish_cm 240
# Spawn temporary invulnerable item entity & fill from selected pool
summon minecraft:item ~ ~0.25 ~ {Tags:["tm.fish_fresh"],PickupDelay:40s,Invulnerable:1b,Item:{id:"minecraft:cooked_salmon",count:1}}
execute if score #f_pool tm.misc matches 1 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/surface_freshwater
execute if score #f_pool tm.misc matches 2 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/surface_ocean
execute if score #f_pool tm.misc matches 3 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/surface_jungle
execute if score #f_pool tm.misc matches 4 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/surface_frozen
execute if score #f_pool tm.misc matches 5 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/cave_underground
execute if score #f_pool tm.misc matches 6 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/night_rare
execute if score #f_pool tm.misc matches 7 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/storm_thunder
execute if score #f_pool tm.misc matches 8 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot trip_monogatari:fishing_v2/nether_lava
# Prepare macro payload in storage trip_monogatari:fish_tmp
data modify storage trip_monogatari:fish_tmp payload set value {name:"Cá Đặc Sản",cm:50,rarity_id:1,rarity_vi:"Thường",rarity_color:"#E5E7EB",rarity_icon:"◆",env_vi:"Nước Ngọt"}
data modify storage trip_monogatari:fish_tmp payload.name set from entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] Item.components."minecraft:item_name".text
execute store result storage trip_monogatari:fish_tmp payload.cm int 1 run scoreboard players get @s tm.fish_cm
execute store result storage trip_monogatari:fish_tmp payload.rarity_id int 1 run scoreboard players get @s tm.fish_rarity
execute if score @s tm.fish_rarity matches 1 run data modify storage trip_monogatari:fish_tmp payload merge value {rarity_vi:"Thường",rarity_color:"#E5E7EB",rarity_icon:"◆"}
execute if score @s tm.fish_rarity matches 2 run data modify storage trip_monogatari:fish_tmp payload merge value {rarity_vi:"Hiếm",rarity_color:"#38BDF8",rarity_icon:"✦"}
execute if score @s tm.fish_rarity matches 3 run data modify storage trip_monogatari:fish_tmp payload merge value {rarity_vi:"Sử Thi",rarity_color:"#C084FC",rarity_icon:"★"}
execute if score @s tm.fish_rarity matches 4 run data modify storage trip_monogatari:fish_tmp payload merge value {rarity_vi:"Huyền Thoại",rarity_color:"#F59E0B",rarity_icon:"♛"}
execute if score #f_pool tm.misc matches 1 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Sông Suối / Nước Ngọt"
execute if score #f_pool tm.misc matches 2 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Đại Dương Sâu"
execute if score #f_pool tm.misc matches 3 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Rừng Rậm / Đầm Lầy"
execute if score #f_pool tm.misc matches 4 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Vùng Băng Giá"
execute if score #f_pool tm.misc matches 5 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Hang Ngầm (Y ≤ 48)"
execute if score #f_pool tm.misc matches 6 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Đêm Khuya Huyền Bí"
execute if score #f_pool tm.misc matches 7 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Bão Sấm Sét"
execute if score #f_pool tm.misc matches 8 run data modify storage trip_monogatari:fish_tmp payload.env_vi set value "Biển Dung Nham Nether"
# Apply dynamic custom_name & lore via MC 26.3 macro item_modifier
function trip_monogatari:fishing_v2/tag_fish_macro with storage trip_monogatari:fish_tmp payload
# Deliver immediately into angler's inventory
execute as @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] run data merge entity @s {PickupDelay:0s}
execute as @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] run tp @s ~ ~0.1 ~
tag @e[type=minecraft:item,tag=tm.fish_fresh,distance=..4] remove tm.fish_fresh
# Update totals, Epic/Legendary counter & Personal Best record (init unset scores to 0 first!)
scoreboard players add @s tm.fish_best_cm 0
scoreboard players add @s tm.fish_epic 0
scoreboard players add @s tm.fish_crates 0
scoreboard players add @s tm.fish_total 1
execute if score @s tm.fish_rarity matches 3.. run scoreboard players add @s tm.fish_epic 1
scoreboard players set #f_new_pb tm.misc 0
execute if score @s tm.fish_cm > @s tm.fish_best_cm run scoreboard players set #f_new_pb tm.misc 1
execute if score #f_new_pb tm.misc matches 1 run scoreboard players operation @s tm.fish_best_cm = @s tm.fish_cm
execute if score #f_new_pb tm.misc matches 1 run function trip_monogatari:fishing_v2/celebrate_pb with storage trip_monogatari:fish_tmp payload
execute if score #f_new_pb tm.misc matches 0 run function trip_monogatari:fishing_v2/announce_catch with storage trip_monogatari:fish_tmp payload
# Roll bonus Fishing Treasure Crate (boosted by Sweet Spot!)
function trip_monogatari:fishing_v2/roll_crate
