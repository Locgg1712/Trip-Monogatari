advancement revoke @s only trip_monogatari:event/spirit_fragment_discover
execute if score @s tm.sr_frags matches 3.. run return 0
execute if score @s tm.sr_frags matches 2 run function trip_monogatari:spirit_realm/gate/grant_f3
execute if score @s tm.sr_frags matches 1 run function trip_monogatari:spirit_realm/gate/grant_f2
execute unless score @s tm.sr_frags matches 1.. run function trip_monogatari:spirit_realm/gate/grant_f1
