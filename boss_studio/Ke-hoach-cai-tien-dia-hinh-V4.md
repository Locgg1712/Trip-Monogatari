# Boss V4 · Kế hoạch chung cho địa hình, bàn tế và sân thủ hộ

**Đang thực hiện · `IMPLEMENTING`** · Nhánh `codex/boss-remaster-v4` · Mốc đánh giá [`f388b6c`](https://github.com/Locgg1712/Trip-Monogatari/commit/f388b6c3431fe02f4ca3ee8145bf2b3ea6fec853)

**Mục tiêu** là để người chơi nhận ra nơi sắp đến từ địa hình, tìm được lối vào tự nhiên, đọc được đòn của boss và có đường rút. Chỉ thay phần ảnh hưởng tới đánh nhau sau khi đã đo ở sân cũ. Đề xuất làm mẫu **Hullbreaker, Blazing Devil và Void Worm** trước để thử ba vấn đề khác nhau là độ sâu nước, cửa hang và mép vực.

Dùng file này để quyết định thứ tự và tích các cải tiến mới. [Nhật ký kỹ thuật](Tien-do-ban-te-va-dia-hinh-V4.md) và [bảng 55 chiêu](Tien-do-55-chieu-boss-V4.md) lưu kết quả từng lần chạy. [Hướng dẫn dựng gói](BOSS_V4.md) · [Mặt bằng hiện tại](mat-bang-V4.png) · [80 vị trí dự kiến](vi-tri-Jigsaw-V4.csv)

**Đã có 20/20 mẫu cải tiến nội bộ.** [Phối cảnh sườn núi và đồng trống](suon-nui-va-dong-trong-V4.png) · [Mặt cắt bốn hang](hang-va-nether-V4.png) · [Phối cảnh sáu sân đầm lầy và rừng](dam-lay-va-rung-V4.png) · [Bảng tiến độ toàn dự án](../TIEN_DO_CAI_TIEN.md) · [Mặt cắt ba lối vào](mat-cat-loi-vao-V4.png). Số liệu mặt bằng và CSV trong mục 1 mô tả mốc trước khi sửa. Chưa có máy chủ để hoàn thành phần A. Đã dựng ba mẫu riêng ở bước B và so sánh ZIP với bản đối chứng `e1152cd`. Giữ nguyên các ô cần đo thực tế.

## 1. Kết quả rà soát

- [x] Đối chiếu 20 khu vực với 21 mảnh NBT, cách đặt công trình và cơ chế chiến đấu.
- [x] Dựng lại gói nội bộ ở mốc trên. Năm bộ kiểm tra về địa hình, phân bố, boss, clip và AI đều đạt. Mô phỏng 152.034 điểm trên 64 seed diễn ra trước khi lọc biome.
- [x] So sánh hình dạng nền và khoảng trống tầm người chơi. Đọc lại 80 dòng Jigsaw theo cặp cấu hình và seed.
- [ ] Đo địa hình thật phía ngoài mẫu, chụp góc nhìn người chơi, thử từng trận trên Paper và Vanilla Client 26.3.

### Điểm đã có bằng chứng

Các đợt trước đã sửa độ sâu ghép Jigsaw cho 19 mẫu đơn, hai cột bọt Hullbreaker, góc vát và vòm của 12 cửa sân ngầm, giá đuốc Tremorzilla và việc nhả lễ vật khi triệu hồi thất bại. Nhật ký GameTest ghi nhận 22 boss tại 20 khu vực, 55 mã chiêu chạy tăng tốc, 84 mẫu vùng đánh và 48 điểm thử chất lỏng không còn rò qua phần tường được thử. Các phép thử chất lỏng ở ba sân ngầm dùng Overworld. Dòng chảy qua chính miệng cửa và tốc độ lan trong Nether vẫn cần đo.

### Vì sao nhiều sân trông giống nhau

Đo trên ZIP nội bộ bằng hàm [unpack](../tests/check_v4_sanctuaries.py). Lấy marker làm gốc ngang, chọn lớp ngay dưới marker làm sàn. So sánh tập tọa độ X/Z có sàn, sau đó chỉ giữ ô có hai khối không khí hoặc nước liền nhau phía trên. Bỏ qua màu, vật liệu, công trình cao và vùng ngoài mẫu. Tách riêng hai mảnh La Mã. Đây là phép đo hình học, chưa xét va chạm chi tiết hay đánh giá hình ảnh trong game.

| Quan sát ở 19 mẫu đơn | Ý nghĩa khi cải tiến |
|---|---|
| Chỉ có 6 hình nền khác nhau. Cả 5 đền đơn có cùng 1.624 ô sàn tại đúng cùng vị trí. | Đổi đường viền, hình khối nhìn từ xa và hướng tiếp cận trước khi đổi màu nền. |
| Có 13 hình vùng trống. Farseer, Shogun, Morbex và Blighted Marrow trùng 1.181 ô. Magnetron, Mega Knight và Grimgar trùng 1.305 ô. Blazing Devil và Forsaken trùng 1.173 ô. | Đối chiếu từng nhóm bằng ảnh cùng góc chụp. Phân biệt được bằng hình dáng ngay cả khi tắt hạt hiệu ứng. |
| 19 mẫu đều có bốn dải rộng 5 block thông trong mẫu. | Giữ đường đi bên trong và tạo khác biệt bằng bậc ngoài, vòm, bến, cầu hoặc đường mòn. Đo tiếp từ cửa ra địa hình thật. |

### Những điểm dễ bỏ sót khi đọc bảng Jigsaw

Hai seed 0 và 263 × hai cấu hình `vanilla` và `foundation` × 20 khu vực đều tìm được điểm bắt đầu hợp lệ. [Bộ thử](../tests/CheckV4Worldgen.java) dừng ở vị trí đầu tiên đạt điều kiện. CSV chỉ bao phủ **50/80 cặp khu vực và góc xoay** khác nhau. Fair Challenger xuất hiện cùng một hướng cả bốn lần. Chạy thêm seed để bù các hướng thiếu. Khi cần kiểm tra nhanh hình học, đặt mẫu có kiểm soát ở hướng thiếu và ghi riêng kết quả.

<details>
<summary>30 trường hợp còn thiếu trong bảng vị trí tự nhiên, nhóm theo hướng cần tìm</summary>

| Hướng cần tìm | Số mẫu | ID công trình |
|---|---:|---|
| 0° | 4 | `court_blighted_marrow`, `court_fair_challenger`, `sanctuary_luxtructosaurus`, `sanctuary_void_worm` |
| 90° thuận | 6 | `court_fair_challenger`, `court_farseer`, `court_mega_knight`, `court_mimic`, `sanctuary_hullbreaker`, `sanctuary_void_worm` |
| 180° | 11 | `court_fair_challenger`, `court_farseer`, `court_forsaken`, `court_master_samurai`, `court_mimic`, `court_royal_guard`, `court_the_immortal`, `sanctuary_luxtructosaurus`, `sanctuary_warped_mosco`, `sanctuary_witch_sister`, `tremorzilla_arena` |
| 90° ngược | 9 | `court_blazing_devil`, `court_blighted_marrow`, `court_forsaken`, `court_magnetron`, `court_redstone_golem`, `court_royal_guard`, `court_the_immortal`, `sanctuary_hullbreaker`, `tremorzilla_arena` |

</details>

Các số dưới đây lấy từ CSV. Y sàn dự kiến bằng `min_y` cộng độ dày móng đọc từ NBT. Tọa độ chunk chỉ dùng để tìm vùng khảo sát. Không dịch chuyển thẳng người chơi tới đó.

| Cấu hình và seed | Vùng cần xem trước | Điều cần xác minh |
|---|---|---|
| foundation · 263 | Hullbreaker, chunk (−40, 46), sàn dự kiến Y 6. Ba mẫu còn lại Y 35, 38, 37. | Độ sâu từ mặt nước, nguồn khí, đường bơi lên khi hết hơi và khả năng thấy bệ từ cửa. |
| foundation · 0 | Blazing Devil, chunk (121, 64), sàn Y 57. Warped Mosco và Luxtructosaurus đều có sàn Y 54, marker Y 55. | Đo lối ra tại đúng cao độ người đứng. Tìm cửa nhìn ra đá đặc hoặc lava ngang ngưỡng. |
| foundation · 263 | Void Worm, chunk (−78, 91), sàn Y 133. | Đo chênh lệch với đảo xung quanh, lối lên, đường về và khoảng rơi. Y tuyệt đối cao chưa chứng minh sân bị treo. |
| foundation · 0 | Redstone Golem, chunk (−1683, 902), xét 3.892 ứng viên. | Kiểm tra sườn núi và công tìm kiếm. Số ứng viên không đo quãng đường đi. Chưa có cơ sở giảm spacing. |

## 2. Nguyên tắc thiết kế và giới hạn

1. **Từ xa đến gần.** Mỗi nơi có một hình dáng dễ nhận ra, một dấu chỉ đường cùng vật liệu và một chi tiết kể chuyện ở cửa. Đặt chi tiết dày nhất ở vành ngoài. Tránh bốn bản sao của cùng một cổng.
2. **Giữ vùng né.** Ở lần thử đầu, giữ vòng trống bán kính 17 block cho năm đền đơn, vùng giữa bán kính 15 của sân La Mã và bán kính riêng của từng sân thủ hộ. Giữ nền liên tục. Không thêm chi tiết cao trong vùng đáp, làn lao, điểm sinh phụ hoặc đường thấy tín hiệu. So lại tầm đánh ở cả mép sân.
3. **Đường ra thực sự dùng được.** Mục tiêu đề xuất cho sân cạn là ít nhất một đường vào và ra rộng 2 block, trống đầu 2 block, chênh tối đa 1 block mỗi bước, không đào, đặt khối hay bay. Đo từ nền tự nhiên ngoài mẫu tới tâm rồi quay ra. Nếu có hai tuyến, kiểm tra một tuyến khi tuyến kia bị chặn. Đền biển cần đường bơi liên tục và lối lên lấy khí. Đảo End cần đường tiếp cận từ đảo liền kề, tránh cầu cụt giữa vực.
4. **Công trình hòa vào biome.** Thử móng thu nhỏ dần, bậc, đá vụn và cây bản địa ở vành ngoài. Đo địa hình sau sinh trước khi chọn mảnh nối. Một mẫu NBT cố định không biết độ dốc phía ngoài. Nếu cần, thử mảnh Jigsaw nối riêng cho từng biome và đo lại kích thước, phép xoay, khoảng loại trừ và tương thích pack.
5. **Nhìn rõ đòn.** Tránh lát nền giống tia, mìn, vòng nổ hoặc vật thể phải phá. Dùng tương phản sáng tối và hình khối. Xem ở mức hạt thấp, ban đêm, trong nước và khi nhiều người cùng đứng trước bệ. Không dùng lửa hay lava thật để minh họa chiêu.
6. **Giữ tiến trình và thế giới cũ.** Dựng thử riêng qua datapack và RP hợp nhất không shader. Giữ ID, thẻ bản đồ, marker, lễ vật, tầm và sát thương. Không thay plugin, tần suất, nhóm biome hay cơ chế chiếm sân trong vòng thiết kế đầu. Chỉ sinh kiến trúc mới ở chunk mới. Không tự san nền công trình cũ.

## 3. Sáu bàn tế

### Hullbreaker · Thánh điện dưới biển

- **Tiếp cận.** Dùng hai hàng cột gãy lệch chiều cao như lối rước xuống đền. Bậc đá chìm dần vào đáy biển, hai mốc sáng dẫn đến hai lối bơi lên. Bên ngoài phủ cụm đá và san hô phù hợp nhiệt độ biome.
- **Giữ trận đấu.** Chừa khoảng lao ngang và đường lên khỏi dòng hút. Đánh dấu hai chân cột bọt bằng vành tối. Giữ cát linh hồn tại (−7, −16), (7, 16) tương đối với tâm và 12 khối nước liên tục phía trên mỗi nguồn.
- **Nghiệm thu.** Bơi từ ngoài đền, thả lễ vật, lùi và ngắt niệm. Thử vật phẩm nổi, thoát dòng hút, đường lên mặt biển và quay lại sau khi tải lại chunk. Đo cả trường hợp Y 6.

### Warped Mosco · Tổ ký sinh trong rừng Warped

- **Tiếp cận.** Tạo vệt nấm nhỏ dẫn tới thân nấm bị khoét, các tán chồng lệch ở một phía và rễ ôm cửa phụ. Để ánh sáng lọt qua vành tán.
- **Giữ trận đấu.** Đưa rễ và tổ sát vách, giữ khoảng bay từ tâm đến đường bổ nhào. Hình dáng tổ tĩnh phải khác túi máu có thể phá.
- **Nghiệm thu.** Từ rừng đi tới cửa mà không phải đào xuyên đá. Thử bổ nhào từ hai hướng, phá túi máu và xác nhận không kẹt dưới tán.

### Luxtructosaurus · Miệng núi lửa hóa thạch

- **Tiếp cận.** Một sườn bazan dựng đứng, sườn đối diện vỡ thành bậc thấp. Xương sườn hóa thạch hướng về miệng hang, đá tối liền mạch dẫn ra ngoài.
- **Giữ trận đấu.** Đặt magma ngoài đường rút. Giữ khe né vành lửa, không để cột hay xương che đường đánh cuối. Chọn màu biển báo cửa khác màu hiệu ứng phun trào.
- **Nghiệm thu.** Thử tại Nether Wastes và Basalt Deltas. Quan sát dòng chảy ở ngưỡng cửa sau khi cập nhật khối, đường lui khi vành lửa khép và tải máy chủ khi nổ.

### Void Worm · Đảo phong ấn nứt vỡ

- **Tiếp cận.** Tạo đuôi đảo thuôn có bậc xuống nền End, một cung phong ấn nghiêng và các mảnh vỡ ngoài đường đi. Mảnh nối cần có điểm tựa thật ở đầu bên kia.
- **Giữ trận đấu.** Dùng viền sáng, thấp để báo mép vực. Giữ vùng lùi giữa vòng chiến đấu và mép đảo. Đặt mảnh vỡ ngoài quỹ đạo thân và đuôi.
- **Nghiệm thu.** Đi bộ cả hai chiều từ đảo gốc, thử lùi khi bị siết và né tia ở sát mép. Kiểm tra đầu, thân, đuôi khi có hai boss cùng loại trong khu thử riêng.

### Tam Tỷ Phù Thủy · Nghi lễ đầm lầy

- **Tiếp cận.** Ba cụm am lệch nhau quanh vũng bùn, lối gỗ đứt đoạn có đá bước xen kẽ và rễ ngập mặn quấn chân am. Dùng đèn thấp dẫn về bệ khô.
- **Giữ trận đấu.** Chừa hai vị trí sinh phụ, vòng sao và đường nhìn tới cả ba người niệm. Giới hạn lá, dây leo và nước ở rìa.
- **Nghiệm thu.** Thử Swamp và Mangrove Swamp, đủ bốn hướng. Chặn lần lượt từng vị trí phụ trong nghi thức. Kiểm tra hủy, hoàn trả lễ vật và ngắt niệm khi đủ bộ ba.

### Tremorzilla · Đấu trường La Mã

- **Tiếp cận.** Giữ hai cánh 51×47 khi ghép xong. Làm một cổng khải hoàn rõ từ xa, một khán đài sập dần thành đường dốc và lối phụ qua hành lang ngoài.
- **Giữ trận đấu.** Bảo toàn đầu nối và bệ giữa hai mảnh, không che giá đuốc, không đặt đống đổ nát vào đường né tia. Kiểm tra trục ngắn trước khi tính tới việc mở rộng.
- **Nghiệm thu.** Kiểm tra hai nửa ngang nền khi sinh tự nhiên, đủ 20 giá đuốc sau khi tải lại. Đi từ cổng vào tâm, né chuỗi tia chéo và đo vùng an toàn của vụ nổ ở sát tường.

## 4. Mười bốn sân thủ hộ

Bán kính tính từ tâm, đơn vị block. Mỗi sân cần giữ vùng sinh, kiểm tra khi người chơi tiến vào phạm vi 12 block và khi đứng sát tâm trong 2,5 block. Chỉ ghi nhận đã chiếm sau khi boss thực sự xuất hiện.

| Khu vực · bán kính | Dấu hiệu nhận biết và đường tiếp cận đề xuất | Phép thử riêng |
|---|---|---|
| Mimic · 13 · Jungle | Kho báu bị cây nuốt, bậc đá lộ giữa rễ, nửa mái vỡ mở về rừng. | Dụ vồ từ bậc vào sân. Rễ không cản điểm đáp hoặc quất lưỡi. |
| Royal Guard · 15 · Dark Forest | Cổng thành cũ nối đường lát đá, một dãy cờ xanh và hành lang đổ về một bên. | Né cú húc sang hai phía và thấy lúc khiên hạ dù đứng gần cổng. |
| Fair Challenger · 15 · Snowy Plains | Sân đấu tuyết có khán đài băng hình lưỡi liềm, phía đón gió phủ tuyết dày. | Thử độ trượt và lối vòng sau lưng. Kiểm tra thêm ba hướng xoay còn thiếu trong CSV. |
| Farseer · 18 · End Highlands | Đài quan sát lệch tầng với vòng thấu kính lớn trên một trụ và bậc đá End ở chân trụ. | Tia mắt và xung lan còn rõ. Người chơi lùi khỏi tia mà không bước thẳng ra vực. |
| Magnetron · 17 · Dripstone Caves | Hầm quặng có hai nhánh ray cụt ngoài sân và gân đồng chạy lên vòm. | Lực hút, đẩy không kéo xuyên vách. Phân biệt hai khối sắt có thể phá với phần trang trí. |
| Mega Knight · 17 · Taiga | Thành lũy có tháp canh lệch góc, bãi tập phía trước và hàng thông thưa phía sau. | Cú nhảy được chọn khi đủ trần và bị từ chối dưới mái. Vẫn thấy điểm đáp khi đứng gần tháp. |
| Redstone Golem · 17 · Stony Peaks | Mỏ bậc thang có giàn nâng bên vách và móng chống ở sườn thấp. | Kiểm tra lối đi men sườn. Rãnh trang trí không lẫn với mìn, vết nứt và ba trụ cần phá. |
| Shogun · 18 · Cherry Grove | Một cổng torii lớn dẫn vào sân, hai tường gỗ ngắn lệch nhau và vườn đá ngoài rìa. | Thử sáu làn kiếm, hai khe né, nhát chém tâm, đỡ trước và đánh sau lưng với plugin. |
| The Immortal · 16 · Desert | Lăng bán vùi, cồn cát tựa một bên, đường rước từ tượng gãy xuống bậc thềm. | Cát không sập vào điểm trồi lên. Hai đèn hồi sinh nổi bật và phá được trước ngưỡng máu. |
| Grimgar · 17 · Old Growth Pine Taiga | Trại chia hai cụm lều, đường kéo gỗ cắt chéo sân ngoài, cọc rào bị bẻ gãy. | Né đường nứt phân nhánh và đòn trễ ở sát rào. Không kẹt giữa lều và vách. |
| Morbex · 18 · Pale Garden | Tháp nhọn đơn độc, cây nhợt đổ nghiêng thành lối dẫn và tường đá đứt khúc. | Phân biệt cầu linh hồn với đèn, thấy khoảng né cả hai lớp lưỡi hái khi trời tối. |
| Blighted Marrow · 18 · Swamp | Xương sống nổi thành doi đất giữa bùn. Lối vòng hai bên tách từ sớm, khác ba am của Tam Tỷ. | Hai người có thể tách hơn 3 block để tránh lây, rồi hội lại mà không mắc trong bùn. |
| Blazing Devil · 18 · Soul Sand Valley | Cổng sừng đôi lệch độ cao, nền đá nâng ở ngưỡng và gờ đá hướng dòng lava sang bên. | Trong Nether, thử lava cao hơn, ngang và thấp hơn cửa. Né ba nhánh lửa và phá hai vật liên kết. |
| Forsaken · 18 · Deep Dark | Phòng cộng hưởng chìm với hai lớp vòm đứt, lối đi khom có đèn thấp và lối thoát bên hông. | So sánh đứng, cúi và nấp sau tường. Người khom vẫn có thể trúng khi đang ở vùng đánh. |

## 5. Thứ tự thực hiện

Mỗi ô dưới đây là việc chưa hoàn thành. Tích sau khi có kết quả kèm commit, seed và bằng chứng phù hợp. Giữ trạng thái riêng cho từng sân nếu cả nhóm chưa đạt.

### A · Đo bản hiện tại trước khi chỉnh

- [ ] Chốt bộ datapack nền, thứ tự nạp, SHA-512 và phiên bản JAR. Stellarity 6.0.1 dùng ở đợt 12 khác mã datapack trong manifest. Hai RP đã khớp. Nếu thử lại bằng bộ tạm, ghi rõ để so sánh đúng cấu hình.
- [ ] Dựng hai thế giới thử cùng seed cho mỗi cấu hình. Giữ một bản đối chứng và một bản thử thay đổi. Sinh chunk mới độc lập ở cả hai, tránh tái sử dụng chunk đã có công trình.
- [ ] Khảo sát trước bốn vùng trong bảng ở mục 1. Ghi mặt cắt hai trục, chênh cao từng cổng, nền hở, nước, lava và lối thoát. Chụp ảnh từ ngoài, từ cửa tới tâm và từ tâm nhìn ra.
- [ ] Lưu vị trí, ảnh và số đo trước khi làm mẫu mới. Nếu lối vào đã dùng được, ưu tiên giữ lối đó. Nếu không có đường an toàn, xử lý kết nối với địa hình trước phần trang trí.

### B · Làm mẫu và so sánh

- [x] Dựng ba mẫu trong ZIP nội bộ, kiểm tra lối vào và so sánh khối trong vùng chiến đấu với bản gốc.
- [x] Cập nhật sơ đồ và tạo mặt cắt từ mẫu xuất ra. Ghi các giới hạn ở [nhật ký](Tien-do-ban-te-va-dia-hinh-V4.md).

- [ ] Hullbreaker · bậc chìm, cột gãy và lối lấy khí. So sánh cả hai độ sâu trên cùng thiết lập nhìn dưới nước.
- [ ] Blazing Devil · thử ngưỡng cửa chống dòng chảy, giữ đủ bốn cửa và thử lại cả ba sân ngầm.
- [ ] Void Worm · thử phần đuôi đảo nối nền tự nhiên. Kiểm tra đẩy lùi, ngã vực và đường quay về.
- [ ] Đối chiếu ảnh cũ và mới cùng vị trí, góc nhìn, thời gian, ánh sáng và mức hạt. Ghi rõ hạng mục tốt lên, lỗi mới và phần cần hoàn tác trước khi nhân rộng.

### C · Mở rộng theo môi trường sau khi mẫu đạt

- [x] Đầm lầy và rừng · Đã dựng Tam Tỷ, Blighted Marrow, Mimic, Royal Guard, Grimgar và Morbex. Kiểm tra nội bộ ở đợt 22.
- [ ] Thử sáu nơi trên Paper và Vanilla Client. So sánh bờ ao khi cập nhật nước, lá sau khi tải lại, lối đi sát mái, cờ và tầm nhìn khi né. Các mẫu được dựng trong lúc chờ kiểm tra nhóm đầu trong game.
- [x] Hang và Nether · Đã dựng Magnetron, Forsaken, Warped Mosco và Luxtructosaurus. Kiểm tra nội bộ ở đợt 23.
- [ ] Thử 16 cửa trên nền tự nhiên, đặc biệt khi có đá hoặc dung nham cao hơn ngưỡng. Kiểm tra lực hút ở ray, lối khom, đường bổ nhào và đường lui khi vành lửa khép.
- [x] Sườn núi và đồng trống · Đã dựng Redstone Golem, Fair Challenger, Mega Knight và The Immortal. Kiểm tra nội bộ ở đợt 24.
- [ ] Thử chân tường mỏ trên sườn dốc, đường vòng trên tuyết ở các hướng xoay còn thiếu, điểm đáp khi đứng sát tháp và cát sau tải lại. Đối chiếu khả năng nhìn thấy mìn, trụ và đèn hồi sinh khi giao chiến.
- [x] Công trình có trục chiến đấu đặc biệt · Shogun, Tremorzilla, Farseer.
- [ ] Cập nhật sơ đồ mặt bằng và danh sách vị trí cho bản mới. So sánh trước và sau trên cùng các seed. Nếu đổi quy tắc sinh, tìm lại vị trí thay vì áp tọa độ cũ.

### D · Thử chơi và quyết định phát hành

- [ ] Dùng bản sao thế giới cũ có bệ, chunk chưa khám phá và vùng giáp ranh. Không tạo marker trùng, giữ đường tìm bệ cũ, bản đồ mới dẫn đúng đền. Tải lại thế giới và kiểm tra lại.
- [ ] Thử mỗi bàn tế với một người và hai người ném cùng lúc. Thử chồng giống và khác nhau, ngắt kết nối, dỡ chunk ở tick 30 và sát tick 60, chặn điểm sinh rồi mở lại. Đếm vật phẩm dưới đất và trong túi. Khi thành công chỉ mất một món cho một lần gọi. Khi hủy không trừ, không khóa vật phẩm hay gọi trùng.
- [ ] Chơi đủ 20 trận và đối chiếu từng dòng [55 chiêu](Tien-do-55-chieu-boss-V4.md). Thử né ở tâm, sát mép, sau chỗ nấp, khi chuyển mục tiêu và khi có hai boss cùng loại. Quan sát cả cảnh báo nhịp sau trước 4 tick, ngắt chiêu, va chạm, hồi phục, chết và dọn thực thể.
- [ ] So sánh solo và tổ đội 2–5 người trên cùng cấu hình. Ghi TPS, MSPT trung vị và p95, số thực thể và lỗi log khi sân trống, đang chiến đấu và sau trận. Đo riêng lúc sinh chunk. So với bản đối chứng trước khi kết luận ảnh hưởng tới hiệu năng.
- [ ] Xác nhận đồng bộ datapack, RP hợp nhất và JAR trên Paper 26.3 với Vanilla Client 26.3. Giữ từng mục thiếu bằng chứng ở trạng thái mở. Chỉ chuyển sang `TESTED` sau khi chơi thật theo quy ước dự án.

## 6. Kiểm tra bằng Minecraft

| Mức | Có thể xác nhận | Giới hạn |
|---|---|---|
| ZIP nội bộ và Python | Khối sàn, trần, marker, mô hình, liên kết lệnh, vùng đánh và phân bố dự kiến. | Không chạy máy chủ. |
| Vanilla 26.3 GameTest với JDK 25 | Mã Minecraft thật xử lý mẫu, vật phẩm, chất lỏng, đòn và người chơi giả lập. Bộ Jigsaw xét điểm sinh và ghép mẫu. | Có ca ép chiêu chạy nhanh và dùng địa hình phẳng. Không đo được góc nhìn client hay tải Paper. |
| Paper 26.3 build 220 trong thế giới thử | Sinh chunk hoàn chỉnh, đọc log, kiểm tra plugin, lưu, khởi động lại và đo tải máy chủ. | Cần JAR và bộ gói tương ứng, môi trường thử đã được chủ máy chấp thuận EULA. Đo solo và tổ đội cần phiên chơi phù hợp. |
| Vanilla Client 26.3 kết nối Paper | Hình ảnh RP, âm thanh, độ mượt, góc nhìn, đường né và cảm giác chiến đấu. | Cần client hợp lệ đã đăng nhập và có thể điều khiển. Hai người giả lập không thay thế hai phiên chơi thật. |

**Lệnh đối chiếu.** Từ thư mục gốc với Python, Pillow và NumPy. Năm bộ kiểm tra bên dưới chạy được ngoại tuyến khi đã có môi trường dựng gói.

```bash
python tools/build_boss_v4.py --local
python tests/check_v4_sanctuaries.py --local
python tests/check_v4_distribution.py --local
python tests/check_boss_v4.py --local
python tests/check_skill_clips.py --local
python tests/check_v4_ai.py
```

Khi có JDK 25 trong PATH, truy cập nguồn tải và đủ gói ngoài, chạy theo [hướng dẫn V4](BOSS_V4.md). Thay đường dẫn ZIP nền bằng thư mục chỉ chứa các gói đang bật và cầu nối End.

```bash
python tools/prepare_boss_v4.py
python tests/check_v4_rituals.py
python tests/check_v4_rituals.py --fluids
python tests/check_v4_load.py --worldgen
python tests/check_v4_load.py /duong/dan/zip-nen
python tests/check_v4_load.py --worldgen /duong/dan/zip-nen
```

Các lệnh này chưa chạy một phiên chơi Paper. Khi thử Paper, dùng bản sao biệt lập, nạp đúng gói trước khi tạo thế giới, kiểm tra log và `/datapack list`. Đối chiếu vị trí dự kiến bằng `/locate structure` và quan sát chunk tự sinh trước khi đặt thủ công. Nếu lỗi, lưu log cùng ảnh và tách ca thử nhỏ nhất. Dừng máy thử rồi khôi phục bản sao thế giới và cả bộ gói cùng phiên bản. Gỡ datapack không xóa khối đã sinh.

## 7. Mẫu ghi kết quả cho từng khu vực

Sao chép khối dưới đây vào nhật ký khi bắt đầu một lần thử. Mỗi dòng cần phân biệt kết quả đo được và đề xuất tiếp theo.

```text
Tên khu vực / commit / cấu hình và mã gói / phiên bản Paper, Java, client
Seed / chiều không gian / chunk / góc xoay / tự sinh hay đặt mẫu / cũ hay mới
Cao độ sàn và nền ngoài / cửa đi được / chênh bậc lớn nhất / chất lỏng / đường về
Bệ hoặc marker trước và sau khi tải lại / lễ vật / số boss / số thực thể còn sót
Chiêu đã thử / solo hoặc tổ đội / TPS và MSPT / liên kết ảnh, video hoặc log
Kết quả đạt, lỗi hay chưa thử / cách tái hiện / việc tiếp theo
```

**Phạm vi lượt lập kế hoạch ban đầu tại `e1152cd`.** Đã kiểm tra ZIP nội bộ và dữ liệu CSV. Kết quả Vanilla GameTest được kế thừa từ nhật ký trước. Chưa có lần chạy mới trên Paper hoặc client. Chưa thay gameplay, mô hình, quy tắc sinh hay plugin.

- Đợt 5 · Shogun · Cổng torii mái cong cao 15 block, tường gỗ lệch, hai cây anh đào và vườn đá. Đã kiểm tra nội bộ. Chờ thử trực tiếp.

- Đợt 5 · Tremorzilla · Khải hoàn môn ba vòm, khán đài đổ thành dốc và hành lang bên. Đã kiểm tra nội bộ. Chờ thử trực tiếp.

- Đợt 5 · Farseer · Đài quan sát hai tầng, thấu kính tím, con ngươi sáng và bờ chắn đảo End. Đã kiểm tra nội bộ. Chờ thử trực tiếp.

## Đợt 5 · Hoàn thành 20/20 mẫu nội bộ

[Bốn góc nhìn từ NBT](dau-truong-dac-biet-V4.png) · Torii của Shogun, đài quan sát Farseer, cổng Tây và khán đài Đông của Tremorzilla. Dựng lại bằng `python tools/preview_v4_woodlands.py --monuments` sau khi build.

Đã kiểm tra 21 mảnh NBT theo bốn hướng và chạy đạt GameTest nghi lễ trên Vanilla 26.3. Còn phải kiểm tra ghép địa hình trong chunk mới và đánh thử trên Paper 26.3 với Vanilla Client. Công trình đã sinh giữ nguyên.
