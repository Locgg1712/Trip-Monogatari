# Spawn 100% Datapack Multi-Part Heroic Rig: ◈ Tideborn Warden — Hộ Vệ Hợp Lưu (10 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.tideborn_warden","tm.se_role_sentinel","tm.se_elem_water","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.tideborn_warden","smithed.entity","tm.sentinel_npc","tm.sentinel_npc.tideborn_warden","tm.sentinel_npc.water"],width:2.2f,height:4.6f,response:true}
summon minecraft:text_display ~ ~5.2 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.tideborn_warden","smithed.entity"],billboard:"center",background:1073741824,text:{text:"◈ Tideborn Warden — Hộ Vệ Hợp Lưu",color:"#38BDF8",bold:true}}
function trip_monogatari:spirit_realm/entities/tideborn_warden/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
