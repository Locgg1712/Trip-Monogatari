# Signature Skill Impact — The Blighted Marrow [Dungeon Boss]: Bão Ôn Dịch Blighted
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.52,0.80,0.09]",accent:"minecraft:spore_blossom_air"}
execute as @a[gamemode=survival,distance=4.5..12.0] run damage @s 15 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=4.5..12.0] minecraft:poison 5 1
execute as @a[gamemode=survival,distance=..12.0] run function trip_monogatari:boss_system/plague/apply_stack
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
