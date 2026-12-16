# Open the player's current class skill tree dialog (or hub if unassigned)
scoreboard players enable @s tm_class
execute unless score @s tm.class_id matches 1.. run return run dialog show @s trip_monogatari:class_hub
execute if score @s tm.class_id matches 1 run dialog show @s trip_monogatari:class_warrior
execute if score @s tm.class_id matches 2 run dialog show @s trip_monogatari:class_mage
execute if score @s tm.class_id matches 3 run dialog show @s trip_monogatari:class_ranger
execute if score @s tm.class_id matches 4 run dialog show @s trip_monogatari:class_paladin
execute if score @s tm.class_id matches 5 run dialog show @s trip_monogatari:class_assassin
