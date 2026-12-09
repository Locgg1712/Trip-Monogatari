# Transform tossed Book into Thần Binh Cổ Thư (Forge Codex) — Stellarity Endonomicon style!
scoreboard players set #can_codex tm.misc 0
execute if entity @s[tag=tm.altar_victory] run scoreboard players set #can_codex tm.misc 1
execute if entity @p[distance=..10,advancements={trip_monogatari:boss_hunter/root=true}] run scoreboard players set #can_codex tm.misc 1
execute if entity @n[type=item,distance=..1.6,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:item":"blank_codex_book"}}}}] run scoreboard players set #can_codex tm.misc 1
execute if score #can_codex tm.misc matches 1 run function trip_monogatari:altar/craft_codex
execute if score #can_codex tm.misc matches 0 unless entity @e[type=item,distance=..1.6,tag=tm.codex_warned] run function trip_monogatari:altar/codex_locked_notice
