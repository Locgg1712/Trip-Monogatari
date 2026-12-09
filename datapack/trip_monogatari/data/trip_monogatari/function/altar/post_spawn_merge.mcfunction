# Merge saved enchantments from consumed base weapon WITHOUT overwriting _technical skill enchantment!
execute if score #has_ench tm.misc matches 1 unless data entity @s Item.components."minecraft:enchantments" run data modify entity @s Item.components."minecraft:enchantments" set value {}
execute if score #has_ench tm.misc matches 1 run data modify entity @s Item.components."minecraft:enchantments" merge from storage trip_monogatari:altar saved_enchants
data merge entity @s {Motion:[0.0,0.32,0.0],Invulnerable:1b,Glowing:1b,PickupDelay:15s}
