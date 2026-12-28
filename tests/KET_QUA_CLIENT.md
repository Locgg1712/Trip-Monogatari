# Lượt chơi Minecraft 26.3 trên Paper 220

Clone main 80065bc, seed 1100994573130129320, client test 960 × 600, GUI 2, gói boss_v4_unified. Dùng bản sao world cũ với Core, test_only.zip thay bảng loot ngoài và không có GravesX. Dịch chuyển bằng lệnh, quan sát địa hình ở Spectator, thử chiến đấu ở Survival có Kháng cự V và Sức mạnh II. Không suy rộng sang mọi seed hay toàn bộ 22 boss.

## Kết quả theo phản hồi

- [x] Mimic ở 953.5 67 -584.5 giữ 220 HP qua hai lần đo trước sát thương. Hạ bằng hai lệnh damage player_attack by test. Chưa đo lượng loot hoặc kiểm tra các boss khác tại sân tự nhiên.
- [x] Trong bán kính 60 khối, đếm 0 core khi còn 113 tick. Lúc 05:11:27 và 05:11:39 có 1 core cùng UUID, 220 HP. Chờ đủ bộ đếm 6000 tick, giữ chunk tải, có lưu và khởi động lại giữa lượt. Dòng Test failed trong log là phép if entity tìm được 0 thực thể.
- [ ] Shift+F và S+F bấm nhanh vẫn có thể đổi tay. W+F chưa xác nhận. Ba nút Phong qua menu đều chạy. Lướt trên đường trống từ Z 101.5 đến 108.5. Trước sửa, cấp AIR phát ba ấn. Sau sửa, kiểm tra lần lượt cả bốn hệ không có ấn mới. Đã bỏ phát ấn và yêu cầu ô trống ở bệ, cần chơi lại luồng liên kết bằng linh hồn khi đầy túi. Giữ vật phẩm cũ của người chơi.
- [x] Lượt trước 4b0ef66 ở đền cổ 58.5 84 205.5 đã nhấp Người vẽ bản đồ, nhận bản đồ và mở nhật ký. Lượt mới vẫn thấy dân làng. Chưa kiểm hết NPC khác.
- [x] Lượt trước đặt đủ sáu món bằng chuột, lưu đủ sáu hàng SQLite. Lượt mới mở lại đủ sáu, máu tối đa 24. Đã kiểm tra Shift-click liên tiếp bằng gói tin ở lượt QABag bên dưới.
- [x] Rút ngắn tiêu đề túi và tab Hành trình. Ảnh 05.09.28 xác nhận tiêu đề túi vừa khung. Cần xem lại tab sau sửa.
- [x] Nhật ký ở lượt trước chỉ hiện bốn hệ. Kiểm tra ZIP mới xác nhận menu chính. Chưa rà từng trang phụ.
- [x] Lượt trước chọn Nhân loại và mở cây nghề bằng L sau khi cấp nút qua lệnh. Lượt mới tm.lineage vẫn là 3.
- [x] Lượt trước một túi trước và sau chết khi keep_inventory tắt, sách đủ năm trang. Chưa thử với GravesX.
- [x] Đã bổ sung kiểm tra trong tests/check_v4_player.py. Gradle test build, kiểm tra ZIP và tests/validate.py đạt.

## Kiểm tra bổ sung trên clone mới

Quan sát trực tiếp bốn sân và đối chiếu thẻ interaction gần hộ vệ. Phong có Gale Sentinel, Hỏa có Ignis Warden, Thủy có Tideborn Warden, Thổ có Rootwarden. Đã xem bàn tế phù thủy từ trên cao. Chưa chơi lại 20 chặng hoặc gọi phù thủy. Client cảnh báo thiếu texture cho 345 model boss và 33 model entity. Mimic và bốn hộ vệ có màu trong ảnh, cần phân loại các model cảnh báo.

Dùng lệnh đặt tm_skill_cfg 11–13 từng hệ, đo số tick hồi còn lại sau khi kích hoạt. Đây là mẫu đo, không phải thời lượng chuẩn. Chưa xác minh sát thương từng chiêu.

| Hệ | Ô 1 | Ô 2 | Ô 3 |
| --- | ---: | ---: | ---: |
| Hỏa | 101 | 261 | 439 |
| Thủy | 184 | 381 | 343 |
| Thổ | 381 | 301 | 181 |
| Phong | 341 | 221 | 260 |

Thủy 1 và 3 giữ hồi chiêu bằng 0 trên nền khô, chạy sau khi đặt nước ngay dưới chân.

## Lượt tiếp theo tại Royal Guard và đền cổ

- [x] B02 ở -422.5 109 -758.5 hiện model và giữ 320 HP qua nhiều lần đo. Boss hạ test. Hồi sinh còn 1 túi và 24 HP tối đa. Chưa hạ boss để đo hồi tại B02.
- [x] F đổi tay. Bỏ gán riêng S+F và W+F. Shift cuộn từ 3 về 1 khi cầm túi. Khi đã cúi (Sneak Toggle) cuộn chọn và bấm F lần lượt ghi nhận hồi chiêu Phong 290, 159 và 169 tick ở ba lần đo. Đã trả Sneak về Hold.
- [ ] Bấm Shift và F đồng thời có thể đổi tay nếu server chưa nhận trạng thái cúi. Hãy giữ Shift trước rồi bấm F. Paper không phân biệt cuộn với phím số chọn ô kề khi cúi. Chưa xác minh mọi thiết bị cuộn nhanh.

## Quét 26 địa điểm trên Paper sau 0fc1231

Đã tới 26/26 điểm tính cả các lượt trên cùng seed. G02 có đủ bốn marker bệ. Chưa xác minh liên kết bằng linh hồn tại đó. Lượt bổ sung dùng console điều khiển nhân vật test đang kết nối. Đọc tọa độ marker ở Spectator, chuyển Survival cách mốc 6–7 khối, đo Health của tm.dp_boss_core. Với bàn tế, dùng loot spawn đúng vật phẩm tại mốc. Đây là kiểm tra kích hoạt, chưa xác nhận hình ảnh, pha, thưởng hoặc hồi của mọi sân.

| Trạng thái | Sân |
| --- | --- |
| Có boss khi tiếp cận hoặc dâng vật phẩm | B01–03, B06–11, B13, B18 |
| Chỉ thấy boss sau khi sửa địa hình trên bản sao | B04 lá thông, B05 tuyết, B12 sculk, B14 tuyết, B15 cỏ biển |
| Chưa thấy boss dù room_guard trả 1 | B16, B19 |
| Có tm.sa_cast nhưng chưa thấy boss khi đo lại | B17, B20 |

Chi tiết tọa độ trong LUOT_CHOI.csv. B04, B05 và B12 có room_guard bằng 0 trước khi dọn. Chỉ thay khối cản trong vùng 3×4×3 quanh marker bằng không khí. Với B14 và B15 chỉ thay tuyết bằng không khí hoặc cỏ biển bằng nước trong vùng 5×6×5. Thử lại trên world chưa chỉnh để xác nhận bản sửa sau này. Không tự xóa khối trên server người chơi. Chưa có bản sửa địa hình trong lượt này.

## Kiểm tra lại độ khó và 20 chặng

Kết quả mới thay thế bốn trường hợp chưa thấy boss. Paper trả Normal ở Overworld nhưng Peaceful tại Nether, End và Linh Giới. Sau khi đặt Normal cho từng chiều trên máy thử, Farseer xuất hiện ngay tại sân (420 HP), Blazing Devil 920 HP, Warped Mosco và Void Worm cùng 760 HP. Đã gặp boss tại 15/20 sân không sửa địa hình và 5/20 sân sau khi dọn khối. Chưa xác nhận trường hợp tự chết trong cấu hình thật của người chơi.

Gọi trực tiếp stage_a_start đến stage_e_start tại sân từng hệ, tài khoản test ở Spectator. Đọc tm.sr_trial_stage từ 1 đến 5 và đếm interaction có tag tm.trial_ent trong 48 khối. Dọn thực thể thử sau từng hệ. Chưa xác nhận tương tác, thắng, nhận linh hồn hoặc liên kết từ lượt này.

| Hệ | A | B | C | D | E |
|---|---:|---:|---:|---:|---:|
| Hỏa |3|5|3|3|3|
| Thủy |3|4|4|3|1|
| Thổ |4|6|5|2|3|
| Phong |3|4|3|2|2|

Trong Nether, Paper báo lỗi đọc carriedBlockState dùng Name. Sau khi đổi thành id, build và nạp lại ZIP, chạy bốn hàm conv_enderman trên thực thể thử. Đọc lại lần lượt shroomlight, sculk, blue_ice và chiseled_sandstone đúng như dự kiến.

## Kiểm tra bản sửa năm sân bị chặn

- Paper 26.3, bản sao sân Grimgar đặt bằng template. Đá tại (110,245,105) chặn kích hoạt. Thay đá bằng lá thông, boss xuất hiện với 680 HP tại (113.5,244,105.5), cách mốc gốc 3 khối. Lá và mốc ở (110.5,244,105.5) vẫn nguyên. Phiên console bị ngắt khi thử Fair Challenger.
- Vanilla GameTest 26.3, chạy tests/check_v4_rituals.py với người chơi mô phỏng. B04 lá thông, B05 tuyết một lớp, B12 cảm biến sculk, B14 tuyết một lớp và B15 cỏ biển đều đạt. Kiểm tra vật cản đá, liên kết model, mốc sau hồi và trừ vật phẩm nghi lễ vẫn đạt. Chưa chạy lại cả năm sân tự nhiên trên world mới bằng client.
- Vị trí thay thế chỉ áp dụng cho sân hộ vệ khi nền vẫn hợp lệ và vật cản thuộc nhóm lá hoặc sculk đã liệt kê. Kiểm tra tối đa 16 điểm cùng cao độ, không dọn khối. Nếu không có chỗ an toàn thì không sinh. Tuyết dày hơn một lớp vẫn chặn.

## Kiểm tra Paper trên world mới · 5 sân và tỷ lệ máu

Paper 220, Normal, cùng seed 1100994573130129320, Core và test_only.zip. Dùng tài khoản test qua giao thức, không chụp hình. TP Spectator đến mốc rồi chuyển Survival, hai bàn tế dùng loot spawn. Hai lần đo cách nhau khoảng 2,5 giây cho cùng UUID ở từng sân. Đọc lại region sau save-all flush xác nhận vật cản vẫn còn.

| Sân | Khối trong vùng kiểm tra | HP hai lần |
|---|---|---|
| Grimgar | 9 lá thông và 2 dương xỉ | 680 → 680 |
| Fair Challenger | 9 lớp tuyết mỏng | 360 → 360 |
| Forsaken | 1 cảm biến và 2 vân sculk | 1024 → 1012 |
| Tremorzilla | 5 lớp tuyết mỏng | 750 → 750 |
| Hullbreaker | 10 khối cỏ biển cao và 1 cỏ biển | 759 → 759 |

Hạ từng boss bằng damage player_attack, có đợi khóa pha. Kiểm tra bộ đếm gần 6000 rồi rút xuống 65 tick. Tại 36–37 tick không còn core, sau hồi đếm đúng 1 core cùng loại trong 45 khối, có dâng lại vật phẩm ở hai bàn tế. Chưa kiểm số lượng thưởng. Không dùng kết quả này để kết luận đã chờ đủ 5 phút.

### Lỗi trần máu

Trước sửa, hàm scaling chia máu cho giới hạn cơ sở thay vì giới hạn thực. Khi đặt cơ sở 2200 và Paper chặn ở 1024, thực thể thử đủ máu còn 759 sau scaling solo. Sau sửa, reload ZIP rồi gọi update_one trên bò thử mang tag tm.tier.world. Với trần 1024, 1024 và 512 được giữ nguyên. Với trần 8192 trên máy thử thứ hai, 1100/2200 thành 825/1650. Gọi Hullbreaker riêng và chạy update_one ngay, xác nhận 1024 trên máy có trần mặc định. Đây là lỗi giảm máu, chưa chứng minh là nguyên nhân mọi ca chết tự động.

### Grimgar — kiểm tra thưởng khi quay lại

Paper 26.3, người chơi test qua giao thức. Sau lần hạ thứ hai tại điểm tự nhiên, clear với số lượng 0 đếm được 2 trophy_grimgar_bugbear. Khi hồi còn 4947 tick, chuyển Survival và dịch chuyển ra 1744 rồi về 1728. Sau 6 giây vẫn 2 cúp và không có core Grimgar trong 25 khối. Chưa thử rời hẳn phạm vi tải chunk ở bước này. Thử riêng loot spawn trên cao 20 lần được tổng 44 vật phẩm, đã dọn tại chỗ. Đây là mẫu nhỏ, chưa xác minh tỉ lệ từng món.

### Kiểm tra tiếp 14 sân trên Paper 26.3

Dùng cùng seed và tọa độ trong LUOT_CHOI.csv, máy thử cục bộ có Core và gói test_only cho các phụ thuộc loot. Client giao thức test dịch chuyển bằng lệnh, vào Survival với Kháng cự, dùng damage player_attack nhiều lần qua khóa pha. Đếm core theo loại trong 45 khối. Khi bộ đếm gần 6000, rút xuống 65 để kiểm tra trước và sau khi hết hạn. Với bàn tế, thả lại lễ sau khi hết hạn. Các phép thử này không đánh giá độ khó khi chơi tay hoặc xác nhận mọi chiêu đã diễn ra.

#### B06 Shogun

- [x] Tái hiện trên bản 46aaebf. Sau khi người chơi nhận thành tựu, marker tm.guard_claimed_master_samurai chỉ còn tm.boss_uid 116, thiếu tm.sa_cd ngay cả khi tải lại chunk.
- [x] Tách đặt hồi khỏi phần dọn hiệu ứng arena. Shogun có hoạt ảnh chết riêng và thiếu tag tm.v4.anchor. Bản mới đối chiếu UID ở bước xử lý chết trước khi chuyển sang hoạt ảnh, bỏ qua despawn.
- [x] Build, check_v4_player, check_boss_v4 và validate. Bổ sung kiểm tra thứ tự xử lý và khớp UID.
- [x] Trên máy thử thứ hai, cùng seed và trần 1024, hạ Shogun ở sân mới. Còn 5966 tick sau khi chết. Rút xuống 65, còn 37 chưa thấy boss, sau đó đúng một Shogun 1024 HP.

Sân trên thế giới cũ đã kẹt từ trước bản sửa không tự nhận bộ đếm. Chỉ dùng lệnh quản trị sau khi kiểm tra sân đã tải, Shogun thực sự chết và không còn trận đang diễn ra. Đứng trong phạm vi 12 khối từ tâm sân. Lệnh bỏ qua sân đã có bộ đếm và sẽ chờ 6000 tick.

```mcfunction
execute as @n[type=marker,tag=tm.guard_claimed_master_samurai,tag=tm.v4.site,distance=..12] at @s unless score @s tm.sa_cd matches 0.. unless entity @e[tag=tm.bid.master_samurai,tag=tm.dp_boss_core,distance=..96] unless entity @e[tag=tm.bid.master_samurai,tag=tm.dp_anchor,distance=..96] run scoreboard players set @s tm.sa_cd 6000
```

Trên máy thứ nhất, lệnh khôi phục tại tọa độ Shogun đã đặt lại 6000 tick. Chưa đợi hết lần khôi phục này.

#### Số đo khi thử hồi rút ngắn

B02, B06 và B13 đã chạy trên bản sửa Shogun. Các sân khác trong bảng chạy trên bản 46aaebf. B13 kiểm cả ba chị em theo tên. Cột giữa là thời gian còn lại khi xác nhận không có boss.

| Sân | Tick sau khi hạ | Tick khi sân trống | Máu sau khi hồi |
|---|---:|---:|---:|
| B02 court_royal_guard | 5964 | 36 | 320.0 |
| B03 court_mega_knight | 5964 | 37 | 680.0 |
| B06 court_master_samurai | 5966 | 37 | 1024.0 |
| B07 court_redstone_golem | 5965 | 37 | 900.0 |
| B08 court_the_immortal | 5965 | 37 | 620.0 |
| B09 court_morbex_feared | 5965 | 37 | 820.0 |
| B10 court_blighted_marrow | 5965 | 37 | 860.0 |
| B11 court_magnetron | 5965 | 36 | 460.0 |
| B13 sanctuary_witch_sister | 5980 | 37 | 320 + 260 + 260 |
| B16 court_blazing_devil | 5963 | 38 | 920.0 |
| B17 sanctuary_warped_mosco | 5965 | 37 | 1024.0 |
| B18 sanctuary_luxtructosaurus | 5965 | 37 | 1024.0 |
| B19 court_farseer | 5965 | 37 | 420.0 |
| B20 sanctuary_void_worm | 5965 | 37 | 1024.0 |

### Bốn thử thách và liên kết Phong trên Paper 26.3 build 220

Máy thử terrain-qa, Core, datapack 5cb6f65 và test_only cho phụ thuộc loot. Client giao thức test, không đánh giá hình ảnh. Đến đúng tọa độ G03–G06 bằng lệnh, chuyển Survival và gọi trials/start từng hệ. Dịch chuyển tới từng interaction, đặt dữ liệu interaction của người chơi rồi gọi on_interact_dispatch. Để trò chơi tự tăng tiến độ, chuyển chặng và đếm thời gian. Không đặt điểm thắng. Đây là mô phỏng tương tác bằng lệnh, chưa thử đường đi hoặc bấm chuột bằng tay.

| Hệ | Các thao tác từ A đến E | Điểm lưu | Linh hồn trước liên kết |
|---|---|---|---|
| Phong | 132 → 1234 → 112233 → 1 → 12 | 5 | 1 |
| Thổ | 1234 → 123456 → 51525354 → theo rễ sáng 3 lần → 12 | 5 | 1 |
| Hỏa | 3 → 123 → 123 → giữ cân bằng bằng nút 2 → 123 | 5 | 1 |
| Thủy | 123 → 11223344 → 1234 → cân bằng bằng nút 2 → chạm 3 lần ở nhịp 4–5 | 5 | 1 |

- [x] Gọi trials/reward của từng linh thể. Khi 36 ô đầy, Phong vẫn ở trạng thái 5 và không cấp đồ. Sao lưu hành trang thử rồi giải phóng 9 ô. Nhận lại thành công. Gọi lặp vẫn một linh hồn mỗi hệ, trạng thái 7. SQLite ghi COMPLETED cả bốn.
- [x] G02 có đủ bốn bệ. Gửi gói tương tác tay chính tới thực thể bệ Phong. Cầm sách không liên kết. Cầm linh hồn Phong thì tiêu hao đúng một, SQLite lưu AIR và SPIRIT_TRIAL. Đăng nhập lại vẫn tm.elem_id 3 và tm.skill_slot 1. Không nhận lại linh hồn Phong bằng cách gọi lại thưởng.
- [x] Gửi gói F hai lần để đổi sách qua lại. Giữ Shift rồi F, cuộn một nấc, F, cuộn một nấc, F. Ô vật phẩm vẫn 0, tay chính giữ sách. Ba bộ đếm lần lượt ghi nhận 353, 233 và 273 tick ngay sau khi dùng. Có khoảng nghỉ giữa các gói. Chưa xác nhận nhấn Shift và F cùng lúc hay hình ảnh HUD.
- [x] Cầm linh hồn Thổ tương tác bệ Thổ sau khi đã liên kết Phong. Vẫn giữ linh hồn Thổ và hệ Phong.
- [x] Thử liên kết lần đầu ở ba hệ còn lại với hồ sơ riêng.
- [ ] Kiểm tra giao diện, lời thoại và hiệu ứng trên client đồ họa.

Client thử ban đầu bị ngắt do đứng lơ lửng và thiếu dữ liệu xác nhận dịch chuyển. Đã sửa client thử, dùng hiệu ứng hỗ trợ khi dịch chuyển đến bệ. Không đổi cấu hình bay của máy chủ.

### G02 — liên kết trên từng hồ sơ và Shift + F

Paper 26.3 build 220 nội bộ, giới hạn kết nối loopback, dùng bản Core và datapack cùng lượt build. Kiểm thử bằng gói tin. Mỗi hệ có hồ sơ thử riêng. Cấp đúng linh hồn bằng loot, tới đúng bệ trong Linh Giới và gửi tương tác tay chính khi chưa hoàn thành thử thách. Sau đó thêm tag hoàn thành của riêng hệ đó bằng lệnh rồi tương tác lại. Bài thử này tách phần liên kết khỏi 20 chặng đã kiểm ở lượt trước.

Trước sửa, hồ sơ QAStone đã có tm.elem_id 4 nhưng chưa có điểm tm.skill_slot ở lần đo đầu. Khi đăng nhập lại thì có ô 1. Core xử lý trực tiếp thao tác ở bệ, nên không chạy bước tạo ô và vẽ HUD của nghi thức datapack. Đã đặt ô 1 sau khi lưu và trừ linh hồn thành công, gọi hàm vẽ HUD nếu người chơi không tắt HUD và không có cảnh báo ưu tiên. Hướng dẫn của cả bốn nghi thức đã đổi sang giữ Shift, cuộn chọn rồi bấm F khi vẫn giữ Shift.

Thử thứ tự phím trên tài khoản test. Khi đang giữ Shift, cuộn từ ô 3 trở lại 1. Nhấn F hai lần thấy hồi chiêu giảm từ 356 xuống 344 tick, sách vẫn cầm ở tay chính. Gửi F trước Shift thì sách chuyển tay. Đây là giới hạn khi máy chủ nhận F trước trạng thái cúi.

Sau sửa, chạy máy thử thứ hai với dữ liệu riêng. Gói Action Bar 89 trong lần kết nối đầu có đúng biểu tượng hệ, ô 1 đang chọn, ô 2 và 3 sẵn sàng. Đối chiếu ký tự với font skill_hud trong resource pack và kiểm tra có đủ tệp PNG. Đây là kiểm tra dữ liệu gửi tới client, chưa đánh giá hình ảnh trên màn hình. Nhật ký có cảnh báo dịch chuyển nhanh của client thử và lỗi truy vấn phiên bản Paper từ bên ngoài.

- [x] Bốn hồ sơ khi chưa có tag hoàn thành giữ nguyên linh hồn và hệ 0. Sau khi có tag, trừ một linh hồn và chọn ô 1, SQLite ghi đúng hệ. Đăng nhập lại vẫn đúng hệ.
- [x] Gradle chạy 72 kiểm thử thành công. check_v4_player và validate đạt.
- [x] Cầm gậy thường, giữ Shift và dùng F, cuộn sang chiêu tiếp rồi lặp lại. Gậy vẫn cầm trên tay. Số tick hồi còn lại khi đo khoảng 1,5 giây sau mỗi lần bấm được ghi dưới đây. Chưa đo sát thương hoặc phạm vi từng chiêu.

| Hồ sơ | Hệ | Ô 1 | Ô 2 | Ô 3 |
|---|---|---:|---:|---:|
| QAFlame | Hỏa | 90 | 250 | 429 |
| QATide | Thủy | 170 | 370 | 330 |
| QAStone | Thổ | 371 | 290 | 170 |
| QAGale | Phong | 330 | 210 | 249 |

### Đo tác dụng 12 chiêu trên Paper 26.3

Máy health-qa, bốn hồ sơ đã liên kết. Dùng sân thử Y 250, mục tiêu bò NoAI không giáp có 100 máu. Đặt mục tiêu cách 4 khối, riêng khiên là 2 khối kèm một mũi tên đang ở trên không. Đọc máu sau khoảng 0,85 giây, riêng Hơi Thở Rồng 2,3 giây. Số đo gồm mọi nguồn mất máu đến thời điểm đọc, không dùng làm sát thương cơ bản hay tổng sát thương kéo dài.

Các lượt gửi Shift và F sau khi dịch chuyển liên tục có lần không kích hoạt chiêu. Chưa xác định nguyên nhân. Để đo tác dụng độc lập, đặt lại hồi chiêu và gọi skill_cfg_trigger với mã 11–13 trên đúng hồ sơ. Bảng này không xác nhận độ ổn định của phím sau khi dịch chuyển.

| Hệ | Ô 1 | Ô 2 | Ô 3 |
|---|---|---|---|
| Hỏa | Mất 7 máu | Mất 7 máu | Mất 12 máu sau tụ lực |
| Thổ | 13 mốc tường, không còn mốc sau 6 giây | 8 mốc và mất 10 máu | Mất 9 máu và chậm |
| Thủy | Mất 7 máu và chậm | Kháng cự II, mũi tên biến mất | Mất 6 máu, đẩy 2,4 khối |
| Phong | Kháng cự II, mũi tên biến mất, đẩy mục tiêu 1,2 khối | Lướt 7 khối, tăng tốc và rơi chậm | Mất 5 máu, đẩy 2,8 khối |

Hỏa và Thổ đo trước bản vá, Thủy và Phong đo lại sau khi reload ZIP. Các thay đổi chỉ tác động đến dò nước và đẩy mục tiêu.

- [x] Dò nước cũ bỏ sót nguồn ngay bên cạnh ở 103 249 104 khi người chơi đứng 104.5 250 104.5. Đã đổi từ lấy mẫu cách quãng sang duyệt đủ các cột trong bán kính ngang 6, giữ nguyên bốn độ cao từ -2 đến +1 và dừng tại nguồn đầu tiên. Thử trên sàn hai lớp để tránh nước chảy xuống dưới. Nhận các độ lệch (-1,0), (6,0), (4,4), loại (6,1), (7,0). Nước còn nguyên sau kiểm tra.
- [x] Phong từng không đẩy hoặc làm mục tiêu tụt từ Y 250 xuống 249,199. Đã đẩy theo phương ngang, kiểm tra dọc đường từng 0,4 khối ở chân và đầu. Khi chắn kính ở Z 110, chiêu 3 Thủy và Phong giữ mục tiêu ở Z 108,5, không xuyên tường. Chưa thử sinh vật cỡ lớn hoặc góc chéo.
- [x] Kiểm tra ZIP bằng check_v4_player và validate. Không có lỗi hoặc cảnh báo từ validate.

- [x] Thử lại bằng gói phím trên bản mới. Đặt ô và xóa hồi chiêu bằng lệnh, chờ 0,8 giây sau dịch chuyển, giữ Shift 0,5 giây rồi đọc trạng thái cúi trước khi gửi F. Cả 12 lần đều đang cúi, vào hồi chiêu và giữ gậy trên tay chính. Đây là khoảng chờ của kịch bản thử, chưa đo thời gian chờ tối thiểu. Không kết luận lỗi bấm nhanh đã hết.
- Log direct ghi lần đo bằng lệnh trước sửa, impact ghi Thủy và Phong sau sửa, radius ghi phạm vi nguồn nước trên nền hai lớp. Log second và retry là hai lần thử bằng phím. Trong log đo, Test failed với truy vấn đếm mũi tên hoặc khối tạm nghĩa là không tìm thấy thực thể tương ứng.

### Cổng End 12 mắt trên Paper 26.3

Client giao thức QAPortal ở Survival, có hiệu ứng hỗ trợ. Cấp từng mắt bằng loot, gửi gói tương tác tay chính tới đúng interaction của khung. Không gọi hàm mở cổng thủ công. Đo chuyển động bằng tọa độ item_display. Chưa đánh giá hình ảnh trên màn hình.

- [x] Vòng thử Y 250. Lắp Old Eye lần hai không tăng số mắt, vật phẩm vẫn trên tay. Với 11 mắt vẫn còn một ô trống, cổng đóng. Sau mắt thứ 12 có 12 biểu tượng chuyển động, đúng từng loại, một tâm quỹ đạo và 9 khối cổng. Dịch chuyển tới tâm trong Overworld, trò chơi đưa người thử sang The End ở 100.5 49 0.5, còn 20 máu.
- [x] Xóa khối cổng chính giữa ở vòng thử. Hiệu ứng và tâm quỹ đạo được dọn, 8 khối cổng còn lại vẫn tồn tại. Đã dọn riêng các khối đó bằng lệnh.
- [x] Bản 67f9625, seed 1100994573130129320. Dùng locate stronghold, đọc dữ liệu chunk để tìm phòng tự sinh. Tâm 1357 -20 853. Cả 9 ô là cave_air. Lắp đủ 12 mắt có hoạt ảnh nhưng kết thúc không có khối cổng nào. Thêm cave_air và void_air vào bước mở cổng, giữ nguyên khối đặc. Bổ sung kiểm tra f_29 trong validate.
- [x] Sau khi nạp bản vá, đợi quét lại đủ 12 khung ở đúng phòng cũ. Cấp lại mắt bằng lệnh vì lượt lỗi đã tiêu hao mắt. Không can thiệp khối trong phòng. Sau 11 mắt cổng vẫn đóng. Sau mắt thứ 12, kiểm từng ô được 9/9 end_portal và 12/12 mô hình khớp mắt đã lắp. Người thử từ Overworld sang The End ở 100.5 49 0.5, 20 máu. Hai vòng thử dùng tổng cộng 16 loại mắt khác nhau.
- [x] Kiểm tra validate và check_v4_player đều đạt. Bản vá không hoàn lại mắt đã tiêu hao trước đó. Các dòng Test failed trong log đếm là điều kiện không thỏa, ví dụ chưa có tâm quỹ đạo trước khi lắp đủ mắt.

### Túi phụ kiện · QABag trên Paper 26.3 build 220

Dùng hồ sơ Survival mới trên health-qa, keep_inventory=false. Client giao thức gửi gói dùng vật phẩm, Shift + nhấp, đóng cửa sổ và hồi sinh. Kiểm tra trạng thái qua hành trang, max_health và bảng curios_slots của SQLite. Không chỉnh dữ liệu SQLite.

- [x] Nhấp phải mở cửa sổ Túi phụ kiện. Shift + nhấp liên tiếp sáu món ở ô 27–32 đã lưu đúng head, necklace, ring, belt, hands và boots. Gậy và khăn cùng loại với ô dây chuyền đã đầy vẫn ở hành trang.
- [x] Tháo Trái Tim Pha Lê thì còn năm hàng và máu tối đa giảm từ 24 về 20. Đeo lại thì về 24. Thử khi túi đồ đầy bằng 2240 đá và một hộp, tim vẫn ở ô dây chuyền. Sau khi bỏ đá, tháo được đúng một tim.
- [x] Đeo lại rồi dùng kill khi cửa sổ còn mở, hồi sinh đủ sáu món. Hai hộp ở lượt đầu gồm hộp khởi đầu và hộp cấp thử. Xóa một hộp, kiểm tra đúng một trước và sau lần chết tiếp theo.
- [x] Ngắt kết nối ngay sau khi tháo tim khi chưa đóng túi. Vào lại có một tim trong hành trang, năm hàng SQLite và máu tối đa 20. Đeo lại đủ sáu món.
- [x] Rút ngắn ba dòng mô tả ở loot và công thức. Kiểm tra hai nguồn trong ZIP có cùng mô tả, mã vật phẩm và dữ liệu tùy chỉnh. Hộp mới trên Paper có hướng dẫn Shift + nhấp và đeo lại được tim. Đồ đã phát trước đó có thể vẫn hiện mô tả cũ.
- Paper cảnh báo watchdog trong lúc reloadResources. Lệnh đến trễ nên bỏ lượt bấm khi cửa sổ chưa mở, thử lại sau reload. Không đánh giá độ dễ đọc bằng mắt ở lượt này.

### Chọn tộc và cây nghề trên Paper 26.3 build 220 · ea4f96a

QAClass kết nối qua giao thức Minecraft trên máy chủ nội bộ. Dùng lệnh trigger từ console với tư cách người chơi, gọi trực tiếp hàm xử lý khi chạy hàng loạt. Có dữ liệu loot thay thế trong môi trường thử.
- [x] Chọn Nhân loại (3), thử chọn lại 8 vẫn giữ 3. Chọn Kiếm Sĩ, thử đổi nghề khi chưa đặt lại bị chặn. Thiếu nút trước hoặc thiếu điểm đều không mua được.
- [x] Cấp thử 17 lần, giới hạn 15 điểm. Cả 15 nhánh của 5 nghề đều chặn nhảy thẳng lên bậc 4. Mua tuần tự 60/60 nút có đúng tag, thành tựu và điểm theo giá khai báo trong gói. Mua lại nút đầu không mất thêm điểm.
- [x] Đặt lại từng nhánh xóa tag và thành tựu. Nhánh cuối giữ đến khi đăng nhập lại, còn asn_vs_4 và 6 điểm dư, 9 đã dùng. Thử mua nút 101 của nghề khác không mất điểm. Đặt lại hai lần vẫn có 15 điểm, chuyển sang nghề 2 vẫn giữ tộc 3.
- [ ] Kiểm tra trực quan bố cục cây, chữ, thao tác bấm và hiệu ứng chiến đấu từng nút bằng client đồ họa.

### Ba lô cầm tay bậc I · Paper 26.3 build 220

QAClass dùng client giao thức trên máy nội bộ, kho 9 ô, keep_inventory=false. Gói thử có bảng loot thay thế cho các phụ thuộc còn thiếu.

- [x] Trước sửa, Shift + nhấp không cất được ba lô vào chính nó. Cất 17 kim cương, đóng mở và lấy đủ. Chết khi mở kho làm rơi ba lô. Cấp ba lô khác vẫn lấy được đủ 17.
- [x] Cất lại 17, ngắt kết nối khi đang mở kho, khởi động lại Paper với plugin mới. Rút đủ 17. Một số thao tác đến trước gói mở cửa sổ, đã chờ OPEN và thử lại.
- [x] Sau sửa, cất lại 17, dùng kill khi kho đang mở. Hồi sinh còn đúng một ba lô, đá đối chứng rơi. Kiểm tra vật phẩm trên đất chỉ thấy ba lô cũ từ lượt trước ở cùng tọa độ. Rút đủ 17, mở lại và thử rút ô đầu lần nữa vẫn có 17.
- [x] Gradle test và jar thành công, 72 bài qua. Thay JAR và khởi động lại server để áp dụng. Không tự cấp lại ba lô đã rơi trước khi cập nhật.
- [ ] Chưa xác nhận các bậc nâng cấp, chuyển trang, hình ảnh và thao tác kéo đồ bằng client đồ họa trong lượt này.

### Ba lô 9–180 ô và lỗi trừ nguyên liệu hai lần · Paper 26.3 build 220

- [x] Trước sửa, QAClass gửi hai lần nhấp bậc II trong cùng cửa sổ 2, trạng thái 6. Mất 16 sắt dù chỉ lên 18 ô, nhận hai cửa sổ mới. Đã chặn thao tác tiếp theo trên cửa sổ đã nhận giao dịch trong lúc chờ SQLite.
- [x] Sau sửa, QAPages thử bậc VI rồi III khi còn ở I, tiếp đó gửi cùng hai lần nhấp bậc II. Còn 8/16 sắt và chỉ mở một cửa sổ mới. Thao tác sai trước đó không khóa menu.
- [x] Nâng qua menu tới 180 ô, mẫu Hàng Hóa. Mỗi bậc III–V trừ đúng 8 vàng, 8 kim cương, 8 netherite tương ứng. VI trừ 3 sao Nether và 1 hộp Shulker.
- [x] Sau đóng mở kho, rút ngược từ trang 4 về 1 được đúng 13 củ dền, 12 khoai, 11 cà rốt và 10 táo. Rút đủ 13 ngọc lục bảo cất từ bậc I. SQLite ghi 180 ô và explorer_cargo.
- [x] Gradle test và jar thành công, 72 bài qua. Dùng client giao thức, lệnh cấp đồ và gói thử có loot thay thế. Chưa thử kéo chuột đồ họa, nâng bằng bàn chế tạo hoặc toàn bộ 11 mẫu.

### 11 mẫu ba lô và mô tả ngắn · Paper 26.3 build 220

- [x] QAPages có sẵn mẫu Hàng Hóa từ lượt trước. Khi thiếu la bàn phục hồi, chọn Bản Đồ không đổi mẫu. Cấp từng nguyên liệu riêng lẻ, mở thêm 10 mẫu, sau mỗi lần kiểm tra nguyên liệu hết, mã item_model khớp SQLite và dung lượng vẫn là 180 ô.
- [x] Khởi động lại Paper với JAR và datapack rút gọn mô tả. Mẫu Bắc Cực đang chọn và đủ 11 mẫu đã mở vẫn còn. Đổi qua 11 mẫu không cần cấp thêm nguyên liệu. Lần đọc đầu thiếu kết quả kiểm đếm do log đến muộn, chạy lại với thời gian đợi 2,5 giây.
- [x] Đọc minecraft:lore trên Paper cho ba lô mới từ loot và bậc VI sau đổi mẫu. Kiểm tra tĩnh mô tả loot khớp công thức, đường dẫn 11 mẫu tới model và PNG, Gradle 72 bài qua. Kiểm tra tính toàn vẹn ZIP và hai tệp đã chỉnh.
- [ ] Dùng client giao thức và bảng loot thay thế cho phụ thuộc thiếu. Chưa đánh giá bằng mắt hình ảnh, cỡ chữ hoặc thao tác chế tạo 3×3. Đồ cũ có thể giữ chữ cũ đến khi cập nhật hiển thị.

### Bàn 3×3 trên Paper 26.3 build 220

- [x] QACraft dùng gói tương tác khối và nhấp từng ô của container.crafting. Cấp nguyên liệu bằng lệnh. Nếu cầm ba lô, nhấp phải mở kho thay cho bàn nên đã chuyển ba lô vào hành trang trước khi thử.
- [x] Trước sửa, tạo bậc I rồi bọc 8 sắt cho ra scavenger_default nhưng SQLite vẫn 9 ô và menu vẫn I. Kết quả tùy chỉnh không có recipe đăng ký có thể chỉ phát InventoryClickEvent. Đã xử lý khi nhấp ô kết quả và kiểm tra ô giữa ở tick sau. Rút gọn dòng báo nâng cấp.
- [x] Sau sửa, làm lại từ rương và 8 da. Mỗi lần lấy kết quả còn một ba lô. SQLite lần lượt ghi 9, 18, 27, 45, 90, 180 ô trước khi mở kho. Dùng 3 sao Nether và băng xanh ở lần cuối, lưu và mở khóa nomad_frost. Menu hiện VI 180/180.
- [x] QAFull chỉ xem kết quả rồi Shift + nhấp khi hành trang có 2304 đá. Đợi một giây, chưa có bản ghi nâng cấp. Xóa đá và đóng bàn, còn 8 sắt và một ba lô bậc I.
- [ ] Chưa thử đóng bàn trong cùng tick với nhấp thất bại. Lượt này dùng client giao thức và gói thử có loot thay thế, chưa đánh giá hình ảnh. Bản sửa áp dụng cho lần chế tạo mới, chưa chuyển đổi dữ liệu lịch sử.

### Đóng bàn ngay sau Shift + nhấp · Paper 26.3 build 220

- [x] QAFull với 2304 đá. Trước sửa, gửi Shift + nhấp kết quả rồi đóng bàn trong cùng lần ghi của client giao thức. SQLite từ chưa có bản ghi lên 18 ô dù hành trang đầy. Đóng bàn cũng làm trống lưới nên chỉ kiểm tra ô giữa ở tick sau là chưa đủ.
- [x] Đã kiểm tra ô trống ngay khi Shift + nhấp. Thử lại bằng QARapid với 2304 đá. SQLite không ghi nâng cấp. Ba lô và sắt rơi trên sàn khi đóng bàn. Sau khi dọn đá và gom đồ rơi về nhân vật bằng lệnh, kiểm đếm đủ 8 sắt và 1 ba lô bậc I.
- [x] Đối chứng với 2240 đá, còn một ô trống. Cùng thao tác, SQLite lưu 18 ô, còn đúng 1 ba lô bậc II và hết sắt. Gradle 72 bài qua.
- Giới hạn của phép thử là không đo tick xử lý từng gói trên server. Không tự sửa dữ liệu bậc đã lưu trước bản vá.

### Thứ tự phím và hồi chiêu trên Paper 26.3 build 220 · a6a2b11

- [x] QAGale hệ Phong, Sinh tồn. F hai lần đổi gậy và táo rồi trả về vị trí cũ. Giữ Shift rồi F dùng ô 3. Bấm thêm F ba lần khi giữ Shift, đồ giữ nguyên, hồi chiêu từ 272 xuống 244 tick. Thả Shift rồi F đổi tay khi còn 217 tick.
- [x] Gửi liền Shift xuống, F, Shift lên vẫn dùng ô 3. Đảo thứ tự để F đến trước Shift thì đổi tay. Shift + cuộn + F từ ô 3 chuyển sang ô 1 và dùng chiêu 1.
- [x] Bật Shift kép, cúi hai lần không kèm hướng dùng chiêu 1. Tắt bằng trigger 21 thì cả ba hồi chiêu vẫn bằng 0. Đăng nhập lại vẫn tắt, Shift + F dùng ô 3, còn 273 tick lúc đọc. Đã bật lại theo trạng thái ban đầu.
- Dùng client giao thức, đặt ô và xóa hồi chiêu giữa các ca độc lập bằng lệnh. Trong log, d là nhấn Shift, u là thả, f là đổi tay, w là cuộn. Test failed ở phép kiểm tra táo tay phụ là kết quả mong đợi khi táo ở tay chính hoặc khi kiểm tra tag tm.tap_off chưa có. Lượt đầu bị ngắt do thiếu sàn, đã chạy lại từ đầu. Chưa đo độ trễ bàn phím vật lý.

### Hồi chiêu trên HUD thu gọn · Paper 26.3 build 220

- [x] QAGale hệ Phong, client giao thức. Trước sửa, Shift + F dùng ô 3 còn 269 tick nhưng tm.elem_cd_sec bằng 0 và gói actionbar báo sẵn sàng. HUD thu gọn đọc tm.elem_cd_until cũ.
- [x] Chuyển sang bộ đếm riêng của ô đang chọn, thêm số ô ở trạng thái sẵn sàng. Sau khi nạp lại datapack, gói ô 3 hiện 14 giây với 272 tick. Chọn ô 1 bằng lệnh, ô 1 sẵn sàng dù ô 3 còn 226 tick. Quay lại ô 3 thấy 6 giây với 115 tick.
- [x] 12/12 phép thử trên ba ô cho kết quả 0, 1, 1, 2 giây với 0, 1, 20, 21 tick. Chế độ 32 giữ nhiệt độ và khát. Đăng nhập lại ở chế độ 31 giữ đúng ô 3. Khôi phục 30 nhận gói biểu tượng.
- Đã loại các lượt ngắt kết nối do thiếu sàn đứng. Kiểm tra gói actionbar bằng cách gọi hàm hiển thị trực tiếp, chưa đo độ dễ đọc trên client đồ họa. ZIP phát hành đã đối chiếu hai hàm với mã nguồn.

### Client đồ họa 26.3 và gói tài nguyên hợp nhất

- [x] Minecraft 26.3 chạy Vulkan llvmpipe trên Cloud Desktop, kết nối Paper nội bộ bằng QAGale. Dùng lệnh gọi Zephyra tại sàn thử, dịch chuyển nhân vật, mở dialog và đổi HUD. Ảnh F2 1180×812, GUI Scale 2.
- [x] Gói cũ trong thư mục tải xuống có 428 cảnh báo Missing textures in model (345 bộ phận boss, 33 động vật và 50 từ cnk), 49 Missing texture references, 4 Unresolved texture references và 8 lượt cảnh báo cho 4 đường dẫn không hợp lệ. Đây là số dòng log, không phải 428 boss. Zephyra đã có màu trên bản trước.
- [x] Dùng lại tài nguyên bản V4 mới hơn trong out/boss_v4, đóng gói với atlas vật phẩm bổ sung texture entity và ánh xạ cnk_entity. Loại tên đường dẫn không hợp lệ khỏi ZIP. Sau mở lại client cả bốn nhóm cảnh báo trên đều về 0. Kiểm tra 79 sprite trong ZIP. Vẫn có cảnh báo minecraft:end_of_frame và kết nối dịch vụ trực tuyến khi thử offline.
- [x] Ảnh Phong-26.png cho thấy Zephyra xanh trắng viền vàng, ba ô trên thanh đồ, ô 3 viền vàng. Skills-26.png hiển thị đủ chữ và các nút. Hai nhãn màu xám có độ tương phản thấp. HUD thu gọn hiển thị Ô 3 Sẵn sàng.
- [ ] Chưa nhìn trực tiếp mọi boss, động vật hoặc kiểm tra ở mọi cỡ giao diện. Ảnh sân thử không chứng minh vị trí sinh tự nhiên.

### QAGale · Paper 26.3 · 1180×812 · GUI 2
- [x] Dùng dialog show mở hai trang. Skills-contrast.png xác nhận chữ trắng trên nút HUD thu gọn và về nhật ký. Hướng dẫn Shift + cuộn, Shift+F dùng chiêu và F đổi tay hiện đủ.
- [x] Warrior-26.png hiện Kiếm Sĩ với 3 cột × 4 bậc và 3 nút dưới. Mô tả Ý Chí Thép che một phần hàng kế khi rê chuột. Chưa bấm học trong lượt này.
- [x] Nhấn L và bấm thẻ sách khi chưa chọn nghề, không cấp thành tựu bằng lệnh. Tree-26.png hiện Chức nghiệp. Khung chỉ hiện một phần cây và ba nhánh kiếm dùng cùng biểu tượng, khó phân biệt.

### QAMap · người vẽ bản đồ và cửa hàng Ribbit · Paper 26.3

- [x] Gọi NPC tại 305.5 250 307.5 bằng hàm spawn của datapack. Villager nghề cartographer bậc 3, một thân, không thấy text_display hay item_display gần NPC. Thử bằng gói tương tác của client giao thức.
- [x] Trước sửa, nhận một bản đồ và bấm 4 lần vẫn một. Chuyển bản đồ sang tay phụ rồi bấm 3 lần thì có hai bản. Đã bổ sung kiểm tra weapon.offhand trong mã nguồn và bộ sinh datapack. Sau reload và đăng nhập lại, các lượt bấm lặp ở tay phụ vẫn chỉ có một bản.
- [x] Lấp 34 ô trống còn lại bằng andesite, bấm hai lần. Không tạo vật phẩm rơi, client nhận nhắc để trống một ô. Dọn andesite và bấm lại nhận đúng một bản đồ.
- [x] Trên sân thử, dùng lệnh tạo hai frog mang tag Ribbit và dữ liệu nghề. Mở cửa hàng bằng gói tương tác, giao dịch qua các ô cửa sổ. 12 mảnh thạch anh tím còn 9 sau khi lấy một Maraca. Shift + nhấp hai lần ở Ngư Dân còn 1 mảnh và nhận 16 cá hồi chín. Mở lại với 1 mảnh, nhấp thường và Shift + nhấp không đổi số lượng.
- [ ] Chưa kiểm tra địa hình sinh Ribbit, model gắn trên thân và toàn bộ mặt hàng. Việc nhận bản đồ thay thế khi người chơi bỏ bản cũ ra khỏi túi và tay phụ vẫn được phép.

### Làng Ribbit tự sinh · QAMap · Paper 26.3 build 220

- [x] Locate tại -352 ~ 2432. Marker làng -337,5 64 2418,5. Có 5 nghề với 14 HP mỗi NPC. Gần làng đếm 5 thân, 10 tay, 10 chân và 3 dụng cụ. Kiểm tra tên model trong ZIP. Khi dỡ chunk và tải lại, cả 5 UUID không đổi, có thêm một ô che dạng hoa cúc tạm thời. Mở được Ếch Thương Nhân và Ếch Ngư Dân trước và sau khi quay lại bằng gói tương tác ở Creative.
- [x] Đứng tại -337,5 95 2418,5, ngoài bán kính hoạt ảnh 28 khối. Trước sửa, vị trí thân thương nhân đứng yên qua hai mẫu cách nhau 4 giây trong khi NPC di chuyển, sai lệch từ 0,845 lên 2,783 khối. Core cập nhật mô hình sinh vật mỗi 9 tick từ ngoài bán kính chi tiết đến 64 khối, chia thời điểm theo mã thực thể. Trong bán kính chi tiết vẫn là 3 tick. Âm thanh ban nhạc chỉ phát gần.
- [x] Sau build 72 test đạt, khởi động lại với JAR mới. 16 mẫu ở cùng điểm xa có 11 vị trí mô hình khác nhau, sai lệch lớn nhất quan sát được 1,131 khối. Lại gần vẫn 5 UUID cũ, 28 phần, mở lại được cả hai cửa hàng.
- [ ] Đo dữ liệu entity trên Paper bằng client giao thức. Chưa đánh giá bằng mắt độ mượt hoặc chi phí khi có nhiều người. Ngoài 64 khối với cấu hình mặc định, mô hình vẫn tạm ngừng cập nhật.

### G01 · Cổng Linh Giới · QAGate · Paper 26.3 build 220

- [x] Dùng client giao thức, dịch chuyển đến đền tự sinh ở Overworld. Nhấp cổng 55.5 84 201.5 ở Survival. Với 0 hoặc 2 mảnh vẫn khóa. Mở 4 rương khác nhau đặt bằng lệnh trên sân thử với bảng loot minecraft:chests/simple_dungeon. Mở lại rương đầu giữ tiến độ 1. Rương thứ 4 giữ 3 điểm và đúng một mảnh mỗi loại.
- [x] Nhấp khi đủ mảnh tiêu cả ba và lưu tm.sr_gate_open = 1. Nhấp lần nữa vào Linh Giới 0.5 110 0.5. Dùng lệnh đến gần cổng về 23.5 86 153.5 ở Heart of Spirits. Nhấp trở lại 55.5 84 199.5. Lượt tiếp theo không cần nộp lại.
- [x] Trước sửa, trigger tm_spirit set 4 trong Overworld đưa người chơi từ 61.5 89 211.5 về tọa độ cũ. Sau sửa giữ nguyên vị trí, nút về vẫn chạy trong Linh Giới.
- [x] Trước sửa, lần vào tiếp theo xóa khối andesite 2 111 2 do fill air 5 × 5 × 4. Sau sửa, lần thử nhấp ngay khi trở về chưa chuyển chiều nên loại khỏi kết quả. Lượt lặp lúc 03:27:08 xác nhận đúng chiều, giữ cả hai khối tại 2 111 2 và 0 110 0, nơi đến nâng lên 0.5 112 0.5. Đã dọn các khối thử.
- [ ] Chưa đi bộ giữa hai cổng, chưa kiểm tra đủ mọi loại rương.

### G01 và Shift+F sau đổi chiều · Paper 26.3 build 220 · b43538d

- [x] QAGate chờ thấy thực thể cổng mới rồi gửi nhấp sau khoảng 0,1–1,2 giây. Khi client giao thức thiếu player_loaded, 0/8 lượt đầu qua cổng. Cả 8 đều qua khi nhấp lại sau vài giây. Khi gửi player_loaded đúng thứ tự, 8/8 qua ngay lần đầu. Đã kiểm đếm gói gửi thực tế vì cờ bật trong kịch bản ban đầu chưa gửi gói.
- [x] QAGale xen kẽ Linh Giới và Overworld. Sau dịch chuyển, Shift+F ô 3 thiếu xác nhận tải được 0/4, có xác nhận được 4/4 (271 tick còn lại). Cả 8 lượt đều giữ gậy và táo đúng tay. Đây là lỗi mô phỏng tải thế giới của client thử nghiệm. Không cần đổi thời gian chờ trong datapack.
- [x] Bốn nhân vật Survival, đặt ô và xóa hồi chiêu bằng scoreboard, gửi Shift xuống → F → nhả Shift bằng client giao thức. Nền đá tại 104 249 104 và nước tại 103 249 104. Cả 12 ô bắt đầu hồi. Số tick còn lại khi đo theo thứ tự ô 1/2/3 là Hỏa 111/271/431, Thủy 191/391/351, Thổ 391/311/191, Phong 351/231/271. Đọc sau khoảng 0,45 giây, riêng Hỏa 3 sau 1,45 giây. Đây là số đo kích hoạt, chưa đo đủ sát thương và hình ảnh.
- [x] Đối chứng khi dưới chân là không khí và không có nước gần đó, Hỏa 2, Thủy 1/3 và Thổ 1/2/3 đều giữ hồi chiêu ở 0.
