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

- [x] Đợt 24 · [Sườn núi và đồng trống](suon-nui-va-dong-trong-V4.png). Đối chiếu 4 NBT, 16 lối vào, khoảng trống trên sân, kết nối khối, đường vòng, cát và tán cây.
- [ ] Đợt 24 · Thử trong chunk mới ở các hướng xoay. Kiểm tra tiếp giáp sườn dốc, tuyết tích tụ, độ trượt, quỹ đạo nhảy, cát sau cập nhật khối và khả năng thấy mục tiêu trong giao chiến.

- [x] Đợt 23 · [Bốn hang động và Nether](hang-va-nether-V4.png). Kiểm tra 16 ngưỡng, mặt trong vách và trần, khoảng bay, kết nối khối, đường ray và lối khom trên NBT.
- [ ] Đợt 23 · Chạy lại GameTest chất lỏng, nghi thức và Jigsaw. Trong chunk mới trên Paper, thử lối ra cả bốn hướng, nguồn lava cao hơn ngưỡng, ray sau tải lại, lực hút, đi khom, bổ nhào và né vành lửa.

- [x] Đợt 22 · [Sáu mẫu đầm lầy và rừng](dam-lay-va-rung-V4.png). Kiểm tra kết nối khối, bờ ao, lá bền, 24 lối vào và độ khác nhau của mặt bằng.
- [ ] Đợt 22 · Thử tiếp giáp rừng, ngập nước, góc nhìn người chơi, thay đổi sau khi tải lại và đường né ở sáu nơi trên Paper.

- [x] Đợt 21 · Mẫu nội bộ cho ba lối tiếp cận, so sánh vùng chiến đấu và xuất [mặt cắt](mat-cat-loi-vao-V4.png).
- [ ] Đợt 21 · Chạy lại GameTest chất lỏng, nghi thức và Jigsaw cho bản mới. Ghi lại biên khối Void Worm khi sinh tự nhiên.

- [x] Kiểm tra tự động vị trí, marker, vật phẩm và đường gọi boss.
- [x] Chạy validator, lint 26.3 và kiểm tra bản dựng V4.
- [x] Đợt 2 · Mô phỏng điểm đặt trên 64 seed trước khi lọc biome, kiểm tra ba cặp sân và bàn tế.
- [x] Đợt 2 · Đối chiếu lệnh kiểm tra nền với 20 mẫu ở bốn góc xoay, thử nền thủng, dung nham, vật cản và cột nước thiếu chiều sâu.
- [x] Đợt 10 · Vanilla GameTest gọi đúng 22 boss tại 20 khu vực, kiểm tra liên kết của 375 phần mô hình và 32 vùng va chạm khi sinh.
- [x] Đợt 11–12 · Chạy 55 mã chiêu tăng tốc, thử điều kiện đứng và cúi của Forsaken, nạp toàn bộ lõi với bộ ZIP nền thử nghiệm trên Vanilla 26.3.
- [ ] Đối chiếu datapack Stellarity đúng mã trong manifest trước khi xác nhận cấu hình phát hành.
- [x] Đợt 13 · Chạy bộ chọn điểm sinh, lọc biome và ghép Jigsaw của Vanilla 26.3. Đủ 20 khu vực trên cả hai seed với hai cấu hình địa hình.
- [ ] Sinh chunk thật trên nhiều seed với Paper 26.3, đối chiếu chunk cũ/mới, gói địa hình ngoài và tải lại thế giới.
- [x] Đợt 15 · Đo sát thương đợt đầu ở 84 mẫu đấu trường, thử tường khi đủ chỗ và gọi lại cùng đợt.
- [x] Đợt 16 · Kiểm tra sát thương và chuyển động kiếm Shogun khi có tường, thử lướt, né và nhận tín hiệu phá thế.
- [ ] Chơi thử đủ 20 trận, đối chiếu 55 chiêu, đo TPS khi solo và tổ đội.
- [x] Đợt 3 · Kiểm tra 375 phần mô hình V4 trỏ đến 22 PNG trong thư mục texture vật phẩm của gói nội bộ.
- [x] Đợt 3 · Kiểm kê đầu vào cho bộ đọc lệnh, gồm cả bàn tế, thủ hộ và vòng lặp marker.
- [x] Đợt 4 · Tự động hóa bước chuẩn bị hai RP, Paper và Vanilla. Kiểm tra công cụ bằng dữ liệu giả lập và dựng lại gói nội bộ.
- [x] Đợt 5 · Dựng RP hợp nhất với Stellarity và Crop & Kettle, đối chiếu PNG trong ZIP.
- [ ] Kiểm tra texture boss và bàn tế trên Vanilla Client 26.3.
- [x] Đợt 5 · Chạy bộ đọc lệnh Vanilla 26.3 trên đủ bốn nhóm hàm của ZIP mới.
- [x] Đợt 6 · Kiểm tra lối vào, góc tường ngầm và hai nguồn bọt của Hullbreaker trực tiếp trên NBT trong ZIP nội bộ.
- [x] Đợt 7 · Dời cả hai nguồn bọt, kiểm tra cột nước và hướng bọt ở bốn góc xoay bằng thư viện Vanilla 26.3.
- [x] Đợt 7 · Khép góc vát của Magnetron, Blazing Devil và Forsaken. Kiểm tra mái, cạnh tường và bốn dải cửa rộng 5 block trong ZIP.
- [x] Đợt 8 · Chạy GameTest với người chơi Survival giả lập và sáu bàn tế. Kiểm tra số lễ vật, giữ và nhả chồng vật phẩm, thời điểm sinh và hai nguồn bọt sau khi đặt đền.
- [x] Đợt 9 · Sửa 20 lỗi khung trang trí sân Tremorzilla. Kiểm tra vị trí và hướng ở bốn góc xoay bằng Vanilla GameTest.
- [ ] Xem trực tiếp khoảng cách phiến đá với đuốc tường và mối ghép hai nửa khi sinh bằng Jigsaw.
- [ ] Thử trên Paper với hai người ném lễ vật cùng lúc, thoát vào lại và tải lại chunk giữa nghi thức.
- [x] Đợt 14 · Đo xung lực lên người chơi giả lập và so sánh vật phẩm nổi ở hai nguồn bọt với nước thường trong GameTest.
- [ ] Xác nhận chuyển động thực tế, mực nước tự nhiên và đường bơi ở đền Hullbreaker trên Paper và Vanilla Client.
- [x] Đợt 14 · Đặt nước và dung nham sát góc vát, tường, mái và trên cửa của ba sân ngầm trong Vanilla GameTest.
- [ ] Kiểm tra địa hình bên ngoài và nước hoặc dung nham ở đúng cao độ lối đi khi sinh chunk trên Paper.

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
| `hullbreaker` | Đáy biển sâu, tám cột, hai nguồn bọt ngoài vòng chiến đấu | Thử mực nước tự nhiên, vật phẩm nổi và đường lao |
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

## Phân bố trước khi lọc biome

[Kiểm tra phân bố](../tests/check_v4_distribution.py) đọc trực tiếp các tệp `structure_set` trong ZIP. Mô phỏng 64 seed, mỗi trục từ −256 đến +256 chunk quanh gốc tọa độ, với 152.034 điểm dự kiến từ 20 nhóm. Giữ nguyên salt, spacing và separation. Ba sân dưới đây nhường vị trí cho bàn tế cùng biome khi hai điểm khởi tạo cách nhau tối đa 6 chunk trên cả hai trục.

| Sân thủ hộ | Bàn tế ưu tiên | Biome chung | Điểm sân trong mẫu | Trong vùng 6 chunk trước → sau |
|---|---|---|---:|---:|
| Blighted Marrow | Tam Tỷ | Swamp | 6.262 | 912 → 0 |
| Farseer | Void Worm | End Highlands | 6.267 | 582 → 0 |
| Redstone Golem | Tremorzilla | Stony Peaks | 6.247 | 540 → 0 |

Số liệu mô tả điểm dự kiến. Số công trình thực sự sinh còn phụ thuộc biome, độ cao và pack ngoài. Vì vùng loại trừ có thể giữ chỗ ngay cả khi bàn tế không sinh được, cần đo độ hiếm của ba sân trong game. Quy tắc chỉ ảnh hưởng tới lần sinh mới và không bảo đảm tránh công trình bên thứ ba hoặc hai biome giáp nhau.

## Rà soát địa hình đợt 6

Đọc các khối trong 21 mảnh NBT từ bản dựng `--local` của `df2a143`. Tọa độ dưới đây tính từ tâm sân, với mặt sàn ở Y tương đối bằng 0.

| Khu vực | Kết quả và việc cần làm |
|---|---|
| Hullbreaker | Hai khối cát linh hồn tại (−7, −17) và (7, 17) đều có gạch prismarine ngay phía trên, chặn bọt. Còn một viên gạch nữa ở độ cao 8 và 7 tương ứng. Hai vị trí đề xuất (−7, −16) và (7, 16) nằm ngoài bán kính 17 và có đủ 12 khối nước liên tục. |
| Ba sân ngầm | Đếm cột có không khí tiếp giáp ngang với vùng ngoài mẫu, bỏ qua dải cửa rộng 5 block. Magnetron, Blazing Devil và Forsaken đều hở 5 cột mỗi góc, tổng cộng 20 cột mỗi sân. Đoạn hở từ Y tương đối 3 đến 15 ở cả 20 cột. Chất lỏng chỉ có thể tràn vào nếu môi trường xung quanh cho phép. |
| Warped Mosco và Luxtructosaurus | Không phát hiện khe bên ngoài cửa theo cùng phép đo. Độ cao đặt cố định, cần kiểm tra đường ra phía ngoài bốn cửa khi sinh trong đá hoặc cạnh dung nham. |
| Void Worm và Farseer | Nền nâng trên End, đường đi dừng ở mép mẫu. Cần thử khả năng lên sân từ đảo tự nhiên và khoảng lùi trước vực. |
| Lối vào | 19 mẫu đơn có bốn dải rộng 5 block thông từ tâm đến mép sân, cao ít nhất 2 block, có nền và đúng môi trường nước hoặc không khí. Với Tremorzilla, mô phỏng đi qua các ô kề cạnh tìm được đường tới cả bốn phía khi cho phép lên xuống 1 block và tính mặt trên của phiến đá. Chưa mô phỏng va chạm chi tiết của người chơi. |

## Sinh tự nhiên và ghép Jigsaw đợt 13

Tại `ebb793e`, cả 19 mẫu đơn có `size: 0`. Jigsaw 26.3 dừng trước khi đưa mảnh đầu tiên vào cấu trúc, dù đặt trực tiếp bằng lệnh vẫn thành công. Trên seed 0 và 263 chỉ Tremorzilla có điểm sinh hợp lệ. Đã đổi sang `size: 1` cho 19 mẫu không có đầu nối. Giữ nguyên biome, độ cao, khoảng cách và salt. Chỉ áp dụng khi sinh chunk mới.

[Kiểm tra Jigsaw](../tests/CheckV4Worldgen.java) dùng bộ tạo địa hình theo seed. Cả hai cấu hình đều đạt 40/40 trường hợp, gồm 38 mẫu đơn 47×47 và hai sân Tremorzilla 51×47 có hai mảnh ngang nền, không chồng nhau. Cấu hình `foundation` dùng bộ ZIP đợt 12, gồm Terralith, Incendium và cầu nối End. Stellarity vẫn khác mã manifest. GameTest dùng thế giới phẳng để khởi động, vì vậy bộ kiểm tra đọc riêng cấu hình sinh của ba chiều không gian.

[Bảng 80 vị trí dự kiến](vi-tri-Jigsaw-V4.csv) ghi chunk khởi tạo, hướng xoay và biên khối theo từng chiều không gian. Cột `candidates` đếm các vị trí thử theo vòng vuông, không phải số chunk đã tạo hay khoảng cách gần nhất. Trên seed 0 với gói nền, Redstone Golem cần xét tới 3.892 ứng viên. Chưa tự chỉnh tần suất từ hai mẫu seed. Cần đối chiếu vị trí với chunk thật, lối ra, chất lỏng, tải lại thế giới và công trình lân cận.

## Nhật ký

- Đợt 24 · So với `ac77c06`, chỉ bốn mẫu sân đổi trong ZIP datapack. Giữ kích thước 47 × 18 × 47, marker, cấu hình sinh và toàn bộ các ô trong bán kính chiến đấu. Mỗi sân có bốn cửa rộng 5 khối, cao trống ít nhất 6 khối. Trên vòng chiến đấu, cả 16 lớp từ sàn lên đến đỉnh mẫu đều trống. Các khối trang trí nối với nền qua mặt khối.
- Redstone Golem · Mỏ bậc thang, giàn nâng bằng gỗ bọc đồng, kiện đá treo và tường chống có trụ đỡ. Lối men sườn rộng hai khối theo bán kính, không thêm mìn hoặc khối redstone. Chưa xác nhận chân tường tiếp đất ở sườn dốc sau khi Jigsaw xoay.
- Fair Challenger · Khán đài cong, bảy chóp băng phủ tuyết và bờ tuyết phía đối diện. Trên vành ngoài rộng hai khối chỉ dùng tuyết đặc và andesite làm sàn, giữ nguyên hoa văn băng của sân cũ. Cả đường vòng ở đây và ở mỏ đều trống đầu ít nhất 3 khối.
- Mega Knight · Tháp cờ đỏ lệch một góc, tường răng cưa, bốn cây thông có lá bền và bốn hình nhân tập luyện. Dịch tháp một khối ra ngoài sau khi phát hiện góc tường lấn vào bán kính 17.
- The Immortal · Cổng lăng có dải gốm lam, tượng gãy, hai dãy bậc bên đường rước và cồn cát lệch một bên. Cả 139 khối cát đều đặt trực tiếp trên sa thạch. Chưa kiểm tra độ ổn định khi người chơi phá nền.
- Năm bộ kiểm tra V4 và validator đạt. Lint ZIP 26.3 có 0 lỗi và 13 cảnh báo cũ. Chưa chạy Vanilla GameTest, Paper hoặc client cho đợt này. Thiếu máy chủ, yêu cầu tải danh sách phiên bản từ Mojang trả HTTP 403.

- Đợt 23 · So với `3925089`, chỉ bốn NBT đổi trong datapack nội bộ. Kích thước mẫu, marker, sàn trong vòng chiến đấu và quy tắc sinh giữ nguyên. Hai hang Nether bổ sung mỗi nơi 204 khối nối phía trên trần trong phạm vi vòng chiến đấu. Không hạ trần. Kiểm tra kết nối theo mặt khối không tìm thấy cụm tách rời.
- Magnetron · Hai nhánh ray dài 10 khối dọc trục bắc–nam, giàn chống gỗ và mạch đồng sát vách. Bỏ khối sắt trang trí để dễ nhận ra mục tiêu phá trong trận.
- Forsaken · Hai vòm lệch, đèn thấp và nhánh đi khom dài 7 khối, rộng 2 khối, cao 1,5 khối dưới phiến đá đặt nửa trên. Có chỗ đứng ở hai đầu và đường ngang trở về sân.
- Warped Mosco · Thân nấm rỗng, tán nấm và rễ sát vách. Giải phóng 15 ô trong khoảng bay ở bán kính 17. Luxtructosaurus có sáu xương sườn, hai bờ bazan cao thấp khác nhau và đường rút có đèn. Giải phóng 4 ô trên sân, giảm magma từ 100 còn 64 khối, tránh các trục ra cửa.
- Mỗi cửa có ngưỡng rộng 5 khối, cao 1 khối, phía trên còn trống ít nhất 6 khối. Tìm đường ngang ở lớp chất lỏng đầu tiên bị chặn tại cả 16 cửa. Mở một khối giữa từng ngưỡng thì đường thông. Mở rộng GameTest từ 4 lên 20 ngưỡng gồm cả Blazing Devil. Đây là phép thử trong Overworld, cần thử thêm tốc độ lan của lava trong Nether.
- Năm bộ kiểm tra V4 và validator đạt, lint 26.3 có 0 lỗi và 13 cảnh báo cũ. Đã kiểm tra cú pháp hai tệp Java và đọc lại hai ZIP thử nghiệm. Thiếu bộ máy chủ nên chưa chạy GameTest, sinh chunk hay kiểm tra trên client.

- Đợt 22 · Đối chiếu với `a46bef0`. ZIP nội bộ chỉ thay 6 NBT, không đổi kích thước, tọa độ marker, khối bên trong vòng chiến đấu hoặc cấu hình sinh. Có đủ 24 dải tiếp cận rộng 5 block và cao trống ít nhất 4 block trong mẫu. Mỗi nơi có đường viền sàn và tập ô khô trống đầu riêng.
- Tam Tỷ có ba am trăng, hai cây ngập mặn, ba ao và đường gỗ. Blighted Marrow có ba cặp xương sườn, xương đuôi và hai nhánh bờ qua đầm. Đã kiểm tra 56 và 60 ô nước tương ứng, đều có đáy và bờ bao trong mẫu.
- Mimic có kho sập mái phủ rêu và rễ cây. Royal Guard có cổng cờ lam, hành lang gỗ và tường vỡ. Grimgar có hai lều, cọc rào, vệt kéo gỗ và cây vân sam. Morbex có tháp đen, cây sồi nhợt và tường đứt đoạn.
- Đã sửa các khối rời ở mái hành lang, nhánh sồi, đầu trăng và bờ ao. [Bộ kiểm tra](../tests/check_v4_sanctuaries.py) đọc ZIP và kiểm tra đường nối qua các mặt khối đến tâm, bỏ qua đất dưới sàn. Năm bộ kiểm tra V4 và validator đạt. Lint ZIP còn 13 cảnh báo cũ, 0 lỗi. Cần thử trong chunk mới trước khi xác nhận hoạt động trên địa hình thật.

- Đợt 21 · [Bảng tiến độ chung](../TIEN_DO_CAI_TIEN.md). So với ZIP trước khi chỉnh, Hullbreaker thay 328 vị trí, Blazing Devil 84 và Void Worm 1.161, kể cả ô không khí mới ghi trong mẫu. So theo gốc marker, cả ba đều có 0 thay đổi trong vòng chiến đấu. Năm bộ kiểm tra V4 đạt, lint ZIP nội bộ 0 lỗi và 13 cảnh báo cũ.
- Hullbreaker · Hai dải đèn hai bên đường bơi rộng 5 block, bậc prismarine, bốn trụ thấp lệch và hai cột cũ gãy ngắn. Giữ hai cột nước 12 block trên cát linh hồn. Chưa đo đường lấy khí từ độ sâu tự nhiên.
- Blazing Devil · Bốn ngưỡng cao 1 block rộng 5 block, phía trên trống tối thiểu 6 block. Mô phỏng tìm đường ngang ở lớp chất lỏng thứ nhất không thông vào sân. Bỏ một viên giữa ngưỡng ở từng cửa thì đường thông. Đã bổ sung ca thử nguồn nước và lava trong GameTest. Chưa thử động lực dòng chảy hoặc nguồn cao hơn ngưỡng trên bản mới.
- Void Worm · Bậc rộng 3 block, hạ 13 block về chiếu nghỉ. Móng sâu hơn 4 block, giảm độ lệch đặt mẫu từ +4 xuống 0 để giữ tổng cao độ sàn theo phép chiếu cũ. Marker chuyển từ Y nội bộ 10 tới 14. CSV đợt 13 vẫn là bản đối chứng. Chưa xác nhận chiếu nghỉ chạm nền thật trên đảo dốc hoặc cạnh vực.

- Rà soát sau đợt 20 · [Kế hoạch cải tiến chung cho 20 khu vực](Ke-hoach-cai-tien-dia-hinh-V4.md) ở trạng thái `PROPOSED`. Dựng lại bản nội bộ từ `f388b6c` và chạy năm bộ kiểm tra Python đạt. Đã đo độ trùng mặt bằng và liệt kê 30 tổ hợp công trình và góc xoay chưa có trong CSV. Chưa thay mẫu hoặc thử chơi trên Paper.

- Đợt 16 · 21/12/2026 · [Shogun](../tools/build_shogun_trial.py) từng gây 18 sát thương ở tick 32 dù tường đá chắn giữa kiếm và mục tiêu. Sau sửa, tường cách 3 block chặn hai kiếm giữa, mục tiêu cách 5 block mất 0 máu. Kiếm đầu dừng ở mốc 2 block tại tick 32 và 40 cả khi gỡ tường sau va chạm. Làn bên vẫn gây 18. Sáu làn trống đều trúng đúng khung, hai lối né không trúng. Lướt gây 16 khi trống, 0 khi bị chặn.
- Đợt 16 · Đỡ từ tick 16 đến hết 39. Phục hồi 20 tick khi đỡ bình thường, 40 tick khi nhận tín hiệu phá thế giả lập ở tick 22. Tổng 15 ca Shogun đạt trên Vanilla GameTest. Nạp lại lõi cùng 29 gói nền đợt 12 thành công. Chưa chạy sự kiện đòn đánh của plugin Paper, chưa xem độ mượt trên client.

- Đợt 15 · 21/12/2026 · [GameTest vùng đánh](../tests/CheckV4Rituals.java) dùng người chơi Survival giả lập không giáp, cách nhau 22 tick. Với 51 đòn AI và CovenStar, 84/84 mẫu không trúng sớm ở mốc trước 2 tick, trừ đúng máu ở điểm đại diện khi đợt đầu chạm và không tính trùng khi gọi lại đợt đó. Tường đá ngăn 59/59 mẫu có điểm thử xa hơn 2,5 block. Đo riêng phần xét va chạm để tránh việc lao vào tường làm kết thúc chiêu trước khi kiểm tra. Chưa đo mọi điểm biên hay đợt đánh sau.

- Đợt 14 · 21/12/2026 · [Thử chất lỏng](../tests/CheckV4Fluids.java) trên ba sân Magnetron, Forsaken và Blazing Devil. Bản trước lọt chất lỏng ở 9/48 mặt thử sau 100 tick, phần trên cửa mở tới mái. Đã khép bằng vòm cao 6–8 block. Lần chạy sau đạt 0/48 mặt bị lọt, 12/12 ô đối chứng có dòng chảy. Giữ đủ 12 cửa rộng 5 block. Chất lỏng có thể đi qua phần cửa để mở. Thử cả ba mẫu trong Overworld, chưa mô phỏng tốc độ lan dung nham riêng của Nether.
- Đợt 14 · Ở Hullbreaker, vận tốc dọc sau khi chạm bọt của người chơi giả lập là +0,18 ở cả hai nguồn, bằng 0 trong nước thường. Trong 40 tick, đá lửa ở hai nguồn đều nổi nhanh hơn viên đối chứng. Phép thử đo phản ứng tiếp xúc, chưa xác nhận đường bơi trên client. Validator nguồn đạt 0 lỗi, 0 cảnh báo.

- Đợt 13 · Tái hiện lỗi 19 mẫu đơn trên cả hai seed và sửa độ sâu Jigsaw. Vanilla nguyên bản tăng từ 2/40 lên 40/40, cấu hình có gói ngoài đạt 40/40. Validator nguồn đạt 0 lỗi, 0 cảnh báo. Chưa xác nhận bằng Paper hoặc client.

- Đợt 12 · [Sửa trong bản dựng V4](../tools/v4_compat.py) bốn advancement dùng nguyên tố, 32 khoảng số lượng và hai khoảng cấp phù phép của 12 bảng loot. Giữ nguyên giới hạn và trọng số. Sửa năm hàm không nạp được, gồm macro trình diễn boss, nhận lại Ấn Nguyên Tố, tia sét, giờ câu cá và chu kỳ trăng. Ấn dùng vật phẩm cần câu gắn cà rốt đúng với bộ nhận chuột phải và model có sẵn.
- Đợt 12 · [Thử nạp cả lõi](../tests/check_v4_load.py) bằng Vanilla 26.3 với 30 ZIP gồm lõi, 28 datapack nền đang bật và cầu nối End. Đã loại DnT Stronghold theo cấu hình dự án. Vanilla nạp 3.499 advancement, không có lỗi trong log. Đây là kiểm tra nạp gói trên máy tạm. Chưa kiểm chứng từng vật phẩm và chu kỳ khi chơi.
- Đợt 12 · 28/29 tệp datapack trong [manifest](../external-packs/MANIFEST_26_3.json) tải được đúng SHA-512, tính cả Stronghold đã tắt. Riêng Stellarity 6.0.1, tra cứu mã `3cabac89d7eb…` trả 404. Dùng [bản Modrinth oNpN3EJL](https://modrinth.com/datapack/stellarity/version/oNpN3EJL) đã xác minh theo SHA-512 của nhà phát hành `6795c8742db9…` để thử tạm. Không thay manifest hay phân phối datapack này. Hai resource pack ngoài vẫn khớp manifest.

- Đợt 11 · Sửa điều kiện đi rón rén của Forsaken, đổi trường `condition` sang `type` để bộ nạp 26.3 đọc được. [GameTest riêng của boss](../tests/check_v4_rituals.py) chạy đủ 55 mã chiêu. Khi nạp cả lõi, phát hiện thêm 4 advancement nguyên tố và 12 loot table sai cấu trúc, cùng các tham chiếu cần datapack nền. Chưa xác nhận nạp trọn bộ.

- Đợt 10 · Chuyển [bộ thử](../tests/check_v4_rituals.py) sang dùng hàm sinh boss từ ZIP. Ở sáu bàn tế, thử chín trường hợp gồm cả ba ca hủy, triệu hồi thành công sáu lần, đủ ba chị em phù thủy. Với 14 sân thủ hộ, gọi hàm tiếp cận khi đứng giữa sân và khi có vật cản đều không tạo boss. Khi dọn trống và lùi 5 block, mỗi sân gọi đúng một lần. Đã loại lõi và đặt lại marker, không gọi trùng khi còn dấu đã nhận sân.
- Đợt 10 · [GameTest 26.3](../tests/CheckV4Rituals.java) xác nhận 22 lõi và điểm neo, 375 phần mô hình và 32 vùng va chạm có cùng mã với boss tương ứng. Log sạch lỗi. Thử trên thế giới tạm với mẫu đặt bằng lệnh và người chơi giả lập. Chưa đánh giá tầm đánh thực tế, hình ảnh trên client, AI cả trận hay TPS.

- Đợt 9 · 20 khung cũ thiếu `block_pos` hợp lệ trên Vanilla 26.3. Trong mẫu V4 mới, đổi thành `item_display` chứa cùng phiến đá, không còn khung để xoay hoặc lấy vật phẩm. Đặt cả hai nửa ở bốn hướng, mỗi lần đủ 20 phiến đá trùng ô đuốc, quay lưng vào tường gạch nứt. Không còn lỗi trong log. Đây là phép đặt mẫu bằng lệnh, chưa kiểm tra sinh tự nhiên. Validator nguồn đạt, lint 26.3 có 0 lỗi và 13 cảnh báo cũ ở cổng End và sách khởi đầu.

- Đợt 8 · [Vanilla GameTest](../tests/check_v4_rituals.py) đặt mẫu bằng lệnh, chạy hàm bàn tế mỗi tick và dùng marker thay boss. Xác nhận đủ [sáu kịch bản](../tests/CheckV4Rituals.java) dưới đây. Bộ đọc lệnh đạt 3.063 hàm. Khi đặt hai nửa đấu trường, log vẫn có 20 lỗi `Block-attached entity at invalid position: null` ứng với 20 khung vật phẩm.
- Đợt 8 · Tam Tỷ sinh thất bại từng để lại dấu giữ vật phẩm tại tick 61. Sau sửa, nhả chồng đủ 3 món và cho nhặt ngay. Chặn điểm sinh Void Worm hoặc đưa người chơi ra xa Luxtructosaurus từ tick 30 cũng giữ đủ 3 món, không gọi hàm sinh boss.
- Đợt 8 · Warped Mosco nhận hai chồng phân biệt 3 và 5 món, còn 2 và 5, marker trùng vị trí không chiếm lễ vật. Tremorzilla dùng đúng món cuối cùng. Hullbreaker còn 2/3 món, cả hai cột tự tạo bọt hướng lên đủ 12 block. Chưa kiểm tra gộp hai chồng giống hệt, kết nối lại hay chiến đấu.

- Đợt 7 · Tái hiện lỗi trên ZIP trước sửa. Dời cát linh hồn về (−7, −16) và (7, 16). [Phép thử Vanilla](../tests/CheckV4Bubbles.java) đọc NBT đã chuyển phiên bản từ ZIP hợp nhất, cho hai cột bọt hướng lên cao 12 block ở cả bốn hướng. Khi đặt gạch ở tầng 6 chỉ còn 5 tầng bọt. Chưa kiểm tra lịch cập nhật block hay người chơi trên Paper.
- Đợt 7 · Khép 20 cột mỗi sân ngầm. [Kiểm tra mẫu](../tests/check_v4_sanctuaries.py) không còn tìm thấy khe ngoài cửa ở ba sân và hai hang Nether. Đã cập nhật sơ đồ. Validator nguồn đạt 0 lỗi, 0 cảnh báo, bộ đọc Vanilla đạt 3.062 hàm. Thay đổi chỉ áp dụng khi đặt mẫu mới, không sửa công trình đã sinh.

- Đợt 6 · Dựng lại gói nội bộ, chạy `check_v4_sanctuaries.py --local` và `check_v4_distribution.py --local` đạt. Mô phỏng 64 seed vẫn cho 152.034 điểm trước khi lọc biome. Kiểm tra bổ sung phát hiện hai nguồn bọt bị chặn và ba sân hở góc. Chưa sửa mẫu, chưa sinh chunk trên Paper.

- Đợt 5 · 20/12/2026 · Đã tải được cả bốn nguồn. Xác minh hai RP bằng SHA-512, Paper 26.3 build 220 bằng SHA-256 và Vanilla Server 26.3 bằng SHA-1. Java 21 mặc định không biên dịch được bộ kiểm tra. Dùng Temurin 25.0.5.1 trong PATH để chạy `python tools/prepare_boss_v4.py`.
- Đợt 5 · Cả năm bộ kiểm tra trên bản dựng hợp nhất đạt. ZIP RP qua kiểm tra CRC và giải mã được 2.027 PNG bằng Pillow. Đối chiếu từng byte toàn bộ PNG dưới `assets/` với bản gốc đạt 433/433 Stellarity 6.0.1 và 922/922 Crop & Kettle 1.4. Phép so sánh bỏ qua biểu tượng gói và overlay dành cho phiên bản cũ.
- Đợt 5 · Vanilla 26.3 biên dịch 3.062 hàm, 0 lỗi, gồm 2.915 `dp_boss`, 61 `summon_altar`, 85 `structure_boss` và 1 `loop/marker`. Thử thêm macro V4 với UID 101. Chưa chạy thế giới Paper hoặc xem mô hình trên client. Mô phỏng 64 seed vẫn là kiểm tra trước lọc biome.

- Đợt 4 · Thêm [hướng dẫn chạy công cụ chuẩn bị V4](BOSS_V4.md#chuẩn-bị-gói-hợp-nhất-và-kiểm-tra-lệnh). Bảy bài kiểm tra ngoại tuyến đạt, gồm đối chiếu mã băm, bảo toàn tệp cũ và bỏ qua ZIP cũ nếu dựng mới thất bại. Gói nội bộ dựng lại đạt cả năm bộ kiểm tra, gồm 20 khu vực ở bốn hướng xoay, 6 bàn tế, 55 chiêu và mô phỏng 64 seed trước khi lọc biome.
- Đợt 4 · Cấu hình mạng mới đã được xuất bản nhưng máy chạy đợt này vẫn dùng cấu hình cũ. Cả hai RP, Paper và Vanilla đều bị chặn HTTP 403. Cần chạy lại `python tools/prepare_boss_v4.py` trên máy dùng cấu hình mới. Chưa xác nhận gói hợp nhất, cú pháp lệnh bằng Vanilla, sinh chunk thật hoặc chơi thử.

- Đợt 3 · Gói thử cũ dùng ảnh trong `textures/entity/boss_dp` mà không khai báo atlas riêng. Chuyển bộ xuất V4 và Shogun sang `textures/item/boss_dp`. So sánh 22 PNG trước và sau cho kết quả giống hệt từng byte. Đọc được đủ 22 ảnh RGBA 256×256. Kiểm tra liên kết 375 phần mô hình, 6 bàn tế, 20 khu vực, 55 chiêu, 84 mẫu vùng đánh, 55 clip và mô phỏng 64 seed đều đạt. Validator nguồn đạt, lint ZIP nội bộ còn 13 cảnh báo cũ và 0 lỗi.
- Đợt 3 · Dùng Java 25 chạy riêng phần chọn tệp trong ZIP nội bộ. Có 3.062 tệp khác nhau gồm 2.915 hàm boss, 61 hàm bàn tế, 85 hàm thủ hộ và 1 hàm điều phối marker. Chưa biên dịch lệnh bằng Vanilla hoặc thử hiển thị trên client. Khi kiểm tra lại, bốn nguồn tải Paper, Mojang và Modrinth vẫn trả HTTP 403 trên máy đang chạy.

- Đợt 2 · Kiểm tra 20 mẫu × 4 hướng xoay đạt sau khi sửa điều kiện nền. Nền đá dưới dung nham từng làm phép kiểm tra chấp nhận vị trí nguy hiểm. Bây giờ khoảng hạ một block phải an toàn và có nền đỡ. Giữ bậc sa thạch tại Tremorzilla và bổ sung khối thạch anh tím cho hai vị trí phụ của Tam Tỷ.
- Đợt 2 · Đối chiếu bộ sinh số của phép mô phỏng với 1.000 cặp kết quả từ Java 25. Mô phỏng 64 seed đạt cho ba cặp có vùng loại trừ. Validator đạt, lint gói V4 có 0 lỗi và 13 cảnh báo cũ. Kiểm tra 55 chiêu, 84 mẫu và 55 clip đạt. Chưa chạy Paper, chưa xác minh TPS hay pack hợp nhất. Đã đề xuất thêm miền tải Paper, Mojang và Modrinth trong cấu hình cloud sau lỗi HTTP 403.

- Đợt 1 · Dựng mới 5 đền, 14 sân và mở rộng đấu trường Tremorzilla. Gói thử nội bộ qua kiểm tra 21 mảnh NBT, đường vào, marker, liên kết sáu model bàn tế và thứ tự lệnh kiểm tra lễ vật. Kiểm tra đầu tiên phát hiện một trụ chắn lối tây của Tam Tỷ. Đã xoay cụm trụ và kiểm tra lại. Sơ đồ lấy trực tiếp từ ZIP đã dựng.
- Đợt 1 · Validator nguồn đạt 0 lỗi, 0 cảnh báo. Lint 26.3 trên gói thử đạt 0 lỗi, còn 13 cảnh báo ở cổng End và sách khởi đầu. Kiểm tra 22 rig, 55 chiêu, 55 clip, 84 mẫu vùng đánh đều đạt. JUnit đạt 62 Core và 25 TestSuite. Kiểm tra lệnh bàn tế ở mức tĩnh, chưa chạy game. Mạng trả 403 khi lấy metadata Mojang và Modrinth. Chưa có hai RP bên ngoài để thử gói hợp nhất.
- Tiếp theo · Đối chiếu Stellarity và thử trên bản sao thế giới có Paper 26.3 cùng Vanilla Client 26.3. Kiểm tra đầu tiên ở đền Hullbreaker, sân Tremorzilla và hai hang Nether. Đối chiếu kết quả GameTest với hai người thật, thử thoát vào lại và tải lại chunk trong 60 tick. So sánh vị trí ở nhiều seed, nhất là nền nổi, trần hang, độ sâu nước và va chạm công trình. Đo TPS trước khi chỉnh tần suất sinh.

- Mốc ban đầu `fcc2b9b`. Sáu điểm đặt động phụ thuộc hướng nhìn. Chỉ đấu trường Tremorzilla có bệ cố định trong NBT. Tường trục ngắn cách tâm khoảng 12 block trong khi vòng Meltdown ngoài cùng có bán kính 14 block.

## Đợt 5 · Hoàn thành 20/20 mẫu nội bộ

[Bốn góc nhìn từ NBT](dau-truong-dac-biet-V4.png) · Torii của Shogun, đài quan sát Farseer, cổng Tây và khán đài Đông của Tremorzilla. Dựng lại bằng `python tools/preview_v4_woodlands.py --monuments` sau khi build.

Đã kiểm tra 21 mảnh NBT theo bốn hướng và chạy đạt GameTest nghi lễ trên Vanilla 26.3. Còn phải kiểm tra ghép địa hình trong chunk mới và đánh thử trên Paper 26.3 với Vanilla Client. Công trình đã sinh giữ nguyên.
