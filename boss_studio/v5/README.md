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
- [ ] Dev dựng một trận Lux thử với lệnh ép chiêu riêng và nút chuyển sang AI tự chọn.
- [ ] Ghép thân boss, hiệu ứng, va chạm và âm thanh. Kiểm tra một người, tổ đội, trần thấp, hủy lượt và dỡ chunk.
- [ ] Chốt thời gian né, sát thương sau giáp và lượng thực thể trước khi nhân rộng sang 19 trận còn lại.
