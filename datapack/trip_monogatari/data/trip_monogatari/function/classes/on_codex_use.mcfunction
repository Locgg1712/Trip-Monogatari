advancement revoke @s only trip_monogatari:event/class_codex_use
execute if score @s tm.cls_ui_cd matches 1.. run return 0
scoreboard players set @s tm.cls_ui_cd 1
scoreboard players enable @s tm_class
playsound minecraft:item.book.page_turn player @s ~ ~ ~ 0.9 1.1
execute if score @s tm.class_id matches 1.. run return run function trip_monogatari:classes/open_tree
dialog show @s trip_monogatari:class_hub
