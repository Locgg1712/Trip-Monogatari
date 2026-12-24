advancement revoke @s only trip_monogatari:event/vanilla_ender_eye_portal
execute unless score #end_remastered tm.cfg matches 1 run return 0
# Do not interfere if Stellarity End Portal is already open or animating
execute if entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..10] run return 0
execute if entity @e[type=minecraft:marker,tag=stellarity.end_portal_animation,distance=..10] run return 0
execute if entity @e[type=minecraft:marker,tag=tm.portal_orbit_hub,distance=..10] run return 0
execute if entity @e[type=minecraft:marker,tag=tm.portal_cinematic,distance=..10] run return 0
# Strip any eye=true frame inserted by vanilla ender_eye and clear accidental vanilla portal
fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=north] replace minecraft:end_portal_frame[eye=true,facing=north]
fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=south] replace minecraft:end_portal_frame[eye=true,facing=south]
fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=east] replace minecraft:end_portal_frame[eye=true,facing=east]
fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=west] replace minecraft:end_portal_frame[eye=true,facing=west]
fill ~-5 ~-2 ~-5 ~5 ~2 ~5 minecraft:air replace minecraft:end_portal
# Refund consumed vanilla eye, warn player, and attach 3D interaction slots immediately
give @s minecraft:ender_eye 1
playsound minecraft:block.note_block.bass master @s ~ ~ ~ 0.9 0.7
tellraw @s [{"text":"[Cổng The End] ","color":"red","bold":true},{"text":"Mắt Ender thường đã bị khóa! Hãy sưu tầm & lắp đủ 12/16 Mắt Ender 3D — gõ ","color":"yellow"},{"text":"/trigger tm_dialog","color":"gold","underlined":true,"click_event":{"action":"run_command","command":"/trigger tm_dialog set 30"}},{"text":" để xem hướng dẫn.","color":"yellow"}]
function trip_monogatari:end_remastered/portal/scan_nearby
