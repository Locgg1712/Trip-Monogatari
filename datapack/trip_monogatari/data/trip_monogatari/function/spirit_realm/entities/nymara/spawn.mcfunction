# Spawn 100% Datapack Multi-Part Heroic Rig: ✦ Nymara — Linh Thể Thủy (9 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.nymara","tm.se_role_spirit","tm.se_elem_water","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.nymara","smithed.entity","tm.spirit_npc","tm.spirit_npc.nymara","tm.spirit_npc.water"],width:2.0f,height:4.5f,response:true}
summon minecraft:text_display ~ ~5.1 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.nymara","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Nymara — Linh Thể Thủy",color:"#6EE7F8",bold:true}}
function trip_monogatari:spirit_realm/entities/nymara/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
