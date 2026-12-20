# Spawn 100% Datapack Multi-Part Heroic Rig: ◈ Gale Sentinel — Hộ Vệ Đỉnh Gió (10 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.gale_sentinel","tm.se_role_sentinel","tm.se_elem_air","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.gale_sentinel","smithed.entity","tm.sentinel_npc","tm.sentinel_npc.gale_sentinel","tm.sentinel_npc.air"],width:2.2f,height:4.6f,response:true}
summon minecraft:text_display ~ ~5.2 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.gale_sentinel","smithed.entity"],billboard:"center",background:1073741824,text:{text:"◈ Gale Sentinel — Hộ Vệ Đỉnh Gió",color:"#A5F3FC",bold:true}}
function trip_monogatari:spirit_realm/entities/gale_sentinel/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
