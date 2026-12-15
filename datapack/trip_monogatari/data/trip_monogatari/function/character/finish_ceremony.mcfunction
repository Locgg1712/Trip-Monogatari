scoreboard players set @s tm.awaken_t 0
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.6 0.8 0.6 0.16 55 force
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1.0 1.1
loot give @s loot trip_monogatari:item/character/element_focus
function trip_monogatari:character/show_profile
