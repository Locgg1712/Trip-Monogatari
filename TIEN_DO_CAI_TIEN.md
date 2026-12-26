# Trip Monogatari · Tiến độ cải tiến toàn dự án
[Hướng dẫn mở Legacy Launcher và dựng server Paper thử nội bộ](tests/README.md)

**Nhánh** `codex/live-qa-26-3` · **Mốc đối chiếu ban đầu** `e1152cd` · **Toàn dự án** `IMPLEMENTING`

Đọc bảng này để chọn việc tiếp theo và xem bằng chứng đã có. [STATUS.md](STATUS.md) giữ số liệu và quyết định cân bằng đã khóa. [Kiến trúc](.ai/DATAPACK_FIRST_ARCHITECTURE.md) và [ngoại lệ plugin](.ai/PLUGIN_EXCEPTION_REGISTER.md) quy định phần việc của datapack, RP và Java. Bản thử V4 dựng riêng, có khác biệt với các mốc V2/V3 còn ghi trong STATUS.

## Khảo sát Paper 26.3 tại 13923dc · TESTING

[Nhật ký client](tests/KET_QUA_CLIENT.md) · [26 địa điểm](tests/LUOT_CHOI.csv). Bản sao thế giới dùng loot thử và thiếu GravesX.

- G01–06 đã quan sát, gồm bốn hộ vệ. Tại Normal theo từng chiều, 15/20 sân có boss trên địa hình gốc. B04, B05, B12, B14 và B15 chỉ có boss sau khi dọn khối trên bản sao. Cần thử lại trên địa hình nguyên trạng.
- Spectator gọi riêng 20 chặng và đếm thực thể. Cần chơi từ hội thoại đến nhận và liên kết linh hồn, vào lại kiểm tra dữ liệu và thử hai người cùng sân. Ưu tiên Phong vì sàn thử cũ có Zephyra nhưng thiếu mốc sân.
- Đã đo hồi chiêu 12 ô bằng lệnh. Cần đo sát thương, thử phím thật từng hệ và so sánh năm nghề cùng cấp. Mở cây bằng L sau khi cấp nút chưa xác nhận được quá trình lên nghề.

**Đang ở đâu?** Đã duyệt kiến trúc **20/20 đấu trường** qua ảnh Minecraft Java 26.3 trên thế giới phẳng. Giữ nguyên thiết kế. Ưu tiên đối chiếu gói cài và thử chiến đấu trên Paper 26.3 với Vanilla Client.

![20 đấu trường trong Minecraft Java 26.3](boss_studio/20-dau-truong-F2.jpg)

[Tiến độ theo khu vực](boss_studio/Ke-hoach-cai-tien-dia-hinh-V4.md) · [Sơ đồ 20 khu vực](boss_studio/mat-bang-V4.png) · [Nhật ký kiểm tra](boss_studio/Tien-do-ban-te-va-dia-hinh-V4.md)

[Mặt cắt đợt 1](boss_studio/mat-cat-loi-vao-V4.png) · [Phối cảnh đợt 2](boss_studio/dam-lay-va-rung-V4.png) · [Mặt cắt đợt 3](boss_studio/hang-va-nether-V4.png) · [Phối cảnh đợt 4](boss_studio/suon-nui-va-dong-trong-V4.png)

## Tổng quan

| Mốc | Bằng chứng hiện có | Việc còn thiếu |
|---|---|---|
| Nội dung boss | 20 trận, 22 mô hình, 375 phần hiển thị, 32 vùng va chạm. Nhật ký Vanilla GameTest ghi nhận 55/55 mã chiêu và 84 mẫu đánh ở mốc `714a397`. | 0/20 trận có biên bản chơi trọn trận trên Paper 26.3 và Vanilla Client 26.3. |
| Địa hình | 6 bàn tế, 14 sân thủ hộ. 80 điểm Jigsaw hợp lệ từ 2 seed × 2 bộ địa hình × 20 khu vực ở bản trước. | 50/80 cặp công trình và hướng xoay có trong CSV. Vẫn cần sinh chunk thật và kiểm tra lại khi đổi mẫu. |
| Cải tiến cảnh quan | Đã duyệt 20 mẫu qua 27 ảnh F2. | Còn kiểm tra cách công trình ghép vào địa hình tự nhiên trong chunk mới. |
| Chất lượng toàn dự án | Các hệ thống bên dưới đã có mã hoặc tài liệu triển khai. Cột đầu ghi rõ nguồn. | Chưa có lần nghiệm thu toàn hành trình từ thế giới mới đến End trên bộ V4 đồng bộ. |

**Cách đọc.** `[x]` xác nhận đúng việc được mô tả. `[ ]` là việc chưa có đủ bằng chứng. Các mục ghi “theo hồ sơ” kế thừa kết quả của bản trước. Không quy đổi số dòng đã tích thành phần trăm hoàn thành game. Chỉ ghi `TESTED` sau khi thử trực tiếp trên Paper và Vanilla Client đúng phiên bản.

## Các hệ thống và tiêu chí cải tiến

Bảng theo thứ tự người chơi gặp hệ thống. Mỗi mã nối với một việc nghiệm thu ở phần lộ trình. Số liệu ngoài V4 dẫn theo [STATUS](STATUS.md), [bản đồ mã nguồn](.ai/CONTEXT_MAP.md) và [hồ sơ bàn giao](.ai/SESSION_HANDOFF.md). Cần chạy lại trên bộ phát hành dự kiến trước khi xác nhận.

| Mã · hệ thống | Phần đã có, nên giữ | Cải tiến tiếp theo và cách xác nhận |
|---|---|---|
| 01 · Nhập môn, nhiệm vụ | 4 tab, 92 mốc hiển thị, 10 chương theo A4. | Chơi bằng hồ sơ mới, ghi chỗ mất hướng từ lúc vào đến boss đầu. Kiểm tra thưởng, mở chương và vào lại không nhận trùng. |
| 02 · Sinh tồn và HUD | Khát, nhiệt độ và kỹ năng dùng chung ActionBar. | Thử thay biome, dưới nước, hồi chiêu và nguy hiểm cùng lúc. Cảnh báo quan trọng phải đọc được, không ghi đè liên tục. |
| 03 · Waystone, khám phá | 16 điểm, tương tác vật lý và hộp thoại theo G. | Kiểm tra điểm chưa mở, dịch chuyển khác chiều, điểm đáp bị chặn và hồi chiêu sau đăng nhập. |
| 04 · Nghề và kỹ năng | 5 nghề, 60 nút, 15 chuyên tinh bậc 4. | So sánh hai người khác nghề cùng cấp. Xác nhận điều kiện mở, lưu điểm, trang bị và hồi chiêu sau chết hoặc khởi động lại. |
| 05 · Bốn nguyên tố | Spirit Realm, bốn thử thách, 12 kỹ năng, liên kết linh hồn. | So sánh nhân vật mới và bản sao hồ sơ cũ. Kiểm tra chuyển đổi dữ liệu, quyền sở hữu, mở kỹ năng, dọn thực thể và thoát thử thách. |
| 06 · Hành trang và Curios | Ba lô 9–180 ô, 6 vị trí Curios, cầu nối Java cho giao diện. | Chuyển trang, kéo nhanh, thoát khi đang cầm đồ, chết và lấy lại mộ. Đối chiếu mã vật phẩm, số lượng, chỉ số trước và sau. |
| 07 · Rèn, trang bị, phù phép | Ba bộ Warden, Hell, Quartz, bàn rèn WHQ, 26 phù phép theo G. | Kiểm tra nâng cấp, nhánh loại trừ, nguyên liệu sai, đe và sửa đồ. Không mất dữ liệu tùy chỉnh hoặc nhân đôi vật phẩm. |
| 08 · Câu cá, nấu ăn, thu thập | Tide V2, các gói nông nghiệp, vật phẩm và công thức tùy chỉnh. | Rà nguồn nguyên liệu qua biome, thời điểm và công thức. Kiểm tra mô hình, mô tả, đầu ra và khả năng hoàn thành nhiệm vụ. |
| 09 · Sinh vật và môi trường | Biến thể mob, Quirky Wildlife, Ribbits, cơ chế ngủ ngoài phạm vi. | Đi qua ranh giới chunk nhiều lần. Kiểm tra mật độ, nhịp thức ngủ và số mô hình còn sót khi người chơi rời vùng. |
| 10 · Bàn tế, sân và thế giới | Mẫu NBT, bản đồ và marker, xử lý bệ cũ, thử dòng chảy và nghi thức ở bản trước. | Theo [kế hoạch 20 khu vực](boss_studio/Ke-hoach-cai-tien-dia-hinh-V4.md). Kiểm tra cửa ra, đường về, tải lại, ném đồng thời và bảo toàn lễ vật. |
| 11 · Boss, AI và kỹ năng | 55 clip, đổi mục tiêu trong nhóm, vật cản, cảnh báo nhiều nhịp, hitbox động. | Chơi từng trận theo [bảng chiêu](boss_studio/Tien-do-55-chieu-boss-V4.md). Đo lúc cảnh báo, trúng, né và ngắt chiêu ở góc nhìn người chơi. |
| 12 · Phần thưởng và tổ đội | 24 phần thưởng theo A5, hệ đóng góp, điều chỉnh solo, giảm thưởng lặp và nâng hạng. | Đối chiếu sát thương, chữa trị, chống đỡ, quyền nhận đồ và giới hạn 24 giờ qua lần khởi động lại. Xác nhận không phát thưởng hai lần. |
| 13 · Cổng End và Rồng | 16 loại mắt, yêu cầu 12 loại theo A1, mở rộng Rồng Stellarity. | Thử mắt trùng, kích hoạt cổng, vào End, giết và gọi lại Rồng. Kiểm tra chiến lợi phẩm và tương thích bản Stellarity đúng mã. |
| 14 · Hình ảnh, âm thanh, RP | Một RP không shader, mô hình 3D và âm thanh báo đòn. | Xem ở góc nhìn thứ nhất, thứ ba, GUI và dưới nước. Thử ít hạt, âm lượng thấp, chất lượng hiển thị và lỗi texture sau khi tải lại. |
| 15 · Wiki và hướng dẫn | Wiki Astro, tìm kiếm, ảnh dựng, kiểm tra nội dung và liên kết. | Đối chiếu thông số game với trang hướng dẫn, tách thông tin bản cũ. Chạy kiểm tra kiểu, kiểm thử, dựng trang và xác nhận bản đã triển khai. |
| 16 · Gói cài và dữ liệu | Có manifest, bộ dựng V4, kiểm tra ZIP và hai mô-đun Java. | Khóa mã băm, thứ tự nạp và phiên bản. Thử cài sạch, nâng cấp từ bản sao và phục hồi cả thế giới, SQLite, plugin, datapack và RP. |
| 17 · Hiệu năng và vận hành | Có bộ kiểm tra tự động và hướng dẫn máy chủ. | So cùng cấu hình khi chờ, sinh chunk và giao chiến. Đo TPS, MSPT p50/p95, bộ nhớ, thực thể và lỗi log lúc solo, 2–5 người và sau trận. |

## Lộ trình và tiến độ

### Đợt 1 · Mẫu và kiểm tra nội bộ · 6/6

- [x] Đối chiếu mốc Git, phạm vi 17 hệ thống và các kết quả trước đó. So với ZIP đối chứng trước khi chỉnh. Có thể dựng lại từ mốc Git ở đầu trang.
- [x] 10 · Hullbreaker — làm lối bơi có mốc sáng, bậc chìm và cột gãy. Giữ hai trục bọt.
- [x] 10 · Blazing Devil — nâng ngưỡng ngăn dòng chảy nông, giữ bốn lối vào.
- [x] 10 · Void Worm — tạo lối xuống từ đảo với chiếu nghỉ và viền báo vực.
- [x] 10, 11, 14 · Dựng lại, kiểm tra NBT, cập nhật sơ đồ và chạy hồi quy.
- [x] 16 · Chạy validator, lint 26.3 và hai bộ JUnit, ghi riêng lỗi và cảnh báo.

### Đợt 2 · Sáu mẫu đầm lầy và rừng · 5/5 nội bộ

- [x] 10 · Tam Tỷ và Blighted Marrow. Phân biệt đền trăng với bãi xương, đối chiếu đáy và bờ ao trên NBT.
- [x] 10 · Mimic và Royal Guard. Làm cửa kho chìm trong rễ cây và tường thành có hành lang.
- [x] 10 · Grimgar và Morbex. Dựng trại hai lều và tháp Pale Garden.
- [x] 10, 14 · So với bản `a46bef0`, kiểm tra vùng chiến đấu, lối ra, mẫu và hình minh họa.
- [x] 16 · Dựng gói nội bộ và kiểm tra hồi quy.

### Đợt 3 · Hang động và Nether · 4/4 nội bộ

- [x] 10 · Magnetron và Forsaken. Dựng đường ray hầm mỏ, vòm cộng hưởng và lối đi khom riêng.
- [x] 10 · Warped Mosco và Luxtructosaurus. Dời tán nấm, xương ra ngoài vòng chiến đấu, phân biệt cửa và đường rút.
- [x] 10 · Soát 16 ngưỡng cửa, chiều cao, tường, trần và khoảng trống trong ZIP.
- [x] 14, 16 · Dựng hình cắt, chạy kiểm tra hồi quy và ghi lại các mục cần thử trong game.

### Đợt 4 · Sườn núi và đồng trống · 4/4 nội bộ

- [x] 10 · Redstone Golem. Làm mỏ bậc thang, giàn nâng, móng đỡ và lối men sườn.
- [x] 10 · Fair Challenger. Tạo khán đài băng lưỡi liềm, bờ tuyết và đường vòng.
- [x] 10 · Mega Knight và The Immortal. Dựng thành có tháp lệch, bãi tập, hàng thông và lăng bán vùi có đường rước.
- [x] 10, 14, 16 · So với `ac77c06`, kiểm tra vòng chiến đấu, đường đi, độ ổn định của khối, dựng ảnh và chạy hồi quy.

### Đợt 5 · Ba sân đặc biệt

[Bốn góc nhìn từ NBT](boss_studio/dau-truong-dac-biet-V4.png) · Shogun, Farseer và hai phía đấu trường Tremorzilla.

- [x] 10 · Sân có trục chiến đấu riêng · 3/3 nội bộ. Đã dựng đủ ba sân đợt 5.

- [x] 10, 14 · Duyệt kiến trúc 20/20 sân trên thế giới phẳng TripTour27, seed 0. Chụp 20 ảnh toàn cảnh và 7 ảnh bổ sung có hiệu ứng nhìn đêm. Bản đồ chỉ nạp cấu trúc, chưa thử chiến đấu hoặc sinh địa hình tự nhiên.
- [x] 10, 11 · Vanilla GameTest 26.3 tại `714a397` đạt phần nghi lễ và sân thủ hộ, ghi nhận 22 mô hình, 55 mã chiêu và 84 mẫu va chạm.

### Đợt 6 · Nguyên tố và nghề · TESTING

- [x] 04–05 · [GameTest Vanilla 26.3](tests/CheckV4Rituals.java) dùng một người chơi mô phỏng vượt 20/20 chặng của bốn hệ. Đã tách điểm lưu theo hệ và chủ tương tác, sửa thứ tự Gió, trụ Đất, nhịp Nước và lỗ thoát nhiệt Lửa. Đổi hệ rồi quay lại vẫn giữ chặng.
- [x] 05 · Thử túi đầy rồi dọn chỗ và nhận lại. Gọi đường nhận cũ hai lần mỗi hệ vẫn chỉ có tổng cộng bốn linh hồn. Đã thử thêm liên kết tại bệ trong Vanilla.
- [x] 04 · [Cây nghề](wiki/src/content/mechanics/mechanic-5-classes.md) từ 45 lên 60 nút. Cả 15 nhánh đã thử điều kiện mở, mua lặp, khóa chuyên tinh thứ hai và hoàn điểm. Mỗi nhánh tối đa 9/15 điểm. Wiki dựng được 200 trang.
- [x] 05 · Vanilla 26.3 chạy đủ bốn nghi thức, gồm đổi vật phẩm giữa chừng, túi đầy, thử lại, cấp lại khi giữ ấn tay phụ và gọi đủ 12 chiêu. Xác nhận từng thời gian hồi và chặn dùng lại ngay. Plugin Paper kiểm tra chỗ trống trước khi liên kết và kiểm đếm ấn thực nhận. Core build và JUnit đạt.
- [ ] 04–05 · Thử hai người cùng sân, nhịp thật, liên kết SQLite khi vào lại và cân bằng sát thương trên Paper. GameTest dịch chuyển tới từng điểm và chủ động chạy nhịp.
- [x] 16 · Đối chiếu SHA-512 và đọc ZIP của 29 datapack, 2 RP ngoài. Ghim datapack Stellarity 6.0.1 theo bản Modrinth oNpN3EJL. RP có mã riêng. Kiểm tra tệp không đồng nghĩa bật đồng thời được mọi gói.

### Đợt 7 · Nhật ký và hiệu ứng · TESTING

- [x] 01 · Kiểm tra cây cha của 92 mốc theo 4 tab (26 hành trình, 25 săn boss, 23 trang bị, 18 Mắt Ender). GameTest Vanilla 26.3 cấp từng mốc bằng lệnh rồi thử cấp lặp. Đạt giới hạn 15 điểm nghề khi kiểm tra tiến trình boss.
- [x] 01, 12 · 16 Mắt Ender tăng bộ đếm từng mắt. Mốc 6 không đánh dấu đã nhận bản đồ khi túi đầy, dọn túi rồi xin hai lần chỉ nhận một bản. Mốc 12 mở đúng ngưỡng. Thế giới phẳng bỏ bước tìm tọa độ Stronghold trong bảng loot thử.
- [x] 05 · Sửa lỗi đọc block_state của hiệu ứng đá 26.3. Kiểm tra thực thể hiển thị và dọn tường tạm khi hết hạn. GameTest sẽ dừng nếu nhật ký còn lỗi giải mã dữ liệu.
- [ ] 01 · Chơi đủ 10 chương bằng hành động thật, đối chiếu bản đồ với Stronghold và xác nhận nhận thưởng sau khi đăng nhập lại. Cấp bằng lệnh chưa kiểm tra điều kiện chơi tự nhiên.

### Đợt 8 · Thưởng tổ đội và máy chủ thử · TESTING

- [x] 12 · Bộ đếm xét người kết liễu và người đạt ngưỡng đóng góp, loại Creative và Spectator. SQLite ghi cả nhóm trong một câu lệnh. Datapack trả EXP cho người đủ điều kiện ngoài người kết liễu. GameTest xác nhận ba hàm trả 300, 150 và 75 EXP và loại Spectator.
- [x] 12 · Core JUnit 65/65. Ba ca SQLite kiểm tra phân bậc lượt 1–2, 3–4 và 5 trở đi, ngay trước và đúng 24 giờ từ lần đầu, mở lại tệp, tách người và boss, ghi đồng thời và hoàn tác cả nhóm khi ghi lỗi. Đồng hồ được mô phỏng.
- [x] 16 · Paper 26.3 build 220, Java 25, seed 0. Nạp Core 1.0.0 cùng 30 ZIP (28 gói ngoài, cầu nối End, lõi Trip), 3.499 thành tựu. DnT Stronghold tắt để dùng Stellarity 6.0.1. Sau khởi động lại, điểm lưu thử tm.cp_water vẫn bằng 3. Đã xóa điểm thử.
- [x] 16 · Vanilla Client 26.3 đã kết nối vào Paper ở chế độ offline nội bộ sau khi đưa tài khoản thử vào whitelist. Xác nhận vào Overworld và được cấp tm.pid. Cloud báo lỗi kết nối dịch vụ Mojang và kiểm tra phiên bản Paper. Không đưa cấu hình offline lên máy chủ công khai.
- [ ] 12 · Thử trận nhiều người trên Paper, chi phí chờ SQLite khi hạ boss, rớt mạng, quyền nhặt đồ và tỉ lệ Trophy. Mức giảm EXP trên chỉ áp dụng cho thưởng đóng góp.

### Đối chiếu trong game trước khi phát hành

- [ ] 16 · Kiểm tra thực địa End và địa hình tự nhiên trên Paper sau khi nạp các gói. Thử nâng cấp từ bản sao thế giới cũ.
- [ ] 10 · Chạy lại bộ sinh địa hình Jigsaw với mẫu mới và bổ sung các hướng xoay thiếu. Sinh chunk Paper với seed 0, 263 và seed bổ sung, đối chiếu đường đi thực tế.
- [ ] 10, 14 · So ảnh cùng góc cho 20 mẫu trên nền tự nhiên. Kiểm tra cửa, độ dốc, chất lỏng, tán lá và tín hiệu báo chiêu.
- [ ] 06, 10, 12 · Kiểm tra rủi ro mất hoặc nhân đồ, nghi thức bị ngắt, tải lại chunk và nhận thưởng tổ đội.

### Chơi xuyên suốt và phát hành

- [ ] 01–05 · Tạo nhân vật, đi qua các chương, thử nghề, nguyên tố, sinh tồn và di chuyển.
- [ ] 07–09 · Chế tạo, rèn, phù phép, kiếm nguyên liệu, câu cá và gặp sinh vật.
- [ ] 11–14 · Chơi 20 trận, đối chiếu 55 chiêu, thu thập mắt, mở End và thử Rồng.
- [ ] 15 · Đồng bộ wiki, hướng dẫn cài đặt, ảnh minh họa và ghi chú thay đổi.
- [ ] 16–17 · Kiểm tra tải, phục hồi bản sao và quyết định phát hành dựa trên kết quả thực tế.

## Kết quả kiểm tra đợt 4

![Bốn sân trên sườn núi, đồng tuyết, rừng taiga và sa mạc](boss_studio/suon-nui-va-dong-trong-V4.png)

So với `ac77c06`, chỉ bốn mẫu NBT thay đổi trong datapack nội bộ. Cả 16 lối vào đều rộng 5 khối và thoáng ít nhất 6 khối. Giữ nguyên tất cả các ô trong vòng chiến đấu, tọa độ marker và quy tắc sinh. Đường vòng ở mỏ và khán đài băng có khoảng trống trên đầu ít nhất 3 khối. Cả 139 khối cát ở lăng đều có sa thạch đỡ.

Năm bộ kiểm tra V4 và validator đạt. Lint 26.3 có 0 lỗi và 13 cảnh báo cũ. Ảnh minh họa dựng từ ZIP. Chưa có kết quả trên thế giới thật do thiếu máy chủ và yêu cầu tải danh sách phiên bản Mojang trả HTTP 403. Xem [nhật ký đợt 24](boss_studio/Tien-do-ban-te-va-dia-hinh-V4.md).

## Kết quả kiểm tra đợt 3

![Mặt cắt bốn hang, đã ẩn trần và một phần vách](boss_studio/hang-va-nether-V4.png)

So với `3925089`, datapack nội bộ chỉ đổi bốn NBT. Cả 16 cửa có ngưỡng rộng 5 khối, cao 1 khối, phía trên còn trống ít nhất 6 khối. Giữ nguyên kích thước, marker, sàn trong vòng chiến đấu và cấu hình sinh. Dời 15 khối tán nấm và 4 khối xương khỏi khoảng bay, nối các bậc trần từ mặt trên. Ảnh dùng màu minh họa, chưa ghép vào thế giới.

Năm bộ kiểm tra V4 và validator đạt. Lint 26.3 có 0 lỗi, 13 cảnh báo cũ. Đã kiểm tra cú pháp Java và dựng hai gói GameTest. Chưa chạy GameTest hoặc chơi thử do thiếu bộ máy chủ 26.3. Cần thử dòng chảy, đường rút và góc nhìn trong chunk thật theo [nhật ký đợt 23](boss_studio/Tien-do-ban-te-va-dia-hinh-V4.md).

## Kết quả kiểm tra đợt 2

![Phối cảnh khối của sáu mẫu đầm lầy và rừng](boss_studio/dam-lay-va-rung-V4.png)

Đối chiếu với ZIP nội bộ ở `a46bef0`, chỉ 6 tệp NBT thay đổi. Sáu hình nền và sáu vùng đi lại ở tầm người chơi đều khác nhau. Cả 24 lối tiếp cận đều rộng 5 block và cao thoáng ít nhất 4 block trong mẫu. Số khối thay đổi trong các vòng chiến đấu bằng 0. Marker, độ cao và quy tắc phân bố giữ nguyên.

Năm bộ kiểm tra V4 và validator đạt. Lint ZIP 26.3 có 0 lỗi và 13 cảnh báo cũ. Ảnh dựng từ NBT dùng màu minh họa. Chưa có kết quả sinh chunk, nhìn trên client hoặc thử trận mới. Xem [nhật ký địa hình đợt 22](boss_studio/Tien-do-ban-te-va-dia-hinh-V4.md).

## Kết quả kiểm tra đợt 1

| Bằng chứng tại bản thử | Kết quả | Cần lưu ý |
|---|---|---|
| [Validator nguồn](tests/validate.py) | Đạt, 187 vật phẩm, 20 bảng rơi đồ boss, 5 nghề, 12 kỹ năng nguyên tố, HUD và tài nguyên. | Kiểm tra cấu trúc và cấu hình. Còn phải thử luồng trên máy chủ. |
| Lint ZIP nội bộ 26.3 | 0 lỗi, 13 cảnh báo cũ. | 12 cảnh báo về armor stand ở cổng End, 1 về sách hướng dẫn chỉ nhận một lần. Xác nhận chủ đích trước khi sửa. |
| JUnit với Java 25 và Gradle 9.9.3 | Core 62/62, TestSuite 25/25. Không bỏ qua ca nào. | Không bao gồm hai chương trình GameTest độc lập của Minecraft. |
| [Địa hình](tests/check_v4_sanctuaries.py), [phân bố](tests/check_v4_distribution.py), [boss](tests/check_boss_v4.py), [clip](tests/check_skill_clips.py), [AI](tests/check_v4_ai.py) | 5/5 bộ đạt trên ZIP nội bộ và mã V4, 64 seed mô phỏng trước lọc biome. Thêm 7/7 ca kiểm tra công cụ tải bằng dữ liệu giả lập. | So với ZIP cũ chỉ khác ba NBT và cấu hình Jigsaw Void Worm. Không có thay đổi khối trong ba vòng chiến đấu. |
| [GameTest chất lỏng](tests/CheckV4Fluids.java) và [nghi thức](tests/CheckV4Rituals.java) | Đã kiểm tra cú pháp Java và dựng được hai ZIP thử. | Chưa biên dịch với thư viện Minecraft hoặc chạy thử bản mới. Máy của đợt này thiếu JAR. Hai nguồn Mojang và Paper trả HTTP 403. |

Xem [lệnh tái kiểm tra và hướng dẫn cài](boss_studio/BOSS_V4.md). Lần tiếp theo cần ghi rõ mã gói, seed, vị trí và log. Đối chiếu lại bộ gói ngoài trước khi so sánh hai kết quả.

## Nhật ký và quy tắc cập nhật

Mỗi lượt ghi mã hệ thống, phạm vi thay đổi, bằng chứng, phần chưa thử và việc tiếp theo. Mục lỗi phải có cách tái hiện. Khi đẩy Git, lưu cả thay đổi lẫn tiến độ trên cùng nhánh. Không lưu dữ liệu người chơi hoặc khóa truy cập vào repo.

| Mốc | Phạm vi | Kết quả | Việc tiếp theo |
|---|---|---|---|
| Ảnh F2 trên wiki | 14, 15 | Đã thay ảnh minh họa trên 20 trang boss bằng 27 ảnh chụp trong TripTour27. Ghi rõ 7 góc nhìn đêm. | Kiểm tra bản triển khai và bổ sung ảnh địa hình tự nhiên khi thử Paper. |
| Duyệt kiến trúc · `714a397` | 10, 11, 14 | Minecraft Java 26.3, Spectator, Vulkan phần mềm. Người dùng duyệt 20 sân. GameTest chạy riêng. | Kiểm tra gói Stellarity, sinh chunk trên Paper và chơi đủ trận. |
| Đợt 5 · Farseer | 10, 14 | Đài quan sát hai tầng, thấu kính tím, con ngươi sáng và bờ chắn đảo End. Đạt kiểm tra NBT và validator nguồn. | Thử đường né trên Paper. |
| Đợt 5 · Tremorzilla | 10, 14 | Khải hoàn môn ba vòm, khán đài đổ thành dốc và hành lang bên. Đạt kiểm tra NBT và validator nguồn. | Thử đường né trên Paper. |
| Đợt 5 · Shogun | 10, 14 | Cổng torii mái cong cao 15 block, tường gỗ lệch, hai cây anh đào và vườn đá. Đạt kiểm tra NBT và validator nguồn. | Thử đường né trên Paper. |
| Đợt 4 sau `ac77c06` | 10, 14, 16 | Dựng bốn sân ngoài trời, kiểm tra lối vào, đường vòng, cát, tán cây và khoảng trống. | Thử ghép nền thật, tiếp tục Shogun, Tremorzilla và Farseer. |
| Đợt 3 sau `3925089` | 10, 14, 16 | Dựng 4 hang, kiểm tra 16 cửa, trần và khoảng bay. Thêm ca GameTest chất lỏng. | Thử trong game và chuyển sang nhóm núi, đồng trống. |
| Đợt 2 sau `a46bef0` | 10, 14, 16 | Dựng 6 mẫu rừng và đầm lầy, kiểm tra bờ nước, khối rời và đường đi. | Thử địa hình thật, chuẩn bị nhóm hang và Nether. |
| Đợt 1 sau `e1152cd` | 10, 11, 14, 16 | Lập bảng tổng và hoàn thành ba mẫu cùng kiểm tra nội bộ. | Chạy thử chất lỏng, Jigsaw, nghi thức và khảo sát Paper trước khi nhân rộng. |
| `e1152cd` | 10, 11 | Đã lập kế hoạch chi tiết 20 khu vực dựa trên mẫu và bảng Jigsaw. | Dựng ba mẫu thử, giữ nguyên cơ chế sát thương. |

## Hợp nhất model boss trên main sau c3e1b5e

- [x] Thay 22 nguồn cũ bằng bản V4, bỏ 67 bản trung gian và sửa các đường dẫn dựng model.
- [x] So sánh toàn bộ nội dung hai gói thử, kiểm tra 22 model và 55 chiêu, đóng gói bản tải xuống.

Đã gộp V4 vào main ở `c3e1b5e`. Giữ [22 model V4](models/bosses) có texture và clip, bỏ 67 bản trung gian, giảm 19,04 MiB dữ liệu model trong thư mục làm việc. Không đổi model linh thú và động vật. Hai ZIP nội bộ có 5.394 và 3.221 mục, nội dung từng mục khớp trước và sau khi dọn. Tám bộ kiểm tra và validator đạt. Chưa chơi thử lại trên Paper.

## Thử lại HUD và linh thể sau a16ab09

- [x] Đưa texture tám linh thể và hộ vệ vào atlas item, đối chiếu gói xuất.
- [x] Phân biệt hoàn thành 5 chặng với liên kết thành công. Kiểm tra ba ô trước và sau nghi thức cho cả bốn hệ.
- [x] Chạy GameTest và xác minh hiển thị trên client riêng.

- [x] Minecraft 26.3 trên Paper 220 localhost, hồ sơ offline test, có dùng lệnh đặt mốc 5/5 và gọi finish_air với hồn Phong. Zephyra đúng màu, ba ô chờ và chữ Việt đọc được sau khi tách phông. Sau liên kết có ba biểu tượng. Chuột phải Phong Ấn III hiện đếm ngược 0:14, 0:07 rồi sáng lại. Máy thử dùng bảng loot trống cho các phụ thuộc thế giới còn thiếu.
- [x] GameTest 26.3 kiểm tra bốn thử thách, nghi thức, ba ô mỗi hệ và 12 chiêu. Kiểm tra gói đạt 8 model, 76 bộ phận. validate.py đạt 0 lỗi, 0 cảnh báo.
- [x] GameTest dòng chảy đạt sau khi cập nhật API đồng phủ sáp và chặn các ngả thoát phụ của nguồn đối chứng.
- [ ] Chơi thủ công trọn tuyến từng hệ trên bộ máy chủ đầy đủ.

## Thanh kỹ năng không dùng vật phẩm
- [x] Bỏ cấp ấn và yêu cầu ô trống khi liên kết. Dọn đúng ấn cũ.
- [x] Điều khiển ba ô HUD bằng phím và bảng kỹ năng.
- [x] Thử bốn hệ bằng GameTest và kiểm tra client riêng.

**Cách dùng.** Nhấn và nhả phím cúi, rồi nhấn lại trong nửa giây. Mặc định Shift hai lần dùng ô 1. Giữ A hoặc D lúc nhấn lần hai để dùng ô 2 hoặc 3. Giữ lần nhấn cuối cho chiêu cần vận sức. Mở `/trigger tm_skill_cfg` để dùng từng ô, tắt Shift kép hoặc đổi kiểu HUD. Thanh trên hiển thị trạng thái, các nút bấm nằm trong bảng.

- Nghi thức không cần hai ô trống. Người đã liên kết được dọn một lần 12 loại ấn và Focus cũ trong hành trang theo mã vật phẩm. Vật phẩm thường được giữ nguyên.
- GameTest 26.3 đã kiểm tra thao tác nhấn, giữ, nhả và nhấn lại cho 12 chiêu, chặn dùng lại khi hồi, cả 20 chặng, liên kết khi đầy túi và 15 chuyên môn.
- Paper 220 và client 26.3 trên sân thử nội bộ. Dùng lệnh chuyển hệ và hoàn tất liên kết, sau đó dùng phím thật với tay trống cho Hỏa 1, Thủy 2, Thổ 3 và Phong 3. Bấm “Dùng ô 2” trong bảng để lướt Phong. Chưa chơi thủ công toàn bộ 20 chặng trong thế giới đầy đủ.

## Kiểm tra nhanh sau f5e45bc
- [x] Kiểm tra gói, boss, địa hình, tiến trình, kỹ năng và dòng chảy.
- [x] Đối chiếu bốn hộ vệ trên Paper và đường dẫn thử thách.

- Cả 8 lượt đạt trên bản V4 hợp nhất. Đã chạy validate, check_spirit_models, check_v4_dependencies, check_v4_ai, check_boss_v4, check_v4_sanctuaries và check_v4_rituals ở hai chế độ mặc định và --fluids. GameTest kiểm tra 20 chặng, 4 hồn, 12 chiêu, 15 chuyên môn, nhật ký và chia EXP nhóm.
- Paper 220 và client 26.3 trên sân phẳng riêng. Gọi goto_sentinel hai lần mỗi hệ bằng lệnh, đếm đúng một tương tác mỗi hệ và bốn gốc model. Chuột phải mở đúng bảng năm chặng của Ignis Warden, Tideborn Warden, Gale Sentinel và Rootwarden. Đã dọn sân phụ và trả nhân vật về vị trí ban đầu.
- [x] Rút gọn nhãn nút bắt đầu, gợi ý và làm lại bị cắt ở cửa sổ 1180×812, GUI 2.
- [x] Đã sửa thiếu tham chiếu `particle` trên `42` model 3D trong `resourcepack/` (`32` mắt Ender + `10` vũ khí/khiên/relic) và `6` model bàn tế trong `tools/v4_terrain.py`, kèm guard chống tái phát ở `tests/validate.py` & `tests/check_boss_v4.py` (`0` model thiếu `particle`). *(Chờ xác nhận log sạch lại khi mở client thật.)*
- [ ] Thử trên địa hình tự nhiên với đủ plugin. Bốn hàm goto_sentinel đặt hộ vệ mới cách 16 khối theo trục X, cùng độ cao, không kiểm tra nền hoặc khoảng trống. Chưa xác nhận lỗi kẹt thực tế.

## Chữ thông báo nhỏ hơn
- [x] Giảm cỡ chữ thông báo V4 và rút gọn nút hội thoại hộ vệ.
- [x] Kiểm tra hiển thị tiếng Việt và hồi quy.

- Bản dựng V4 dùng phông notice với chữ Latin 8 → 6 px và chữ có dấu 12 → 9 px, dùng lại atlas Minecraft 26.3. Gói xuất áp dụng cho 895 lệnh tellraw, 84 actionbar tạm thời, 62 tiêu đề và 62 phụ đề. Giữ nguyên HUD thường trực và phông biểu tượng.
- Client 26.3 đã hiển thị bản thử “Hoàn tất 5/5” và “Về gặp Zephyra nhận hồn”. Kiểm tra hộp thoại Phong trực tiếp từ JSON trong ZIP vì phiên đang kết nối vẫn dùng nhãn cũ sau reload. Khi cập nhật cần thay cả hai gói, khởi động lại máy chủ và kết nối lại.

## Đo điểm sinh tinh linh và hộ vệ
- [x] Kiểm tra điểm neo, địa hình và vị trí dịch chuyển hai chiều trong Linh Giới.

Paper 26.3 build 220, seed `1100994573130129320`, dimension `trip_monogatari:spirit_realm`, generate-structures=true. Dùng máy thử riêng có bảng loot trống cho phụ thuộc ngoại vi. Tìm công trình bằng locate, tải chunk và gọi init_anchor trên marker tự sinh. Đo bằng marker thay người chơi, không đo sát thương. Mỗi lượt bắt đầu ở sàn cách tâm 3 khối theo một trong bốn hướng, gọi goto_sentinel khi không còn interaction hộ vệ cũ. Đọc khối từ region đã lưu.

| Hệ | Tâm tinh linh XYZ | Hộ vệ XYZ khi đi từ phía tây | Kết quả bốn hướng |
|---|---|---|---|
| Hỏa | -486.5 82 471.5 | -473.5 81 471.5 | 4/4 điểm đáp có nền basalt |
| Thủy | 471.5 78 713.5 | 484.5 77 713.5 | 4/4 điểm đáp có nền. Đi từ đông thì chân hộ vệ nằm trong moss_block |
| Phong | 1481.5 108 1207.5 | 1494.5 107 1207.5 | 4/4 điểm đáp ngoài đảo. Tây, đông, bắc, nam lần lượt cao hơn bề mặt 13, 16, 17, 17 khối |
| Thổ | 761.5 82 -630.5 | 774.5 81 -630.5 | 4/4 thiếu nền ngay dưới chân, cách đất 1 khối. Từ đông có lá vân sam ở tầm đầu tại 777 82 -631 |

Bốn tâm có bệ và khoảng trống 3×3×5. Chiều về thử từ vị trí hộ vệ của lượt tiếp cận phía tây theo kịch bản trên, cả bốn về đúng đền, cao hơn sàn một khối. Hộ vệ được đặt theo người chơi +16 X và điểm đáp -3 X so với hộ vệ. Nên neo cả hai vào công trình, kiểm tra nền và khoảng trống trước khi dịch chuyển. Riêng Phong cần bệ trên đảo. Chưa sửa logic sinh.

## Sân hộ vệ cố định
- [x] Xây bốn sân và cầu liền với đền, đánh dấu vị trí hộ vệ.
- [x] Kiểm tra nền, khoảng trống, đường về và chuyển chặng. Chặn dịch chuyển nguy hiểm ở đền cũ.
- [x] Thử xoay mẫu, chạy GameTest và kiểm tra lại seed đã phát hiện lỗi.

Mỗi sân cách đền 28 khối theo hướng xoay công trình. Hỏa có vành dung nham, Thủy có hồ và thác, Phong có đảo nổi, Thổ có rễ và tinh thể. Đền đã sinh trước bản này thiếu neo sân. Cần tìm đền ở vùng mới, game sẽ chặn dịch chuyển nếu thiếu neo hoặc bệ không an toàn.

Paper 26.3, seed `1100994573130129320`, thế giới thử riêng sinh tự nhiên, có gói bảng loot tạm cho phụ thuộc ngoài. Dùng marker chạy hàm đi và về từ bốn phía ở mỗi đền, đủ 16/16 lượt khứ hồi, chỉ có 4 hộ vệ. Bệ Phong thiếu nền hoặc bị chắn trên đầu đều chặn chiều đi.

| Hệ | Điểm đáp sân XYZ | Điểm về đền XYZ |
|---|---|---|
| Hỏa | -479.5 81 443.5 | -479.5 81 471.5 |
| Thủy | 458.5 78 741.5 | 458.5 78 713.5 |
| Phong | 1488.5 108 1179.5 | 1488.5 108 1207.5 |
| Thổ | 786.5 81 -620.5 | 758.5 81 -620.5 |

- [x] Sau khi build V4, `python tests/check_spirit_courts.py` kiểm tra cầu, bệ, tâm và 66 mục tiêu × 4 hướng xoay trong ZIP. Đã dời gốc chặng để các mục tiêu cách tâm ít nhất 2 khối.
- [x] `python tests/check_v4_rituals.py` qua 20 chặng, checkpoint, 4 linh hồn và 15 chuyên môn. `python tests/validate.py` không lỗi hoặc cảnh báo.
- [ ] Chơi tay trên client với đủ plugin, kiểm tra tầm nhìn, di chuyển và giao chiến ở cả bốn sân mới.

## Kiểm tra tiếp trên Paper 26.3 · TESTING

- [x] 05 · Trên bản a16ab09, một người chơi Survival đã chạm đủ năm chặng Gió bằng chuột phải. Đã thấy bảng xác nhận của Gale Sentinel, kiểm tra tm.cp_air = 5 và dùng nút về gặp Zephyra. Có hỗ trợ dịch chuyển tới mục tiêu, sàn thử, bậc kính, kháng sát thương và chống đói. Lượt này chưa kiểm tra đường đi tự nhiên.
- [x] 05, 16 · Khi bật gói mặc định, hai sách bị tím đen. Chọn RP hợp nhất khôi phục biểu tượng. Zephyra trên bản cũ vẫn mất texture. Sau đồng bộ 526e1cf, giữ bản sửa atlas item/spirits của nhánh chung. Kiểm tra ZIP đạt 8 mô hình, 76 bộ phận.
- [x] 05 · Thu nhỏ nhãn trên điểm tương tác, rút gọn phần nhận linh hồn và bỏ tên trạng thái nội bộ khỏi lời thoại. Lò Hỏa nay tính lỗi và gợi ý trước khi tự giảm áp về 70. Trước đó điều kiện quá tải không còn đúng sau khi giảm áp.
- [x] 16 · Validator, bốn sân ở bốn hướng xoay và GameTest 26.3 đạt. Paper 220 đã nạp lại gói mới và trả lời truy vấn trạng thái Minecraft. Dịch vụ kiểm tra phiên bản Paper báo lỗi kết nối.
- [ ] 04–05 · Chơi lại trên bốn sân tự nhiên của bản mới, đối chiếu hiển thị Zephyra, nhận và liên kết linh hồn tại bệ, kiểm tra chuyên tinh và hoàn điểm qua đăng nhập lại. Chưa xác nhận từ máy khách Windows.

## Đợt sửa theo phản hồi chơi server
- [x] 1. Boss biến mất lúc tiếp cận
- [x] 2. Thời gian chờ sau chiến thắng
- [x] 3. Thao tác kỹ năng nhanh
- [x] 4. Nhân vật trao đổi
- [x] 5. Trang bị túi phụ kiện
- [x] 6. Giao diện gọn
- [x] 7. Bỏ lựa chọn 9 hệ cũ
- [x] 8. Chọn tộc và cây nghề
- [x] 9. Giữ túi và sách hướng dẫn
- [x] 10. Kiểm thử hồi quy

Dấu tích phía trên ghi nhận phần triển khai V4. Các mục kiểm thử còn mở nằm dưới đây. Cần thay cả datapack, RP và JAR Core rồi khởi động lại. Dùng /trigger tm_dialog để mở menu cho nhân vật đã vào trước bản này. Tộc chỉ là danh tính, chọn một lần. Sách đã nhận không tự thay nội dung.

### Bằng chứng kiểm tra
- [x] Paper 26.3 build 220, server riêng dùng Core, gói loot thử và lệnh console. Mất dấu Forsaken 8 tick vẫn còn 18 phần, đồng hồ trở về 0. Đặt Health về 0 thấy đếm lùi 5972/6000 tick. Rút ngắn bước chờ còn 2 tick để kiểm tra mở lại và gọi được đúng một boss. Chỉ đếm khi điểm sinh được tải. Điểm đã bị khóa vĩnh viễn từ phiên bản cũ không có UID mới.
- [x] Paper tạo được dân làng vẽ bản đồ và sách mới. Đọc NBT trang đầu thấy phông notice. Dịch vụ tra phiên bản Paper lỗi mạng, server vẫn chạy.
- [x] Sau python tools/build_boss_v4.py chạy python tests/check_v4_rituals.py. GameTest Survival kiểm tra tái mở sân, tộc không đổi lần hai, NPC, 20 chặng, 15 chuyên tinh và thu hồi thành tựu khi tẩy điểm.
- [x] tests/check_v4_player.py, tests/check_v4_sanctuaries.py, tests/check_spirit_courts.py và tests/validate.py đạt. Gradle test build đạt 66 test, có kiểm tra ánh xạ Shift + F, A, D.
- [ ] Tiếp cận từng boss ngoài tự nhiên, ghi tên, tọa độ, máu và nguyên nhân sát thương nếu chết. Chưa tái hiện chính xác lỗi người chơi báo. Mất dấu liên tục 10 lần kiểm tra vẫn kích hoạt dọn boss.
- [ ] Client thật thử ba phím, đổi tay thường, chuột phải NPC, chọn tộc lần đầu, đọc 5 trang ở GUI scale 2–4 và xem L sau đăng nhập lại.
- [ ] Thử Shift-click và kéo từng cổ vật vào 6 ô, thử sai ô và ô đầy. Đóng rồi mở lại, chết khi keepInventory tắt với GravesX, kiểm tra đúng một túi và đủ phụ kiện, đăng nhập lại và kiểm tra chỉ số.

## Chặn thưởng khi boss tự chết
- [x] Phân biệt mất dấu, chết do môi trường và người chơi hạ boss.
- [x] Kiểm tra một UID chỉ thanh toán một lần và không ảnh hưởng UID khác.
- [x] Kiểm tra gói V4 và Paper.

Cài đồng thời JAR Core và datapack, giữ boss-system.enabled=true. Core xác nhận đòn kết liễu do người chơi Survival gây ra, datapack tiêu thụ xác nhận theo UID trước khi trao thưởng. Thiếu xác nhận sẽ không phát đồ hoặc XP boss. Đòn cuối không có nguồn người chơi (kể cả sát thương gián tiếp mất thông tin nguồn) không được tính. Chặn sát thương địa hình không có tác nhân và dừng tạo mô hình nếu thực thể chính không sinh được.

- Paper 26.3 build 220 trên thế giới thử riêng với tài khoản test qua giao thức Minecraft và lệnh console. Mimic còn 220 HP sau thử in_wall. Đặt Health về 0 khi chưa đánh cho 0 XP. Mất dấu thực thể quá hạn không trả thưởng.
- Trận 106, đặt máu còn 2 rồi dùng damage với player_attack by test. XP từ 940 lên 1390, tổng số vật phẩm từ 5 lên 8. Gọi lại death_dispatch hai lần cùng UID và ép một Mimic khác chết, vẫn 1390 XP và 8 vật phẩm.
- GameTest kiểm tra UID khác, lệnh dọn, gọi lặp và đủ 22 mô hình. Gradle 67/67, check_boss_v4, check_v4_player và validate đạt. Chưa tái hiện chính xác chuỗi tự chết ở thế giới của người chơi. Kiểm tra log Boss removed without reward nếu còn xảy ra.

## Test nhanh trên client
- [x] Rút gọn thành [26 điểm](tests/LUOT_CHOI.csv), [kịch bản Creative](tests/CHOI_THAT.md) và [lệnh TP, cấp lễ vật](tests/TIM_DUONG.txt). Đã đối chiếu 26 ID công trình và 6 bảng loot với ZIP V4.
- [ ] Vào thẳng boss và sự kiện bằng lệnh, dùng Survival khi cần kích hoạt và kiểm tra thưởng. Chỉ đào sâu khi có lỗi.
- [x] [Test nhanh kỹ năng và pha](tests/KET_QUA_PHASE.md) trên sân thử bằng lệnh. Paper ghi đủ 22 pha 2, 14 pha 3 và 22 lần test hạ boss. GameTest đạt 55 chiêu chính và chiêu hỗ trợ CovenStar. Không tính là đã tới 26 công trình.

## Đợt cải tiến kỹ thuật ngoại tuyến (Phần A · 24/12/2026)
- [x] Sửa `48` model 3D thiếu khóa `particle` (`32` mắt Ender, `10` vũ khí/khiên/relic, `6` bàn tế) và thêm kiểm tra chống tái phát vào `tests/validate.py` & `tests/check_boss_v4.py`.
- [x] Dọn `3` cảnh báo Gradle `by project` deprecation ở `TripMonogatariCore/build.gradle.kts` và bổ sung `CuriosRulesTest.java` (slot lookup, parse `custom_data` `curios_pouch`, trần chỉ số B2).
- [x] Chạy lại `prepare_boss_v4.py --local` (`3.398` hàm boss, `0` lỗi + `CheckV4Bubbles`), `check_v4_rituals.py --local`, `--fluids` và `check_v4_load.py --local --worldgen` (`40` điểm trên `2` seed). Đối chiếu `227/227` `item_model` trong `loot_table`/`recipe` và `MANIFEST_26_3.json` (`29` DP, `2` RP, `0` trùng, `0` thiếu SHA-512).
- [x] Làm sạch Wiki cho người đọc: ẩn nguồn `source-code` (`STATUS.md`, `tools/*`), ẩn badge trạng thái dev, ẩn link GitHub ở chân trang, bỏ nhãn `Model 3D` / `Tầng chạy` khỏi Infobox, dọn thuật ngữ dev ở `34+` trang Boss/Giáp/Cơ chế, đồng bộ hướng dẫn **Shift kép** và `/trigger tm_dialog`. Sửa đường dẫn Windows cứng ở `tools/sync_wiki_content.py`.
- [x] Đã ghi nhận 26/26 địa điểm trong [phiếu khảo sát](tests/LUOT_CHOI.csv). Xem các lỗi còn mở ở phần đầu.

## Đợt sửa Sách Công Thức Bàn Chế Tạo (36/36) & làm giàu Wiki cho người chơi (24/12/2026)
- [x] 08 · **Sửa lỗi 0/36 công thức không hiện ở Sách Công Thức Bàn Chế Tạo 3×3:** bổ sung khóa `"category"` (`equipment` / `misc`) cho `11` công thức còn thiếu cả trong JSON lẫn `3` bộ sinh (`tools/build_step3_12_eyes.py`, `tools/build_step6_sol_fishing.py`, `tools/build_step4_20_bosses.py`). Tạo `function/recipes/unlock_all.mcfunction` mở khóa đủ `36/36` công thức `trip_monogatari:*`, móc một lần mỗi người chơi trong `function/loop/player/main_1s.mcfunction`, dọn tag ở `_cmd/uninstall.mcfunction`. Thêm kiểm tra chống tái phát `[RECIPE-BOOK]` trong `tests/validate.py`.
- [x] 16 · Kiểm tra ngoại tuyến sau khi sửa công thức: `build_boss_v4.py --local` + `tests/validate.py` (`[RECIPE-BOOK] 36/36`, `0` lỗi), `prepare_boss_v4.py --local` (`3.398` hàm boss, `0` lỗi + `CheckV4Bubbles`), `check_boss_v4.py --local`, `check_v4_rituals.py --local` (`All 1 required tests passed`). Giữ nguyên `minecraft:ender_eye` bị khóa cho End Remastered.
- [x] 15 · **Làm giàu Wiki hướng hoàn toàn tới người chơi (`177` → `213` bài viết được Pagefind lập chỉ mục, `236` trang HTML):**
  - Bổ sung đủ `29` trang công thức còn thiếu (**`36/36`** công thức Bàn Chế Tạo 3×3 kèm lưới 3×3 và ghi chú tự mở khóa trong Sách Công Thức) và làm sạch `7` trang cũ.
  - Viết lại chi tiết chiêu thức V4, tín hiệu né và cách khắc chế cho **`20/20` trang Boss** (cũng gỡ nhãn `STATUS.md B3` khỏi `BossScalingCalc.astro`).
  - Thêm mới: **26 Phù Phép Mới**, **Sinh Tồn / Nhiệt Độ / Waystones (16 điểm) & 92 Thành Tựu**, **3 Khuôn Rèn WHQ (Echo / Wither / Prismatic)**, **3 Mảnh Linh Giới & Bản Đồ Rách**, **5 Thánh Địa Linh Giới & Bản Đồ 20 Đấu Trường Boss**.
  - Làm dày nội dung thật từ dữ liệu game: **Tứ Nguyên Tố** (12 kỹ năng + hồi chiêu, 20 chặng thử thách, 4 sự kiện thiên văn), **Câu Cá V2** (đủ 28 cá Trip + 12 cá End, 4 cần câu, minigame, danh sách 40 món ẩm thực thưởng EXP — không cộng HP), **5 Chức Nghiệp** (đủ 60 nút kỹ năng & 15 chuyên tinh bậc 4), **WHQ V2 & Bàn Tế Rèn 3D**, **Ba Lô 3D** (6 bậc + 16 skin), `4` trang khối, `5` trang quần xã, `4` trang công trình, `14` trang sinh vật (gồm 5 chiêu Rồng Ender True Ending, 5 nghề Ếch Ribbits, Wildlife, 8 biến thể Creeper/Enderman, 8 Linh Thể/Hộ Vệ) và **Lộ Trình Tân Thủ A–Z**.
  - Cập nhật thanh điều hướng bên (`wiki/src/data/navigation.ts`).
- [ ] Kiểm thử trực tiếp trên client thật (mở Sách Công Thức Bàn Chế Tạo xanh lá trong game và xác nhận hiển thị giao diện Wiki đã triển khai) vẫn giữ mở.

## Đợt cải tiến hiệu ứng 12 Mắt Ender xoay ngoài cổng & phím nhanh kỹ năng (24/12/2026)
- [x] 13 · **Thay hiệu ứng mở cổng cũ bằng 12 quả cầu mắt 3D bay xoáy thuần Datapack (`tools/build_portal_orbit.py`):** xóa bỏ `swap_orbiting_eyes` / `swap_orbiting_macro` (triệt tiêu luôn **12 cảnh báo `armor_stand`** cũ của `dp_lint`). Thay bằng `spawn_orbs_macro`, `29` keyframe mở cổng **6 giây** (`anim/f_01..29`: nhấc khỏi khung → xoáy tụ lực → bùng nổ mở cổng) và `36` bước xoay lơ lửng vĩnh viễn ngoài rìa cổng (`orbit/s_00..35`, `teleport_duration: 4`, tự dọn khi vỡ cổng, tắt khi xa >36 block). Thêm chốt `[PORTAL-ORBIT]` vào `tests/validate.py`.
- [x] 05 · **Chuyển điều khiển kỹ năng Nguyên Tố sang tổ hợp phím Vanilla (giữ nguyên `F` thường cho tay phụ):** **`Shift + F`** (Ô 1) · **`S + F`** (Ô 2) · **`W + F`** (Ô 3) *(vẫn giữ `Shift + A/D + F` → Ô 2/3 & dự phòng Shift kép)* + đăng ký **`data/minecraft/tags/dialog/quick_actions.json`** để mở bảng kỹ năng bằng phím **`G`** (người chơi đổi sang **`R`** trong Điều khiển → Quick Actions). Bỏ ép giữ Sneak khi khởi động `Dragon's Breath` / `Air Shield` / `Seismic Stomp` (thêm 3 tick ân hạn thả phím di chuyển cho `Dragon's Breath` nhưng vẫn hủy nếu di chuyển sau đó). Đồng bộ `SpiritSoulListener.java`, `SkillSwapTest.java`, `tools/v4_player.py`, `tools/build_element_skill_hud.py`, `tools/build_wave_d1_spirit_awakening.py`, Wiki và `README.md`.
- [ ] Kiểm tra bấm nhanh Shift+F và độ mượt của 12 mắt quanh cổng End. Từ 0fc1231, F đổi tay, giữ Shift rồi bấm F để dùng chiêu đang chọn. S+F và W+F đã bỏ.


