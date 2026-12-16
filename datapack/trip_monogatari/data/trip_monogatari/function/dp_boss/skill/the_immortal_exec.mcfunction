# Signature Skill Impact — The Immortal [Dungeon Boss]: Sóng Bất Tử Phylactery
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.29,0.87,0.50]",accent:"minecraft:soul_fire_flame"}
execute as @a[gamemode=survival,distance=4.5..11.5] run damage @s 15 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=4.5..11.5] minecraft:wither 4 1
execute if score @s tm.boss_pct matches ..35 run effect give @s minecraft:regeneration 3 1 true
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
