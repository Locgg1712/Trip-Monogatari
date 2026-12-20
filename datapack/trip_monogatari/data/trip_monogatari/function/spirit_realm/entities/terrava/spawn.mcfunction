# Spawn 100% Datapack Multi-Part Heroic Rig: ✦ Terrava — Linh Thể Thổ (9 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.terrava","tm.se_role_spirit","tm.se_elem_earth","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.terrava","smithed.entity","tm.spirit_npc","tm.spirit_npc.terrava","tm.spirit_npc.earth"],width:2.2f,height:4.7f,response:true}
summon minecraft:text_display ~ ~5.3 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.terrava","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Terrava — Linh Thể Thổ",color:"#86EFAC",bold:true}}
function trip_monogatari:spirit_realm/entities/terrava/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
