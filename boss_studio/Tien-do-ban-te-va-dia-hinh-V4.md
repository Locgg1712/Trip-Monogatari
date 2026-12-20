# Tiến độ bàn tế và địa hình Boss V4

Nhánh `codex/boss-remaster-v4` · Trạng thái chung `IMPLEMENTING`

Đọc cùng [tiến độ 55 chiêu](Tien-do-55-chieu-boss-V4.md). Tích từng việc khi có bằng chứng. Khi kết thúc lượt có thay đổi, cập nhật nhật ký, commit và đẩy lên nhánh V4. Không gộp vào main. Các mục chơi thử chỉ tích sau khi xác nhận trên Paper 26.3 và Vanilla Client 26.3.

## 1. Vị trí và an toàn

- [ ] Bỏ cách đặt bệ theo hướng nhìn và ngăn tạo marker khi đặt thất bại.
- [ ] Phân biệt nền khô, khoảng nước, mép vực và trần thấp.
- [ ] Kiểm tra trước khi nhận lễ vật, ngăn triệu hồi trùng và kiểm tra lại lúc kết thúc nghi thức.
- [ ] Bỏ điểm xuất hiện ngay trên người chơi khi 14 thủ hộ thiếu chỗ.
- [ ] Giữ đường khám phá ở thế giới cũ và cập nhật chỉ dẫn.

## 2. Công trình và môi trường

- [ ] Tam Tỷ Phù Thủy · vòng nghi lễ đầm lầy.
- [ ] Warped Mosco · tổ ký sinh ở rừng Warped.
- [ ] Hullbreaker · đền ngập nước.
- [ ] Tremorzilla · mở rộng lòng đấu trường và giữ hai cánh kiến trúc cũ.
- [ ] Void Worm · đảo phong ấn có khoảng đệm trước vực.
- [ ] Luxtructosaurus · lòng chảo núi lửa Nether.
- [ ] Sáu mô hình bàn tế 3D và hiệu ứng nghi thức riêng.
- [ ] 14 sân thủ hộ theo từng công trình, có lối vào và vùng chuyển tiếp.

## 3. Kiểm tra

- [ ] Kiểm tra tự động vị trí, marker, vật phẩm và đường gọi boss.
- [ ] Chạy validator, lint 26.3 và kiểm tra bản dựng V4.
- [ ] Kiểm tra nhiều seed, chunk cũ/mới, các gói địa hình ngoài và tải lại thế giới.
- [ ] Chơi thử đủ 20 trận, đối chiếu 55 chiêu, đo TPS khi solo và tổ đội.

## Nhật ký

- Mốc ban đầu `fcc2b9b`. Sáu điểm đặt động phụ thuộc hướng nhìn. Chỉ đấu trường Tremorzilla có bệ cố định trong NBT. Tường trục ngắn cách tâm khoảng 12 block trong khi vòng Meltdown ngoài cùng có bán kính 14 block.
