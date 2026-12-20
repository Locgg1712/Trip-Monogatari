# Spawn 100% Datapack Multi-Part Heroic Rig: ✦ Zephyra — Linh Thể Phong (11 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.zephyra","tm.se_role_spirit","tm.se_elem_air","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.zephyra","smithed.entity","tm.spirit_npc","tm.spirit_npc.zephyra","tm.spirit_npc.air"],width:2.2f,height:4.4f,response:true}
summon minecraft:text_display ~ ~5.0 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.zephyra","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Zephyra — Linh Thể Phong",color:"#C8FFF2",bold:true}}
function trip_monogatari:spirit_realm/entities/zephyra/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
