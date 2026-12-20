# Spawn 100% Datapack Multi-Part Heroic Rig: ✦ Eternal Flame — Linh Thể Hỏa (9 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.eternal_flame","tm.se_role_spirit","tm.se_elem_fire","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.eternal_flame","smithed.entity","tm.spirit_npc","tm.spirit_npc.eternal_flame","tm.spirit_npc.fire","tm.spirit_npc.cinderheart"],width:2.0f,height:4.6f,response:true}
summon minecraft:text_display ~ ~5.2 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.eternal_flame","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Eternal Flame — Linh Thể Hỏa",color:"#FF9638",bold:true}}
function trip_monogatari:spirit_realm/entities/eternal_flame/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
