# Safe stage-local reset for The Trial of Resolve (Thử Thách Ý Chí) (NEVER wipes saved checkpoint!)
function trip_monogatari:spirit_realm/trials/cleanup_player
tellraw @s [{"text":"[Ignis Warden] ","color":"#FF9638","bold":true},{"text":"Đã đặt lại giai đoạn hiện tại một cách an toàn — tiến độ Checkpoint vẫn được giữ nguyên!","color":"yellow"}]
function trip_monogatari:spirit_realm/fire/ignis_warden/trial_start
