scoreboard players set #req_el tm.b_ok 4
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0
execute unless predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"🪨 Hãy giữ Sneak trên mặt đất để dậm Seismic Stomp!","color":"#C9A45B"}
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.hud_alert_cd 2
execute unless predicate trip_monogatari:ability/is_sneaking run return 0

scoreboard players set @s tm.cd_b2 320
scoreboard players set #ttl tm.misc 40
tag @s add tm.caster_tmp
playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.7 0.75
execute rotated ~ 0 positioned ^ ^0 ^2.0 run function trip_monogatari:ability/earth/stomp_pillar
execute rotated ~ 0 positioned ^ ^0 ^4.0 run function trip_monogatari:ability/earth/stomp_pillar
execute rotated ~ 0 positioned ^ ^0 ^6.0 run function trip_monogatari:ability/earth/stomp_pillar
execute rotated ~ 0 positioned ^ ^0 ^8.0 run function trip_monogatari:ability/earth/stomp_pillar
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..12] remove tm.hit_tmp
tag @s remove tm.caster_tmp
