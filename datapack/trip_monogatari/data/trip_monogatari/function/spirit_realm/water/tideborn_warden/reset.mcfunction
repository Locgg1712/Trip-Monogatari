# Safe stage-local reset for The Trial of Adaptation (Thử Thách Thích Nghi) (NEVER wipes saved checkpoint!)
function trip_monogatari:spirit_realm/trials/cleanup_player
tellraw @s [{"text":"[Tideborn Warden] ","color":"#6EE7F8","bold":true},{"text":"Đã đặt lại giai đoạn hiện tại một cách an toàn — tiến độ Checkpoint vẫn được giữ nguyên!","color":"yellow"}]
function trip_monogatari:spirit_realm/water/tideborn_warden/trial_start
