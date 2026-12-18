# Safe stage-local reset for The Trial of Freedom (Thử Thách Tự Do) (NEVER wipes saved checkpoint!)
function trip_monogatari:spirit_realm/trials/cleanup_player
tellraw @s [{"text":"[Gale Sentinel] ","color":"#C8FFF2","bold":true},{"text":"Đã đặt lại giai đoạn hiện tại một cách an toàn — tiến độ Checkpoint vẫn được giữ nguyên!","color":"yellow"}]
function trip_monogatari:spirit_realm/air/gale_sentinel/trial_start
