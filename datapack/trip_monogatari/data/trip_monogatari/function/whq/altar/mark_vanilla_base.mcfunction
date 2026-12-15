# Tag dropped item as tm.whq_plain ONLY if it has NO custom_data and NO custom item_model (blocks Stellarity & cross-branch!)
execute unless data entity @s Item.components."minecraft:custom_data" unless data entity @s Item.components."minecraft:item_model" run tag @s add tm.whq_plain
