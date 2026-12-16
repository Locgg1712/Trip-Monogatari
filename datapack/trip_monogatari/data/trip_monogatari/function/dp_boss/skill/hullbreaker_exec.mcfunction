# Signature Skill Impact — Hullbreaker — Thủy Quái Vực Sâu [World Boss]: Xoáy Nước & Áp Suất Vực Thẳm
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.02,0.71,0.83]",accent:"minecraft:bubble_pop"}
execute as @a[gamemode=survival,distance=5.5..14.0] run damage @s 20 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=5.5..14.0] minecraft:slowness 4 2
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
