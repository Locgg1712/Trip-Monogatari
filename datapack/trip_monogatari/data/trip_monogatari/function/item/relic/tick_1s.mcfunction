# 1. Hullbreaker Tide Core in offhand & underwater -> Dolphin's Grace
execute if entity @s[nbt={InWater:1b}] if items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_hullbreaker_abyssal_blade"}] run effect give @s minecraft:dolphins_grace 3 0 true

# 2. Immortal Soul Core in offhand when HP <= 6 (3 hearts) -> strict 45s emergency save
execute store result score #php tm.misc run data get entity @s Health 1
execute if score #php tm.misc matches 1..6 if items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_immortal_lichblade"}] run function trip_monogatari:item/relic/immortal_save

# 3. Farseer Oracle Eye in offhand (every 8s = #tick tm.clock 0 + 8s CD) -> mark enemies 14b
execute if score #tick tm.clock matches 0 if items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_farseer_watcher_claymore"}] run function trip_monogatari:item/relic/farseer_pulse

# 4. Fair Challenger Duellist Seal in offhand (solo, no other players within 16b) -> Resistance I
execute if items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_challenger_royal_greatsword"}] unless entity @a[distance=0.5..16] run function trip_monogatari:item/relic/duellist_buff
