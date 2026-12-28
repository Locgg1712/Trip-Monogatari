# Boss V5 · 20 trận, 100 chiêu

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
- [ ] **Chờ Paper 26.3 + Vanilla Client:** Kiểm tra trực tiếp 1 người, tổ đội, trần thấp, hủy lượt, dỡ chunk, sát thương sau giáp, thời gian né và lượng thực thể trước khi nhân rộng sang 19 trận còn lại.
