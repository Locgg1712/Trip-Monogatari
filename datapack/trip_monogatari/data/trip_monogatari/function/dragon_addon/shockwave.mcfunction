# Move 3: End Shockwave (expanding ring r=8..14, 15s CD)
scoreboard players set #drg_cd tm.drg_cd 15
title @a[distance=..96] actionbar {"text":"✦ Sóng Xung Kích Hư Không sắp nổ! Lùi ra ngoài 14 ô!","color":"#A855F7","bold":true}
playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..96] ~ ~ ~ 2.5 0.6
kill @e[type=minecraft:marker,tag=tm.drg_shock,distance=..160]
summon minecraft:marker ~ ~ ~ {Tags:["tm.drg_anchor","tm.drg_shock"]}
schedule function trip_monogatari:dragon_addon/shockwave_r8 14t replace
schedule function trip_monogatari:dragon_addon/shockwave_hit 28t replace
