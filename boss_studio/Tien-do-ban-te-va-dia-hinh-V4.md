# Tiến độ bàn tế và địa hình Boss V4

Nhánh `codex/boss-remaster-v4` · Trạng thái chung `IMPLEMENTING`

Đọc cùng [tiến độ 55 chiêu](Tien-do-55-chieu-boss-V4.md). Tích từng việc khi có bằng chứng. Khi kết thúc lượt có thay đổi, cập nhật nhật ký, commit và đẩy lên nhánh V4. Không gộp vào main. Các mục chơi thử chỉ tích sau khi xác nhận trên Paper 26.3 và Vanilla Client 26.3.

[Xem mặt bằng 20 khu vực](mat-bang-V4.png) · [Hướng dẫn dựng bản thử](BOSS_V4.md)

Các ô đã tích ghi nhận phần triển khai trong **gói V4** và kiểm tra ngoại tuyến. Chưa có xác nhận chơi thật. Chạy builder trên bản sao tạm, không ghi đè các tệp của bản phát hành cũ.

## 1. Vị trí và an toàn

- [x] Bỏ cách đặt bệ theo hướng nhìn và ngăn tạo marker khi đặt thất bại.
- [x] Phân biệt nền khô, khoảng nước, mép vực và trần thấp.
- [x] Kiểm tra trước khi nhận lễ vật, chặn nghi thức và boss đang hoạt động gần bệ và kiểm tra lại lúc kết thúc nghi thức.
- [x] Bỏ điểm xuất hiện ngay trên người chơi khi 14 thủ hộ thiếu chỗ.
- [x] Giữ đường khám phá ở thế giới cũ và cập nhật chỉ dẫn.

## 2. Công trình và môi trường

- [x] Tam Tỷ Phù Thủy · vòng nghi lễ đầm lầy.
- [x] Warped Mosco · tổ ký sinh ở rừng Warped.
- [x] Hullbreaker · đền ngập nước.
- [x] Tremorzilla · mở rộng lòng đấu trường và giữ hai cánh kiến trúc cũ.
- [x] Void Worm · đảo phong ấn có khoảng đệm trước vực.
- [x] Luxtructosaurus · lòng chảo núi lửa Nether.
- [x] Sáu mô hình bàn tế 3D và hiệu ứng nghi thức riêng.
- [x] 14 sân thủ hộ theo từng công trình, có lối vào và vùng chuyển tiếp.

## 3. Kiểm tra

- [x] Kiểm tra tự động vị trí, marker, vật phẩm và đường gọi boss.
- [x] Chạy validator, lint 26.3 và kiểm tra bản dựng V4.
- [ ] Kiểm tra nhiều seed, chunk cũ/mới, các gói địa hình ngoài và tải lại thế giới.
- [ ] Chơi thử đủ 20 trận, đối chiếu 55 chiêu, đo TPS khi solo và tổ đội.

- [ ] Dựng RP hợp nhất với hai pack ngoài, kiểm tra texture và soát lệnh với bộ đọc Vanilla 26.3.

## Cách hoạt động trong bản thử

**Công trình mới** có marker đặt trong NBT. Bản đồ đền mới trỏ đến nhóm `v4_sanctuary` riêng của từng boss. Tìm công trình trong chunk mới bằng `/locate structure trip_monogatari:sanctuary_hullbreaker`, `/locate structure trip_monogatari:tremorzilla_arena` hoặc `/locate structure trip_monogatari:court_master_samurai`. Thay phần sau tiền tố bằng ID tương ứng bên dưới. Các lệnh dành cho quản trị viên kiểm thử. Người chơi vẫn dùng lễ vật hoặc đi vào sân.

**Công trình cũ** giữ nhóm `boss_loc`. Khi người chơi Survival khám phá, hệ thống thử tám hướng cố định ở một số cao độ lân cận. Mỗi điểm phải nằm trong công trình phù hợp, có nền đỡ và đủ khoảng trống. Nếu không có điểm đạt thì bỏ qua lần thử đó. Không tự san đất, dời marker cũ hay đặt bệ thứ hai trong đền mới. Chưa tự sửa các bàn tế cũ bị kẹt. Công trình bên thứ ba quá hẹp có thể không còn chỗ triệu hồi.

**Khi ném lễ vật**, kiểm tra bệ, người chơi, thể tích 5×5×6 trên cạn hoặc 5×5×10 trong nước, boss đang hoạt động trong 64 block và nghi thức khác trong 48 block. Tam Tỷ kiểm tra thêm hai vị trí phụ. Giữ một thực thể vật phẩm trong 60 tick, yêu cầu người chơi lùi khỏi điểm sinh, kiểm tra lại rồi mới trừ một món sau khi phát hiện đúng thực thể boss. Khi hủy, vật phẩm vẫn ở thế giới và có thể chịu tác động môi trường. Chưa kiểm chứng khi mất chunk hoặc nhiều người ném cùng lúc.

**Thủ hộ** kiểm tra vùng 3×3×4. Sân mới dùng vòng lặp marker sẵn có mỗi giây, kích hoạt khi người chơi Survival ở gần tâm trong 12 block và lùi xa hơn 2,5 block. Chỉ đánh dấu đã chiếm sau khi tìm thấy thực thể boss. Công trình cũ vẫn sử dụng sự kiện khám phá.

## Vị trí thử nghiệm

| ID | Môi trường | Điểm cần thử |
|---|---|---|
| `witch_sister` | Đầm lầy thường và ngập mặn, ba trụ trăng khuyết | Cây, nước và hai điểm triệu hồi phụ |
| `warped_mosco` | Rừng Warped, hang ở Y 55 | Cửa hang, dòng dung nham và khoảng bay |
| `hullbreaker` | Đáy biển sâu, tám cột và hai nguồn bọt | Mực nước tự nhiên, vật phẩm nổi, đường lao |
| `tremorzilla` | Hai cánh La Mã nối bằng Jigsaw | Mối ghép, tường trục ngắn, vòng nổ và tia chéo |
| `void_worm` | Đảo nâng trên End Highlands và Midlands | Khoảng cách tới mép vực và thân giun |
| `luxtructosaurus` | Nether Wastes và Basalt Deltas, Y 55 | Trần vòm, đường thoát và dung nham |

Năm đền mới dùng mẫu 47×47 với vòng trong bán kính 17 block. Sân La Mã tăng từ 51×37 lên 51×47. Đây là kích thước mẫu thử, nhỏ hơn phương án ý tưởng 65–97 block. Chưa kiểm tra được độ dốc bên ngoài hay va chạm với công trình từ pack khác trên nhiều seed.

| ID sân thủ hộ | Biome | Bán kính trống | Chi tiết |
|---|---|---:|---|
| `mimic` | Jungle | 13 | Cửa kho bậc đá |
| `royal_guard` | Dark Forest | 15 | Đại sảnh, cờ hiệu |
| `fair_challenger` | Snowy Plains | 15 | Vòng đấu băng |
| `farseer` | End Highlands | 18 | Thấu kính và quỹ đạo |
| `magnetron` | Dripstone Caves | 17 | Nam châm, nền đồng |
| `mega_knight` | Taiga | 17 | Tường thành và cờ |
| `redstone_golem` | Stony Peaks | 17 | Cuộn dây, mạch vuông |
| `master_samurai` | Cherry Grove | 18 | Cổng torii, hoa năm cánh |
| `the_immortal` | Desert | 16 | Lăng mộ sa thạch |
| `grimgar_bugbear` | Old Growth Pine Taiga | 17 | Trại chiến và mái vải |
| `morbex_feared` | Pale Garden | 18 | Tháp nhọn, sao tám cánh |
| `blighted_marrow` | Swamp | 18 | Xương sườn và đốt sống |
| `blazing_devil` | Soul Sand Valley | 18 | Cổng sừng và rãnh lửa |
| `forsaken` | Deep Dark | 18 | Khung cổng và sóng âm |

## Nhật ký

- Đợt 1 · Dựng mới 5 đền, 14 sân và mở rộng đấu trường Tremorzilla. Gói thử nội bộ qua kiểm tra 21 mảnh NBT, đường vào, marker, liên kết sáu model bàn tế và thứ tự lệnh kiểm tra lễ vật. Kiểm tra đầu tiên phát hiện một trụ chắn lối tây của Tam Tỷ. Đã xoay cụm trụ và kiểm tra lại. Sơ đồ lấy trực tiếp từ ZIP đã dựng.
- Đợt 1 · Validator nguồn đạt 0 lỗi, 0 cảnh báo. Lint 26.3 trên gói thử đạt 0 lỗi, còn 13 cảnh báo ở cổng End và sách khởi đầu. Kiểm tra 22 rig, 55 chiêu, 55 clip, 84 mẫu vùng đánh đều đạt. JUnit đạt 62 Core và 25 TestSuite. Kiểm tra lệnh bàn tế ở mức tĩnh, chưa chạy game. Mạng trả 403 khi lấy metadata Mojang và Modrinth. Chưa có hai RP bên ngoài để thử gói hợp nhất.
- Tiếp theo · Thử trên bản sao thế giới. Kiểm tra đầu tiên ở đền Hullbreaker, sân Tremorzilla và hai hang Nether. Thử chặn điểm sinh giữa nghi thức, ném hai lễ vật cùng lúc, thoát vào lại và xác minh số vật phẩm còn lại. So sánh vị trí ở nhiều seed, nhất là nền nổi, trần hang, độ sâu nước và va chạm công trình. Đo TPS trước khi chỉnh tần suất sinh.

- Mốc ban đầu `fcc2b9b`. Sáu điểm đặt động phụ thuộc hướng nhìn. Chỉ đấu trường Tremorzilla có bệ cố định trong NBT. Tường trục ngắn cách tâm khoảng 12 block trong khi vòng Meltdown ngoài cùng có bán kính 14 block.
