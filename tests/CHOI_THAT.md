# Chuyến đi Survival kiểm thử Trip Monogatari V4

**Trạng thái ban đầu — chưa chạy.** Mục tiêu là phát hiện lỗi chỉ thấy khi chơi, nhất là lúc tải địa hình, tiến vào sân, tương tác, chết và quay lại. Dùng [hướng dẫn dựng Paper](README.md) và sao chép [phiếu ghi từng lượt](LUOT_CHOI.csv) trước khi bắt đầu. Chia nhiều buổi, đăng xuất ngay nơi dừng để buổi sau kiểm tra vị trí và đồ.

## Quy ước và đường đi

- Dùng thế giới mới, sinh công trình, Normal, Survival, không OP, không giữ đồ toàn cục. Cài đủ gói nền, Core cùng bản và RP hợp nhất. Ghi seed, commit, plugin, độ khó, simulation distance, tài khoản, GUI scale. Chụp F3 tại điểm xuất phát. Không dùng thế giới chính.
- **Tự tìm** là lượt chính. Dùng bản đồ, địa hình và chỉ dẫn trong game. **Biết tọa độ** là lượt phụ khi cần phủ đủ địa điểm. Người trực console dùng [danh sách lệnh tìm](TIM_DUONG.txt) từng dòng trong đúng chiều, chỉ đọc X/Z cho người chơi. Không bấm tọa độ trong chat. Nếu phải nhờ tọa độ, phần tìm đường tự nhiên vẫn để mở. Ghi cả thời gian tìm, đoạn lạc và thông tin còn thiếu.
- Đi bằng WASD, nhảy, cúi, chạy, bơi, thuyền, leo hoặc đặt khối tự kiếm. Đi qua cổng và dùng nút di chuyển do nhiệm vụ cung cấp. Không dùng TP quản trị, Creative, Spectator, bay tự do, lệnh cấp đồ, ép sát thương, tạo sân, chỉnh điểm, chỉ định thời gian hoặc giữ chunk. Thử nghiệm có hỗ trợ tách sang bản sao, ghi rõ, không cộng vào lượt chơi tay.
- Với mỗi đích, ghi X/Y/Z lúc đi và lúc đến. X tăng về đông, Z tăng về nam. Nếu đích dưới đất, đào cầu thang từ ngoài khu vực. Nếu trên cao, tìm lối lên trước khi bắc cầu. Nếu buộc phải phá công trình hay bắc cầu ngoài thiết kế, đánh dấu lỗi tiếp cận và chụp điểm kẹt trước khi đi tiếp.
- Trong từng chiều, ưu tiên đích gần nhất có thể đến với trang bị hiện tại. Dừng tại khoảng 96, 32, 12 và 4 khối tính từ **tâm thực tế** nếu đường cho phép. Quay video liên tục khi tiến gần, ghi ngay lúc mô hình, tên và thanh máu xuất hiện. Không coi tọa độ locate là chính xác tâm sân. Ghi vị trí thực khi vào đến nơi.
- Mỗi dòng phiếu dùng CHƯA CHẠY, ĐẠT, LỖI hoặc BỊ CHẶN. ĐẠT cần bằng chứng và đủ thao tác. Nếu thiếu vật phẩm, cấu trúc, tài khoản hoặc không vào được chiều, ghi nguyên nhân, tiếp tục nhánh độc lập. Lưu ảnh theo mã ca và số lượt, ví dụ B01-02-truoc.png. Khi có lỗi, ghi giờ để ghép với logs/latest.log. Giữ kết quả lần đầu khi thử lại.

## Buổi 1 · Từ điểm sinh đến căn cứ

| Mã | Việc cần làm | Dấu hiệu đạt |
|---|---|---|
| S01 | Tạo hồ sơ mới, vào bằng client 26.3. Chọn một trong 8 tộc, mở lại từ menu, đăng nhập lại | Chọn trực tiếp một lần, giữ tộc. Không có roll hoặc menu 9 hệ |
| S02 | Đọc hết 5 trang sổ, mở /trigger tm_dialog, rê chuột từng nút, thử GUI scale 2, 3 và 4 nếu máy hỗ trợ | Không mất dòng, nút dùng được, chữ Việt rõ, sách và túi không tím đen. Đăng nhập lại không nhân đồ |
| S03 | Đi bộ ít nhất 300 khối qua rừng, sông và sườn đồi. Chạy, bơi, ăn, uống, trú mưa, qua đêm rồi quay lại | Ghi thay đổi nhiệt và khát, HUD không đè máu hoặc thanh kỹ năng. Không tụt xuyên nền khi tải chunk |
| S04 | Đặt giường, ngủ, đóng rương mẫu, tạo giáp, khiên, cung, thức ăn, đuốc. Đánh quái thường và thử chặn đòn | Hồi sinh đúng điểm sau khi giường hợp lệ. Quái thường không phát thưởng boss |
| S05 | Câu cá tại hai vùng nước, nấu và ăn món mới rồi lặp món cũ, mở nhật ký, xem nhiệm vụ bằng L | Ghi cá, món và chương mở. Không nhận lặp thưởng lần đầu |
| S06 | Đặt và kích hoạt hai Waystone nếu đủ nguyên liệu. Đi bộ chiều đi, thử dịch chuyển bằng cơ chế game chiều về | Ghi phí, vị trí, tên và nền đáp. Thoát vào lại vẫn đúng điểm. Không dùng tuyến này để bỏ qua tiếp cận boss |

**Chuẩn bị trước khi rời căn cứ.** Mang giường dự phòng cho Overworld, xô nước, thuyền, thang, khối xây, cuốc, đồ ăn, nước uống và bản đồ. Quay lại bổ sung thuốc thở nước, kháng lửa và rơi chậm trước những vùng tương ứng. Không thử ngủ ở Nether hay End. Gửi đồ quý vào rương trước bài thử chết.

## Buổi 2 · Tìm cổng và đi qua bốn đền

1. **G01** Đi tìm người vẽ bản đồ ở đền cổ `ancient_spirit_shrine`. Nhìn từ bốn phía, nhấp vào thân và thử lại khi đang có bản đồ. Phải có một nhân vật và vùng tương tác đúng, không có tờ giấy lơ lửng, không mở nhầm giao dịch làng hoặc nhân bản bản đồ.
2. **G02** Thử cổng khi chưa đủ mảnh. Tìm và mở ba rương mới có bảng loot phù hợp ở đền rừng, kim tự tháp sa mạc, hầm quái, cổng hỏng, tàn tích dưới biển lớn, dinh thự, thư viện Stronghold hoặc thành phố cổ. Ghi nguồn mảnh I, II, III. Mở lại rương cũ không được tính thêm. Thử cổng lần nữa khi mới có hai mảnh.
3. **G03** Quay lại đền, mở bằng đủ ba mảnh. Kiểm tra mỗi mảnh trừ một, bước vào Linh Giới, đánh dấu điểm quay về, thử về rồi vào lại. Kiểm tra không trừ thêm, không kẹt trong đá hoặc rơi xuống vực.
4. **G04** Tìm `heart_of_spirits`, đánh dấu đường từ cổng đến bệ. Đứng gần bệ khi chưa có linh hồn, thử tương tác, không được tự liên kết.

### Hành trình trong Linh Giới

Trên seed tham khảo `1100994573130129320` từng ghi được các điểm sau bằng marker. Chỉ dùng làm mốc đối chiếu, thế giới đủ plugin có thể khác. Từ cổng đi tới đền gần nhất. Nếu bắt đầu ở Hỏa, đi về đông nam sang Thủy, rồi đông nam tới Phong, cuối cùng tây bắc lên Thổ. Chia chặng dài bằng trại và mốc đường. Không nhập tọa độ để dịch chuyển.

| Đền | Mốc về đền XYZ | Mốc đáp sân XYZ | Đường phải thử |
|---|---|---|---|
| Hỏa · ember_sanctum | -479.5 81 471.5 | -479.5 81 443.5 | Đi bắc qua cầu, kiểm tra rìa dung nham |
| Thủy · moonwell_sanctum | 458.5 78 713.5 | 458.5 78 741.5 | Đi nam, đi sát thác và bơi trở lại bờ |
| Phong · skyborne_monastery | 1488.5 108 1207.5 | 1488.5 108 1179.5 | Tìm đường lên đảo, đi bắc qua cầu, kiểm tra lan can và điểm rơi |
| Thổ · rootbound_citadel | 758.5 81 -620.5 | 786.5 81 -620.5 | Đi đông qua rễ cây, quan sát lá chắn tầm đầu |

**Tại mỗi đền** đi quanh từ bốn phía, đếm một tinh linh và một hộ vệ. Đi bộ qua cầu cả hai chiều trước khi thử nút đến hộ vệ và về đền. Kiểm tra nền dưới chân, hai khối trống, không mất máu do đáp. Nhận thử thách từ hội thoại. Đi đến từng mục tiêu và nhấp chuột phải trong tầm. Mỗi dòng A–E phải tự xác nhận chuyển chặng. Sau B, thoát vào lại, kiểm tra checkpoint. Thử sai một lần trước khi sửa, ghi rõ cơ chế phạt, không bỏ qua bằng lệnh.

| Mã | A | B | C | D | E |
|---|---|---|---|---|---|
| H · Hỏa | Vượt ba miệng nhiệt theo nhịp, dùng hốc an toàn tới lò | Phân biệt ba lõi thật và hai mồi nhử | Châm theo thứ tự Sưởi ấm → Rèn → Tái sinh | Thử quá áp, sau đó giữ 40–60 trong 12 giây | Dẫn lửa qua ba cửa gió về lò cuối |
| T · Thủy | Mở ba cửa theo dòng 1 → 2 → 3 | Xoay bốn gương cho tia hội tụ | Lấy ba lăng kính, dùng túi khí rồi đặt lên bệ | Giữ 40–60 trong 10 giây | Chạm lõi ba lần trong khoảng nước lặng, thử chạm sớm |
| P · Phong | Theo mây và chuông qua 1 → 3 → 2 | Nhảy bốn trụ đúng nhịp, thử trượt một lần để kiểm tra cứu rơi | Căn ba thấu kính | Đi tuyến ngắn có gió, dùng hồ sơ khác kiểm tra tuyến dài | Thử mắt trước khi neo, sau đó neo và lên đích không dùng cánh |
| D · Thổ | Gia cố bốn trụ theo thứ tự chịu lực | Nối sáu rễ | Lấy lại đối trọng giữa từng lần đặt lên bốn bệ | Chống ba đợt rung theo báo hiệu | Dùng hai lượt cho nền và cầu, kiểm tra nhánh kho riêng trên lượt khác |

**G05** Sau E của từng hệ, xác nhận 5/5, kiểm tra giao diện hộ vệ, quay về nói chuyện với tinh linh và nhận linh hồn. Nói chuyện lần nữa và đăng nhập lại, kiểm tra không nhận trùng. Phân biệt hoàn thành thử thách với đã liên kết.

**G06** Đi về trung tâm, thử sai bệ, sau đó đúng bệ. Đổi tay giữa nghi thức để thử hủy, thử lại và giữ linh hồn đúng tay 6 giây. Kiểm tra trừ đúng vật phẩm, hiện HUD, không sinh đồ kỹ năng ở hotbar. Đăng nhập lại, thử bệ hệ khác, không được tự ghi đè. Dùng bốn hồ sơ độc lập để kiểm tra bốn liên kết vì mỗi người chỉ gắn một hệ. Nếu chỉ có một người, để các hệ chưa liên kết ở trạng thái BỊ CHẶN.

## Buổi 3 · Kỹ năng, nghề, túi và tử vong

- **K01–K04** Mỗi hệ thử đủ ba ô trên bãi trống, cạnh tường rồi với quái. Đứng yên giữ Shift + F, giữ thêm A cho ô 2 hoặc D cho ô 3. Thử khi tay trống và đang cầm kiếm. Ghi hiệu ứng, mục tiêu, thời gian hồi thực tế. Bấm liên tục khi hồi, giữ chiêu cần vận, đổi hướng, rồi thử F không Shift. Không kích hoạt hai lần, không tráo kiếm khi thi triển, F thường vẫn đổi tay. Kiểm tra cả HUD gọn, ẩn, bật lại và bảng /trigger tm_skill_cfg.
- **N01–N05** Lần lượt Kiếm sĩ, Pháp sư, Cung thủ, Hộ vệ, Thích khách. Mở /trigger tm_class, kiểm tra ba cột và bốn bậc mỗi nghề. Thử mua vượt bậc, thiếu SP, mua lại, chọn hai chuyên tinh. Với từng nhánh hãy kiếm đủ SP, học từ bậc 1 đến 4, thử hiệu ứng, xem L, thoát vào lại, tẩy điểm rồi kiểm tra hoàn SP và xóa thành tựu cũ. Lặp đủ 15 nhánh. Không cộng SP bằng console.
- **I01** Nhặt cổ vật thật. Thử sáu ô đầu, cổ, nhẫn, đai, tay, chân. Mỗi ô thử đặt sai, Shift-click đúng, tháo, kéo đúng, đặt khi đã đầy, ấn số đổi đồ. Đóng túi rồi đo lại chỉ số, mở lại và đăng nhập lại, so số lượng. Túi, vật phẩm thường và đồ Stellarity không được gắn nhầm.
- **I02** Đeo phụ kiện, cất đồ mẫu trong ba lô, ghi số lượng, chụp F3. Để quái thường hạ gần giường. Khi hồi sinh đếm túi, mở kiểm tra sáu ô, đến mộ lấy đồ, về căn cứ rồi đăng nhập lại. Chỉ có một túi, một bản mỗi phụ kiện, không cộng chỉ số hai lần. Lặp với GravesX trên một bản sao riêng, thử cả lúc đang mở túi. Ghi riêng hành vi ba lô, linh hồn và sách.
- **I03** Mang nguyên liệu hợp lệ đến bàn rèn, thử thiếu một nguyên liệu rồi đủ bộ, thử nâng hạng I–III. Ghi công thức, số đồ trước và sau, thử lại với túi đồ đầy. Không mất nguyên liệu khi bị từ chối hoặc tạo bản sao khi mở lại.

## Buổi 4–6 · Săn boss qua ba chiều

**Lặp quy trình sau cho từng dòng B01–B20.** Nếu gộp nhiều lượt, ghi rõ đã thử hướng nào, không đánh dấu thay cho hướng chưa đi.

1. **Tiếp cận**. Chụp hành trang, thanh XP, SP và F3 trước khi vào. Đi từ ngoài vùng nhìn tới cửa chính theo các mốc khoảng cách ở đầu tài liệu. Với sân cố định, quan sát khi đi từ ngoài 12 khối tới gần tâm. Ghi cả boss xuất hiện sớm ở công trình khác. Với bàn tế làm thêm bước lễ vật dưới đây.
2. **Chờ không tấn công**. Dùng khiên, đứng ở chỗ có đường lui, không dùng giáp Gai, thú hoặc phép phản sát thương. Quan sát 60 giây. Ghi máu, vị trí và số mô hình, kiểm tra kẹt trần, cháy, ngạt, chìm hoặc rơi. Nếu boss tự chết, không nhặt đồ, quay video thêm 60 giây để đếm vòng lặp. So XP và đồ cả dưới đất lẫn trong túi. Dừng khai thác ngay khi thấy thưởng bất thường.
3. **Rời và quay lại**. Đi xa hơn cả tầm nhìn và simulation distance, thêm ít nhất hai chunk. Mọi người cùng rời, chờ 30 giây. Hỏi người quan sát xem chunk đã dỡ chưa. Nếu chưa xác nhận thì ghi rõ. Quay lại bằng đường khác. Lặp một lượt đăng xuất rồi vào lại. Boss đang sống phải giữ đúng trạng thái, không sinh đôi, không còn hitbox vô hình hoặc thanh máu ma.
4. **Giao chiến**. Đánh cận chiến vào thân, bắn cung từ xa, dùng kỹ năng. Kiểm tra đánh hụt ngoài thân. Dụ boss sát tường, né theo dấu báo dưới đất, thử sau vật chắn và quan sát các pha máu. Rút về rồi trở lại. Kết liễu bằng kiếm trực tiếp trong Survival. Ghi giờ, mã trận, máu cuối, lượng XP và từng món trước khi nhặt, sau nhặt và sau đăng nhập lại. Tách XP thành tựu lần đầu, XP nhóm và XP boss.
5. **Chờ hồi**. Giữ khu vực được tải. Quay lại ở phút 1, ngay trước 5 phút và sau 6.000 tick kể từ lúc hệ thống ghi nhận kết thúc. Server lag có thể cần hơn 5 phút. Trước hạn không có trận mới. Sau hạn sân thủ hộ phải có thể kích hoạt lại từ lối vào, bàn tế cần lễ mới. Ghi UID mới. Đi ra vào hai lần, không phát thêm phần thưởng cũ.
6. **Đồng đội**. Tối thiểu một sân và một bàn tế thử hai người cùng đến, một người chết và quay lại, hai người đánh gần cùng lúc. So phần thưởng từng người theo luật nhóm. Một người được chia đồ khác với một người nhận hai lần. Thử người ngoài đến giữa trận và hai người cùng dâng lễ. Chỉ phát sinh một trận mỗi điểm.

**Sáu bàn tế.** Tìm đúng vật phẩm theo bảng, không đổi tên đồ thường. Thử thả sai món bằng Q, nhặt lại. Thả đúng một lễ vật sát tâm bệ, lùi ra ngoài vùng sinh, ở trong 32 khối và quan sát khoảng 3 giây. Lượt riêng rời xa trong lúc niệm hoặc che vùng sinh bằng khối có thể tháo. Nếu bị chặn phải lấy lại được lễ. Lượt thành công trừ đúng một. Không bỏ lễ quý nằm dưới đất khi chờ hồi.

| Mã | Đích trong thế giới | Hướng tiếp cận và điểm cần quan sát |
|---|---|---|
| B01 | Mimic · Jungle | Đi bộ qua cửa kho bậc đá, lùi vào tán cây, quay lại giữa ban ngày xem có cháy |
| B02 | Royal Guard · Dark Forest | Vào đại sảnh, đánh trước và sau khiên, quan sát cờ và cột chắn |
| B03 | Mega Knight · Taiga | Vòng chân thành, lên cổng, dụ nhảy gần tường |
| B04 | Grimgar Bugbear · Old Growth Pine Taiga | Đi giữa lều và cây lớn, né chấn động dưới mái |
| B05 | Fair Challenger · Snowy Plains | Từ tuyết bước lên băng, kiểm tra trượt và đẩy khỏi vòng |
| B06 | Master Samurai · Cherry Grove | Đi qua torii, thử đỡ và né, chờ hết hoạt ảnh chết rồi kiểm tra thưởng |
| B07 | Redstone Golem · Stony Peaks | Leo từ sườn núi, đi vòng mạch điện, kiểm tra trụ và khe núi |
| B08 | The Immortal · Desert | Xuống lăng qua lối vào, thử quay ra, tìm cơ chế bảo vệ |
| B09 | Morbex Feared · Pale Garden | Tìm tháp và sao tám cánh, thử tiếp cận ngày và đêm |
| B10 | Blighted Marrow · Swamp | Chèo thuyền, lên bờ vào khung xương, kiểm tra nước sát chân |
| B11 | Magnetron · Dripstone Caves | Đi cầu thang xuống hang, né nhũ đá, thử lực hút sát nền đồng |
| B12 | Forsaken · Deep Dark | Cúi khi vào, sau đó đứng chạy, so phản ứng với tiếng động |
| B13 | Witch Sisters · đầm lầy | Chén Độc Tam Tỷ, bệ obsidian khóc. Đếm ba phù thủy, hạ từng con và ghi thưởng riêng |
| B14 | Tremorzilla · núi, savanna hoặc badlands | Lõi Hạt Nhân Sơ Khai, obsidian khóc. Đi qua hai cánh đấu trường, né tia và vòng nổ |
| B15 | Hullbreaker · biển sâu | Ngọc Trai Vực Thẳm, lăng trụ biển tối. Lặn từ thuyền, thử hai cột bọt và đường lên thở |
| B16 | Blazing Devil · Soul Sand Valley | Qua cổng Nether, đi dọc nền cát linh hồn tới cổng sừng, né rãnh lửa |
| B17 | Warped Mosco · Warped Forest | Túi Máu Warped, obsidian khóc. Tìm hang gần Y55, kiểm tra đường bay sát vòm |
| B18 | Luxtructosaurus · Nether Wastes hoặc Basalt Deltas | Hổ Phách Cổ Đại, đá đen mạ vàng. Tìm hang gần Y55, thử lối thoát bên dung nham |
| B19 | Farseer · End Highlands | Qua cổng End, ra đảo ngoài, theo thấu kính, né đòn quỹ đạo |
| B20 | Void Worm · End Highlands hoặc Midlands | Ấu Trùng Hư Không, obsidian khóc. Bắc cầu an toàn nếu cần, thử từ rìa vào tâm, quan sát thân qua mép vực |

**E01 trước B19.** Mở sổ Mắt Ender, đi kiếm đủ 16 loại theo gợi ý. Ghi nguồn và vật phẩm trùng. Kiểm tra tiến độ trước và sau đăng nhập. Tìm Stronghold, thử khi thiếu điều kiện, hoàn tất rồi vào End. Thử trận rồng, cổng ra đảo ngoài và đường về nhà. Nếu bị chặn, giữ nguyên trạng thái để điều tra. Không đi tắt bằng lệnh.

## Phiếu sự cố và đối chứng

Người quan sát có thể dùng console chỉ đọc, thay test bằng tên thật. Đọc UID khi boss còn sống, kiểm tra đúng tọa độ và loại khi nhiều boss ở gần.

```text
data get entity test Pos
data get entity test XpTotal
clear test * 0
execute at test run data get entity @n[tag=tm.dp_boss_core,distance=..64] Health
execute at test run scoreboard players get @n[tag=tm.dp_boss_core,distance=..64] tm.boss_uid
execute at test run scoreboard players get @n[tag=tm.v4.site,distance=..64] tm.sa_cd
execute at test if entity @e[tag=tm.dp_boss_core,distance=..64]
```

Giữ **số 0** trong lệnh đếm. Chụp cả hành trang vì tổng số không phân biệt loại. Khi mất dấu, lưu log trước và sau 30 giây, tìm dòng `Boss removed without reward`. Không có dòng này cũng chưa chứng minh đã hạ boss. Ghi rõ nếu chưa có UID hoặc không thấy thực thể gần nhất.

Mẫu báo lỗi cho mỗi lần xảy ra

- Mã ca, lượt, tài khoản, server, commit, seed, chiều, biome và XYZ.
- Đã đi từ đâu, hướng vào, có ai còn ở lại, đang cầm gì, hành động cuối, khoảng cách và giờ.
- Mong đợi, thực tế, số lần lặp trên tổng lượt. Đính kèm ảnh trước và sau, video, log đã che thông tin riêng.
- Ưu tiên xử lý ngay nếu nhân đồ, mất đồ, kẹt vĩnh viễn, hỏng thế giới hoặc crash. Thử lại cùng đường trên bản sao sau sửa, tiếp theo đổi hướng, sau cùng đổi seed.
- Kết thúc bằng đi bộ về căn cứ, đăng xuất, dừng Paper bằng stop, mở lại và kiểm tra tộc, nghề, linh hồn, túi, điểm hồi sinh và trạng thái sân. Tổng hợp số ĐẠT, LỖI, BỊ CHẶN và CHƯA CHẠY riêng cho từng loại lượt.
