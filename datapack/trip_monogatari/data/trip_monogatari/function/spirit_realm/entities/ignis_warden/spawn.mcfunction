# Spawn 100% Datapack Multi-Part Heroic Rig: ◈ Ignis Warden — Hộ Vệ Lò Rèn (7 articulated parts)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.ignis_warden","tm.se_role_sentinel","tm.se_elem_fire","smithed.entity"]}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.se_new","tm.spirit_interact","tm.se_interact.ignis_warden","smithed.entity","tm.sentinel_npc","tm.sentinel_npc.ignis_warden","tm.sentinel_npc.fire"],width:2.2f,height:4.8f,response:true}
summon minecraft:text_display ~ ~5.4 ~ {Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.ignis_warden","smithed.entity"],billboard:"center",background:1073741824,text:{text:"◈ Ignis Warden — Hộ Vệ Lò Rèn",color:"#FF6428",bold:true}}
function trip_monogatari:spirit_realm/entities/ignis_warden/parts
execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function trip_monogatari:spirit_realm/entities/bind
