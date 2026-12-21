execute unless data entity @s interaction run return 0
scoreboard players set @s tm.misc 0
execute store success score @s tm.misc on target if entity @s[tag=tm.tr_clicker]
execute unless score @s tm.misc matches 1 run return 0
data remove entity @s interaction
scoreboard players operation #nid tm.sr_node_id = @s tm.sr_node_id
execute if entity @s[tag=tm.earth_plinth] if score @a[tag=tm.tr_clicker,limit=1] tm.trial_carry matches 1 run kill @s
execute if entity @s[tag=tm.fire_real] run kill @s
execute if entity @s[tag=tm.fire_decoy] run kill @s
execute if entity @s[tag=tm.water_prism] run kill @s
