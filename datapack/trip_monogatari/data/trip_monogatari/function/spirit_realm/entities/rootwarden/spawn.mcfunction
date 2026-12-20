# Spawn 100% Datapack Multi-Part Heroic Rig: ◈ Rootwarden — Hộ Vệ Cổ Căn (7 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.rootwarden","tm.se_role_sentinel","tm.se_elem_earth","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.rootwarden","smithed.entity","tm.sentinel_npc","tm.sentinel_npc.rootwarden","tm.sentinel_npc.earth"],width:2.6f,height:5.0f,response:true}
summon minecraft:text_display ~ ~5.6 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.rootwarden","smithed.entity"],billboard:"center",background:1073741824,text:{text:"◈ Rootwarden — Hộ Vệ Cổ Căn",color:"#A3E635",bold:true}}
function trip_monogatari:spirit_realm/entities/rootwarden/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
