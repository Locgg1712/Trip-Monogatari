particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 1 1 force
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 1.5 0.85
summon minecraft:marker ~ ~ ~ {Tags:["tm.spawn_boss","tm.spawn.TRIP_BOSS_LUXTRUCTOSAURUS"]}
kill @s
