scoreboard players operation #act tm.misc = @s tm_spirit
scoreboard players set @s tm_spirit 0
scoreboard players enable @s tm_spirit

# 1: Status readout (no exact coordinates spoiled)
execute if score #act tm.misc matches 1 run tellraw @s [{"text":"━━━ Tiến Độ Linh Giới ━━━
","color":"aqua","bold":true},{"text":"• Mảnh Linh Giới đã tìm: ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_frags"},"color":"gold","bold":true},{"text":"/3
• Hỏa (Cinderheart): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_cinder_done"},"color":"gold"},{"text":" | Thủy (Nymara): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_nymara_done"},"color":"aqua"},{"text":"
• Phong (Zephyra): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_zephyra_done"},"color":"white"},{"text":" | Thổ (Terrava): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_terrava_done"},"color":"green"}]

# 2: Safe Spirit Soul Recovery (only if trial done AND no element bound yet!)
execute if score #act tm.misc matches 2 if score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã liên kết Nguyên Tố rồi — không cần khôi phục Spirit Soul.","color":"yellow"}]
execute if score #act tm.misc matches 2 unless score @s tm.elem_id matches 1..4 run function trip_monogatari:spirit_realm/ritual/recover_soul

# 3: Recover 3 Hotbar Bending Skill Gems for current bound Element
execute if score #act tm.misc matches 3 run function trip_monogatari:spirit_realm/ritual/reissue_bending_gems

# 4: Anti-softlock Trial Reset or Safe Return to Overworld
execute if score #act tm.misc matches 4 if score @s tm.sr_trial_id matches 1..4 run return run function trip_monogatari:spirit_realm/trials/reset_current
execute if score #act tm.misc matches 4 run function trip_monogatari:spirit_realm/gate/return_overworld
