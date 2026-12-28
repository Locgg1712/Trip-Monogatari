# Test nhanh V4 · Creative và lệnh

Dùng [server thử riêng](README.md). Mở [lệnh theo địa điểm](TIM_DUONG.txt) và [phiếu 26 điểm](LUOT_CHOI.csv). Ưu tiên **B01 Mimic → B13 Phù thủy → G01 cổng → G05 Phong → G02 liên kết**. Nếu ổn, quét các điểm còn lại. Không cần xây căn cứ, kiếm đồ hay đánh quái thường.

## Đến thẳng điểm thử

Gõ từng lệnh ở console Paper, thay `test` bằng tên người chơi. Ví dụ với Mimic trong Overworld và cùng tọa độ gốc để tìm.

```text
gamemode creative test
execute in minecraft:overworld positioned 0 80 0 run locate structure trip_monogatari:court_mimic
execute in minecraft:overworld run tp test X 180 Z
```

Thay X và Z bằng kết quả locate. Bật bay và xuống sân. Với hang hoặc Nether, dùng `gamemode spectator test` trước khi TP, tìm khoảng trống rồi trở lại Creative. Nếu không thấy công trình, kiểm tra chiều, gói dữ liệu và thử tìm từ tọa độ khác. Không dùng tọa độ seed cũ. Trước mỗi lần TP tiếp theo nhớ đổi khỏi Survival.

## Boss · kiểm chiêu, chuyển pha rồi hạ

Dùng sân thử riêng. TP bằng Creative, đáp xuống nền rồi chạy các dòng sau trong console. Kháng cự V dùng để xem chiêu, không đo sát thương lên người chơi.

```text
gamemode survival test
effect give test minecraft:strength 600 1 true
effect give test minecraft:resistance 600 4 true
```

1. Kích hoạt sân hoặc thả lễ bằng Q. Có thể gọi trực tiếp, ví dụ `execute at test positioned ~6 ~ ~ run function trip_monogatari:dp_boss/spawn/mimic` trên nền trống. Chọn một cách. Đổi ID theo [bảng chiêu](KET_QUA_PHASE.md). Gọi witch_kaidaia sẽ có cả ba chị em.
2. Quan sát cảnh báo, ra đòn và kết thúc chiêu. Dùng lệnh đầu để đặt máu còn khoảng 45%, chờ 2 giây rồi đọc pha bằng dòng thứ hai. Cần thấy 2. Với boss ba pha, đổi 0.45 thành 0.25 rồi lặp, cần thấy 3. Các lệnh chọn boss gần nhất, nếu có nhiều con thì thêm `,tag=tm.bid.witch_kaidaia` hoặc ID tương ứng vào bộ chọn.
3. Khi đã xem đủ chiêu và pha, dùng dòng cuối để hạ. Nếu bị khóa pha, chờ cơ chế bảo vệ kết thúc rồi đánh tiếp. Ghi lỗi nếu boss chết sớm hoặc chiêu không kết thúc. Không cần đợi hồi sinh.

```text
execute at test as @n[tag=tm.dp_boss_core,distance=..32] store result entity @s Health float 0.45 run attribute @s minecraft:max_health get
execute at test run scoreboard players get @n[tag=tm.dp_boss_core,distance=..32] tm.boss_phase
execute at test run damage @n[tag=tm.dp_boss_core,distance=..32] 10000 minecraft:player_attack by test
```

Kết thúc bằng `effect clear test minecraft:strength` và `effect clear test minecraft:resistance`. Chạy `python tests/check_v4_rituals.py` sau khi build V4 để kiểm từng chiêu chủ động, kể cả khi AI chưa chọn chiêu đó.

## Sự kiện · G01–G06

- **G01** Nhấp người vẽ bản đồ, xem có nhận đúng bản đồ. Thử cổng. Nếu thiếu mảnh, dùng TP trực tiếp tới Linh Giới và ghi cổng chưa thử xong.
- **G03–G06** Bay tới từng đền, xem tinh linh và hộ vệ, thử nút đi và về. Chuyển Survival nhận thử thách, chạm mục tiêu đầu, xem có phản hồi. Chỉ chạy hết 5 chặng khi cần kiểm tra nhận linh hồn hoặc tái hiện lỗi.
- **G02** Khi đã có linh hồn, đến bệ đúng hệ, giữ trên tay 6 giây. Kiểm tra HUD và giữ Shift rồi cuộn để chọn ô và nhấn F để dùng chiêu. Nếu chưa có linh hồn, chỉ đánh dấu đã xem bệ.
- **Tiện kiểm tra** Mở `/trigger tm_dialog` trong game, xem tộc, bốn hệ, chữ và cây nghề bằng L. Cấp phụ kiện bằng `loot give test loot trip_monogatari:item/artifact/crystal_heart`, thử Shift-click vào ô cổ rồi mở lại túi.

Mỗi điểm chỉ ghi **ỔN / LỖI / CHƯA THỬ XONG** và một câu nếu lỗi. Nếu chỉ xem mô hình, đừng ghi đã kiểm tra thưởng. Đối chiếu kết quả với KET_QUA_CLIENT.md.

## Cổng End · 12 mắt

Dùng phòng cổng stronghold còn nguyên trên thế giới thử. Đứng giữa vòng khi cấp mắt, đủ gần để cả 12 khung được quét. Có thể dùng Kháng lửa, Kháng cự và dịch chuyển. Kiểm tra ở Survival.

1. Cấp từng mắt bằng `/loot give @s loot trip_monogatari:item/eye/old_eye`. Cầm ở tay chính, đợi quét khung và bấm chuột phải. Thử Old Eye thứ hai ở ô trống khác. Mắt phải còn trong tay và số mắt đã lắp vẫn là 1.
2. Thay old_eye lần lượt bằng rogue_eye, cold_eye, lost_eye, black_eye, guardian_eye, magical_eye, evil_eye, exotic_eye, nether_eye và cursed_eye. Sau mắt thứ 11, kiểm tra `/execute if entity @e[tag=tm.socketed_eye,distance=..9]` và xác nhận cổng vẫn đóng.
3. Đứng ngoài lòng cổng sát ô cuối, lắp wither_eye. Đếm `/execute if entity @e[tag=tm.orbit_eye,distance=..9]` được 12. Sau 120 tick, kiểm tra đủ vùng 3×3, một tm.portal_orbit_hub và các mắt còn di chuyển. Bước vào cổng và kiểm tra chiều bằng `/data get entity @s Dimension`.
4. Ở lượt mới có thể đổi bốn mắt đầu thành witch_eye, cryptic_eye, undead_eye, corrupted_eye để kiểm đủ 16 loại. Chỉ thử phá khối giữa trên bản sao riêng. Cần kiểm tra riêng các khối cổng còn lại và hiệu ứng.

## Túi phụ kiện · thử bằng nhân vật mới

1. Chuyển sang Survival và kiểm tra `/gamerule keep_inventory` đang là false trên máy thử. Giữ một Hộp Cổ Vật, đếm bằng `/clear @s *[minecraft:custom_data~{"trip_monogatari:item":"curios_pouch"}] 0`.
2. Dùng `/loot give @s loot trip_monogatari:item/artifact/crystal_heart`. Thay phần cuối lần lượt bằng miner_lantern_hat, scarab_amulet, cloud_in_a_bottle, digging_claws, running_shoes, lucky_scarf. Lấy thêm một gậy.
3. Nhấp phải mở hộp. Giữ Shift và nhấp sáu món đầu. Thử thêm khăn vào ô dây chuyền đã có tim rồi thử gậy. Hai món cuối phải ở lại hành trang. Đóng túi. Nhân vật thử không có bổ trợ khác tăng từ 20 lên 24 máu tối đa.
4. Mở lại và Shift + nhấp vào tim. Đóng túi, kiểm tra có đúng một tim trong hành trang và máu tối đa về 20. Trang bị lại, thử chết khi giao diện còn mở, hồi sinh và đăng nhập lại. Kiểm tra đủ sáu món, máu tối đa 24 và số hộp không đổi.

### Kiểm tra nhanh cây nghề trên hồ sơ thử riêng

Chọn Nhân loại, mở Kiếm Sĩ, thử bấm bậc 4 trước khi học bậc 1. Với 15 điểm, mua lần lượt cả bốn bậc cùng nhánh, còn 6 điểm. Bấm lại nút đầu rồi đăng nhập lại. Kiểm tra dấu đã học và điểm còn lại. Đặt lại hai lần, phải có 15 điểm và giữ tộc. Chụp cây trước và sau khi đặt lại để so chữ, đường nối và trạng thái khóa. Chỉ dùng trên hồ sơ thử vì đặt lại sẽ xóa tiến độ nghề.

### Ba lô cầm tay khi chết và mất kết nối

Dùng hồ sơ thử với kho trống và keep_inventory=false. Đứng xa điểm hồi sinh để tránh nhặt lại đồ rơi.

1. Cầm đúng một Ba Lô Thám Hiểm bậc I, mang 17 kim cương và 1 viên đá làm đối chứng.
2. Nhấp phải, thử Shift + nhấp ba lô vào chính nó. Ba lô phải còn trên tay. Chuyển 17 kim cương vào kho. Đóng, mở lại và rút đủ 17.
3. Cất lại cả chồng, ngắt kết nối khi cửa sổ mở rồi khởi động lại Paper. Vào lại, kiểm tra rút được đúng 17.
4. Cất lại cả chồng, dùng /kill khi kho còn mở. Hồi sinh phải còn đúng một ba lô, đá phải rơi. Kiểm tra tại chỗ chết không có bản sao ba lô. Mở kho và lấy đúng 17, đóng mở lại để kiểm tra kho trống.

### Nâng cấp ba lô và chuyển trang

Dùng nhân vật thử mới. Để 13 ngọc lục bảo trong ba lô 9 ô trước khi nâng cấp.

1. Mang 16 sắt, 8 vàng, 8 kim cương, 8 netherite, 3 sao Nether và một hộp Shulker. Giữ Shift rồi nhấp phải ba lô.
2. Thử chọn bậc VI và III trước. Cả hai phải bị chặn. Trong cùng cửa sổ bấm nhanh hai lần vào bậc II. Chỉ được trừ 8 sắt. Để tái hiện chính xác, gửi hai gói nhấp cùng mã cửa sổ trước khi nhận cửa sổ mới.
3. Nâng lần lượt III, IV, V, rồi chọn mẫu Hàng Hóa ở VI. Đối chiếu số ô 18, 27, 45, 90, 180 và nguyên liệu sau từng lần.
4. Cất 10 táo ở trang 1, 11 cà rốt ở trang 2, 12 khoai tây ở trang 3 và 13 củ dền ở trang 4. Đóng và mở lại, đến trang 4 rồi rút ngược về trang 1. Sau mỗi lần rút chỉ số lượng của đúng loại đồ trên trang đó được tăng. Kiểm tra đủ 13 ngọc ban đầu.

### 11 mẫu ba lô bậc VI

Dùng hồ sơ vừa mở mẫu Hàng Hóa. Mở menu bằng Shift + chuột phải, chọn mẫu Bản Đồ khi chưa có la bàn phục hồi. Mẫu hiện tại phải giữ nguyên. Sau đó cấp từng nguyên liệu đúng theo thẻ của mẫu, mỗi lần một món. Kiểm tra món đó đã bị trừ, không cần thêm sao Nether và kho vẫn có 180 ô. Đăng nhập lại, lần lượt chọn đủ 11 mẫu khi không mang nguyên liệu. Kiểm tra tên và hình trong tay, kho đồ, màn hình góc nhìn thứ ba. Chạy `python3 tests/check_backpack_assets.py` để kiểm tra tệp mô hình, texture và mô tả vật phẩm ban đầu.

### Nâng ba lô trên bàn chế tạo 3×3

Dùng hồ sơ thử, đặt ba lô ở ô hành trang ngoài tay chính để nhấp phải mở được bàn. Cầm ba lô sẽ mở kho riêng. Tạo bậc I bằng rương ở giữa, 8 da bao quanh. Mỗi lần nâng, đặt ba lô ở giữa, bao quanh lần lượt bằng 8 thỏi sắt, 8 thỏi vàng, 8 kim cương rồi 8 thỏi netherite. Lấy kết quả, kiểm tra chỉ còn một ba lô.

- Ngay sau khi lấy kết quả, kiểm tra menu Shift + chuột phải trước khi mở kho. Dung lượng phải lần lượt là 9, 18, 27, 45, 90 ô. Mở kho trước có thể che lỗi lưu dung lượng.
- Từ bậc V, đặt ba sao Nether và một khối băng xanh ở bốn ô ngoài, để trống bốn ô ngoài còn lại. Lấy kết quả và kiểm tra 180 ô, mẫu Băng Giá đã mở khóa.
- Thử chỉ xem trước rồi lấy lại nguyên liệu, thử Shift + nhấp khi đầy hành trang. Không được tăng bậc nếu chưa lấy được thành phẩm.

### Đóng bàn ngay sau Shift + nhấp

Dùng hồ sơ thử bậc I trên sàn kín, không có vật phẩm rơi sẵn. Đặt ba lô và 8 sắt vào bàn, sau đó mới lấp 36 ô hành trang bằng 2304 đá. Shift + nhấp ô kết quả và đóng bàn ngay. Với client giao thức, gửi hai gói liên tiếp trong một lần ghi. Kiểm tra bậc đã lưu trước khi mở lại kho. Dọn đá, nhặt lại vật phẩm trên sàn. Phải còn ba lô bậc I và 8 sắt. Thử lại với 2240 đá, chừa một ô trống. Lần này phải có đúng một ba lô bậc II, 18 ô và hết sắt.

### F đổi tay và Shift + F dùng chiêu

Dùng nhân vật đã liên kết nguyên tố, cầm gậy tay chính và táo tay phụ. Chọn ô 3 đã hồi xong.

1. Nhấn F rồi F lần nữa. Hai món đổi chỗ rồi trở về như cũ. Không bắt đầu hồi chiêu.
2. Giữ Shift trước khi nhấn F. Nhấn F thêm ba lần khi vẫn giữ Shift. Đồ không đổi tay, hồi chiêu tiếp tục giảm. Thả Shift rồi nhấn F phải đổi tay ngay cả khi còn hồi chiêu.
3. Giữ Shift, cuộn một nấc từ ô 3 sang ô 1 rồi bấm F. Kiểm tra hồi chiêu ô 1 và vật phẩm cầm tay.
4. Nếu hay cúi người khi xây hoặc né đòn, chọn **Tắt Shift kép** trong bảng kỹ năng hoặc dùng `/trigger tm_skill_cfg set 21`. Cúi hai lần không được tự dùng chiêu. Vào lại và kiểm tra Shift + F vẫn hoạt động. Dùng `/trigger tm_skill_cfg set 20` để bật lại nếu ban đầu đã bật.

### Thanh kỹ năng thu gọn

Trên hồ sơ thử đã liên kết, chọn HUD thu gọn bằng `/trigger tm_skill_cfg set 31`. Dùng ô 3 bằng Shift + F. Số giây phải làm tròn lên theo ô 3. Chuyển sang ô 1 đã hồi xong rồi trở lại ô 3. Kiểm tra số ô và thời gian riêng của mỗi ô. Thoát vào lại để kiểm tra chế độ đã lưu. Thử mã 32 để ẩn phần kỹ năng, giữ nhiệt độ và khát. Mã 30 khôi phục biểu tượng.

Để kiểm tra làm tròn trên server thử, đặt tm.skill_slot lần lượt 1, 2, 3. Đặt hai bộ đếm còn lại là 100, bộ đếm tm.cd_b1, tm.cd_b2 hoặc tm.cd_b3 đang chọn lần lượt 0, 1, 20, 21. Trong cùng lượt lệnh gọi trip_monogatari:survival/hud/calc_elem_cd với tư cách người chơi rồi đọc tm.elem_cd_sec. Kết quả phải là 0, 1, 1, 2.

### Kiểm tra texture khi phát hành

Chạy `python3 tests/check_entity_atlas.py` sau khi tạo ZIP hợp nhất. Bật đúng boss_v4_unified.zip trong Minecraft 26.3. Chờ tải địa hình và hiệu ứng chuyển cảnh kết thúc trước khi chụp F2. Kiểm tra log client sau khi tạo atlas items.png bằng cách tìm Missing textures in model, Missing texture references, Unresolved texture references và Invalid path. Quan sát Zephyra ở cách 4 khối, thử HUD biểu tượng, HUD thu gọn và mở bảng Kỹ năng ở GUI Scale 2.

- [x] QAGale mở L → sách Chức nghiệp. Đã kiểm tra màu chữ kỹ năng và trang Kiếm Sĩ bằng dialog show ở GUI 2. Xem KET_QUA_CLIENT.md.
- [ ] Kéo cây xem từng nhánh và đối chiếu sau học, tẩy điểm trên client.

### Kiểm tra lại phím sau dịch chuyển

1. Vào Survival, cầm hai vật khác nhau. Bấm F để đổi tay, giữ Shift rồi cuộn chọn ô và bấm F để dùng chiêu. Kiểm tra tay, ô sáng và thời gian hồi.
2. Thử trên nền đặc, có nguồn nước cách một khối. Thử lại xa nước với Thủy 1 và 3, trên không với Hỏa 2 và Thổ. Xác nhận chiêu bị từ chối không mất hồi chiêu.
3. Qua cổng hai chiều và thử lại ngay khi tải xong. Nếu dùng client giao thức, xác nhận dịch chuyển và gửi player_loaded sau khi tải chiều mới. Ghi riêng lượt cố tình bỏ gói để đối chứng. Không tính lệnh gọi trực tiếp function là lượt bấm phím.
