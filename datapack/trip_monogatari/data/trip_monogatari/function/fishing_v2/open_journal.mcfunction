advancement revoke @s only trip_monogatari:event/fishing_journal_use
execute if score @s tm.fish_ui_cd matches 1.. run return 0
scoreboard players set @s tm.fish_ui_cd 1
scoreboard players enable @s tm_fish
playsound minecraft:item.book.page_turn player @s ~ ~ ~ 0.9 1.1
dialog show @s trip_monogatari:fishing_journal
