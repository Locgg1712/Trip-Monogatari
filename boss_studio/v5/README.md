# Boss V5 · 20 trận, 100 chiêu

**[Bản thử tích hợp 74 hiệu ứng đợt 3–4](CASTS.md)** · [Xem hình](casts.png) · Đã kiểm tra hàm trên Paper, còn chờ kiểm tra hình ảnh trong client.

**Bản thiết kế đề xuất.** V4 vẫn là bản chạy. Đừng chép các file này vào thư mục plugins hoặc datapacks.

| Nhóm | Số trận | Chiêu mỗi trận | Tổng |
|---|---:|---:|---:|
| Mimic và Royal Guard | 2 | 3 | 6 |
| Tam Tỷ tới Magnetron | 4 | 4 | 16 |
| Mega Knight tới Blazing Devil | 8 | 5 | 40 |
| The Forsaken tới Void Worm | 5 | 6 | 30 |
| Luxtructosaurus | 1 | 8 | 8 |

## Phần 1 · Dev chiến đấu

Đọc [DEV.md](DEV.md) để dựng thử ba đòn Lux. [CHIEU.md](CHIEU.md) là kịch bản đủ 20 trận theo thứ tự tra cứu. [skills.json](skills.json) giữ 55 ID V4 và thêm 45 ID, dùng cho dev chuyển sang bộ sinh hàm. Các trường mô tả hành vi viết bằng tiếng Việt, không phải biểu thức thực thi. Đánh dấu `new` cho biết ID mới. Tên và thông số thử của ID cũ có thể thay đổi.

## Phần 2 · Model và hiệu ứng

Đọc [MODEL.md](MODEL.md) để căn tick của bảy mẫu Blockbench trong [thư mục Lux](../../models/vfx/lux). [DAO_CU.md](DAO_CU.md) ghép từng chiêu với chuyển động, đạo cụ và thời gian chạm. Đạo cụ chỉ biểu diễn trạng thái do dev cung cấp. Bản xem trước minh họa đạo cụ độc lập, không chứa hoạt ảnh thân boss hoặc cơ chế chiến đấu hoàn chỉnh.

[Kết quả kiểm tra và cách chạy lại](QA.md)

## Bàn giao thử

- [x] Kiểm tra tên, cổng mở, số lượng theo boss và đối chiếu danh sách V4.
- [x] Dựng mẫu đá rơi, vòng cảnh báo, miệng phun, đá nguội, mặt trời vỡ và sóng nâng.
- [x] **IMPLEMENTED (ngoại tuyến):** Dựng trận Lux V5 tách biệt (`tools/build_boss_v5_lux.py --local` → `out/boss_v5_lux/`) gồm AI trọng số thích ứng (`tools/v5_ai.py`), 8 chiêu + `LuxMeteorStompDual`, lệnh ép từng chiêu, nút chuyển Auto/Manual/Debug/Abort qua `dialog/v5_lux_control.json`.
- [x] **IMPLEMENTED (ngoại tuyến):** Biên dịch 7 đạo cụ Zero-Shader (`tools/v5_props.py`, atlas `64×64` RGBA `v5_lux_atlas.png`) + 8 clip thân Lux tiếp đất (`tools/v5_lux_clips.py`, `18` bộ phận, `718` hàm `dp_boss/v5/lux/*`).
- [x] **IMPLEMENTED (ngoại tuyến):** **Đợt 2 — World Boss Titans** (`tools/build_boss_v5_world.py --local` → `out/boss_v5_world/`): **4/20 boss · 26/100 chiêu** (`Lux` 8 + `Void Worm` 6 + `Tremorzilla` 6 + `Hullbreaker` 6), **`16` đạo cụ Zero-Shader** (`7` Lux + `9` placeholder chờ bên dựng trong `models/vfx/{void_worm,tremorzilla,hullbreaker}/`), `18` clip thân V5 (`tools/v5_world_boss_clips.py`), **`1961` hàm** `dp_boss/v5/*`, 4 dialog điều khiển (`dialog/v5_{lux,void_worm,tremorzilla,hullbreaker}_control.json`) và bộ kiểm định `tests/check_boss_v5_world.py`.
- [x] **IMPLEMENTED (ngoại tuyến, chỉ Phần 1 Dev):** **Đợt 3 — Apex 6-chiêu còn lại & 5-chiêu Dungeon Lords** (`tools/build_boss_v5_dev.py --local` → `out/boss_v5_dev/`): **14/20 boss · 78/100 chiêu** (thêm `The Forsaken`, `Warped Mosco`, `Mega Knight`, `Redstone Golem`, `Shogun / master_samurai`, `The Immortal`, `Grimgar`, `Morbex`, `Blighted Marrow`, `Blazing Devil` · **52 chiêu mới**). Không dựng thêm `.bbmodel` hay RP; tái dùng pose V4 qua cầu nối `v4.time` và mở `156` hook chờ bên model gắn VFX/clip.
- [x] **IMPLEMENTED (ngoại tuyến, chỉ Phần 1 Dev — Hoàn tất):** **Đợt 4 — 6 boss cuối (`22` chiêu)** (`Mimic`, `Royal Guard`, `Witch Kaidaia / Tam Tỷ Phù Thủy`, `Fair Challenger`, `Farseer`, `Magnetron`) → đạt **`20/20` boss · `100/100` chiêu** (`3159` hàm `dp_boss/v5/*`, `20` dialog điều khiển, **`222` hook Phần 2** `dp_boss/v5/<boss_id>/hook/<move_key>/{begin,tick,clear}`). Sửa thêm `unlock="0"` mở màn 1 lần cho `WitchSummonSisters` (không gọi đúp từ `spawn/witch_kaidaia.mcfunction`) và bỏ `v5.cd3 200` trên các boss không có Ultimate.
- [x] **Sửa lỗi kiểm toán chung V5:** bọc từng dòng lệnh đa dòng trong `_at()` (ngăn `hit_apply` chạy từ `t=0` ở cả Lux lẫn 3 World Boss), giữ đúng thời gian hồi qua `v5.rec_t` thay vì bị trừ hết `v5.wait` trong lúc tung chiêu, sửa hướng dịch chuyển cầu `TremorReactor` theo tia nhìn boss, đo trần `HullbreakerBreach` ngay `at @s`, và tách thẻ khe an toàn `tm.v5.in_gap.{boss_id}` theo từng boss.
- [ ] **Chờ Paper 26.3 + Vanilla Client (`IMPLEMENTED` ≠ `TESTED`):** Toàn bộ **20/20 trận** đã xong Phần 1 Dev ngoại tuyến; còn chờ kiểm tra trực tiếp trên Paper 26.3 + Vanilla Client 26.3 (1 người, tổ đội, trần thấp, hủy lượt, dỡ chunk, sát thương sau giáp, MSPT/`spark`) và ghép model/VFX từ bên dựng vào **`222` hook Phần 2**.
