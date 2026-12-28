# Kế hoạch cập nhật wiki cho người chơi

Bản dùng để đối chiếu là [đợt thử Paper 26.3](../../tests/TONG_KET_PAPER.md) ở nhánh `codex/live-qa-26-3`. Phím điều khiển mới cần phát hành cùng phiên bản máy chủ tương ứng. GitHub Pages tự dựng lại khi thay đổi trong `wiki/` được nhập vào `main`.

## Đã làm trên nhánh

- [x] Đặt các lối vào tìm kiếm, năm phút đầu, kỹ năng và boss ngay trên trang chủ.
- [x] Hướng dẫn chọn tộc, chọn nghề, mở sổ tay và trang bị đầu tiên.
- [x] Giải thích mỗi hệ có 3 ô, cách dùng Shift + cuộn, Shift + F và xử lý khi không ra chiêu.
- [x] Kiểm tra liên kết trong HTML đã dựng cho đường dẫn con của GitHub Pages.
- [x] Giữ bài biên tập khi chạy đồng bộ. Xem [quy trình duyệt](CONTRIBUTING.md).

## Trước khi phát hành

- [ ] Dùng đúng bộ plugin và loot của máy chủ đích. Thử chết, nhặt mộ, đăng nhập lại với ba lô và phụ kiện. Đối chiếu GravesX và các bảng loot ngoài.
- [ ] Thử lại trên cùng bản phát hành với người đánh, người hỗ trợ và người chỉ đứng gần Mimic. Thống nhất điều kiện nhận thưởng trước khi viết hướng dẫn tổ đội.
- [ ] Dùng Minecraft đồ họa kiểm tra hiển thị, sát thương và chuyển pha. Ghi riêng ca dùng lệnh và ca chơi tay.
- [ ] Duyệt trang chủ, tìm kiếm và bảng kỹ năng ở chiều rộng 360, 768 và 1440 px. Thử bàn phím và màn hình cảm ứng. Kiểm tra lại đường dẫn công khai khi Pages triển khai xong.

## Ưu tiên biên tập tiếp

1. **Boss** — Mỗi bài mở đầu bằng vị trí, cách triệu hồi, điều kiện hồi sinh và phần thưởng. Dưới mỗi pha đặt ảnh báo chiêu cạnh hành động né. Phân biệt 20 trận với 22 mô hình.
2. **Tộc và nghề** — So sánh 8 tộc riêng với 5 nghề. Vẽ cây phụ thuộc của 60 nút, kèm chi phí và điều kiện mở từng nút. Giữ phiên bản danh sách cho điện thoại.
3. **Trang bị** — Minh họa sáu ô phụ kiện, cách tháo lắp và nâng ba lô. Dẫn từ từng vật phẩm đến nguồn rơi và công thức tương ứng.
4. **Tìm kiếm** — Thử các từ khóa “phong”, “gio”, “tui phu kien”, “khong ra chieu”. Đưa bài giải quyết đúng vấn đề vào ba kết quả đầu trước khi mở rộng bộ từ khóa.
5. **Hiệu năng** — Đo thời gian tải trang, kích thước ảnh và phản hồi tìm kiếm trên điện thoại. Với Paper, đo thời gian xử lý mỗi tick khi tải đấu trường và khi nhiều boss hoạt động. Lưu số liệu trước và sau trên cùng bản đồ và cùng số người.
