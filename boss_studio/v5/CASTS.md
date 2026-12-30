# Hiệu ứng thi triển V5 · 16 boss, 74 chiêu

Mốc tích hợp là `eb60e2c`. Phần chiến đấu giữ quyền chọn chiêu, khóa hướng, xác định vùng trúng, phát âm thanh và tính HP. Phần dựng thêm 74 file Blockbench, 270 bộ phận và 36 atlas cho các đợt 3 và 4. Mỗi chiêu gọi ba hàm `begin`, `tick`, `clear`. Có tối đa 6 bộ phận hiển thị thêm trong một lượt. Một số chiêu dùng chung cách tạo hình và đường chuyển động. Đã dựng riêng hoạt ảnh thân cho 26/74 chiêu. 48 bản nháp còn lại dùng chuyển động V4.

[Tiến độ từng chiêu](TIEN_DO.md) · [Bảng ảnh bản nháp ban đầu](casts.png) · [Kịch bản](CHIEU.md) · [Nguồn model](../../models/vfx)

## Fair Challenger · 011–014

[Động tác và kích thước](../../tools/v5_challenger.py) · [Bộ dựng](build_challenger.py) · [Kiểm tra khớp](../../tests/check_v5_directed.py) · [Kịch bản Paper](../../tests/build_v5_cast_probe.py)

Fair Challenger dùng quyền trượng và bài tây. Mỗi chiêu có một dấu hiệu khác nhau, từ bàn tay tung miện tới động tác kéo đối thủ vào sàn đấu. Các ảnh dưới đây dựng từ ma trận và texture của gói thử. Hướng tính theo tư thế lúc mở chiêu, sát thương ghi trước giảm trừ của người chơi.

### 011 · Trảm Vương Quyền

![Vệt chém vàng đỏ quét qua hình quạt trước mặt](challengerroyalcleave.jpg)

Tay trái hất vương miện ở t8. Mặt nạ ngước lên, thân vặn về phía tay cầm trượng. Miện rơi vào tay ở t14. Sau tiếng bắt miện, lưỡi sáng quét ngang ở t18, đánh 8 HP trong cung 130° phía trước, tầm 4,5 khối trên nền phẳng. Bước qua cạnh bên của hình quạt hoặc ra sau lưng. Vệt đỏ và tia vàng tan dần, vạt áo theo đà xoay rồi hạ xuống ở t44.

### 012 · Đâm Phán Quyết

![Đường caro, đòn đâm và con dấu sáp tách làm đôi](challengerjudgmentthrust.jpg)

Boss chào đối thủ, khuỵu gối, dồn trọng tâm lên chân trước. Hai nửa dấu sáp khép ở t18. Ngay sau đó boss lao 2 khối nếu đường và điểm đáp an toàn. Mũi kiếm phép nối theo trượng ở t20. Né ngang khỏi làn caro rộng 1,5 khối, dài 6 khối. Dải đánh gồm 12 đoạn liền nhau, dừng ở vật cản trên trục giữa. Mỗi người chỉ mất tối đa 9 HP cơ bản trong lượt. Kiếm tan, trượng rút về, chân trụ duỗi lại ở t48.

### 013 · Cán cân lệch

![Đĩa đen có quả nặng đập xuống dấu X, đĩa trống nâng lên](challengerscale.jpg)

Hai tay làm đòn cân. Đĩa có quả nặng nhấc cao, xích bật tiếng ở t18 rồi đĩa đập xuống ô vuông 3 × 3 ở t22, đánh 7 HP. Tâm dấu X cách boss 5 khối về trước và 3 khối về bên phải của boss. Sang ô có dấu ✓ hoặc bước ra ngoài cạnh đỏ. Đòn cân đung đưa hai lần rồi thu lại ở t46. Boss hạ chân và thu tay ở t50.

### 014 · Sàn đấu danh dự

![Hai cờ trắng giới hạn lối đi giữa các vòng dây siết](challengerduel.jpg)

Sau màn cúi chào, boss dựng hai cờ trắng, đóng trượng xuống rồi vẫy tay gọi đối thủ. Đứng trong làn rộng 3 khối phía trước boss hoặc áp sát dưới 1,8 khối. Mỗi tiếng chuông đánh một vành khác nhau.

| Tick | Khoảng cách từ chân boss |
|---|---|
| 28 | 4,0–5,8 khối |
| 36 | 2,8–4,6 khối |
| 44 | 1,8–3,6 khối |

Lần trúng đầu đánh 8 HP và kéo tối đa 1 khối về tâm nếu đường trống và có nền đáp. Hai nhịp còn lại không kéo hay tính sát thương lần nữa cho cùng người. Boss dang tay giải tán sàn, thu cờ ở t56 và về thế đứng ở t68.

**Đã kiểm tra trên Paper 26.3 build 220.** Thử 37 vị trí với bò ở hướng 90° và 37°, gồm hai cạnh quạt, khe giữa các đoạn đâm, tường, nền khuyết, bốn phía của cân và hai biên cổng. Các mặt phẳng cắt dùng phép thử khoảng cách xấp xỉ với sai số dưới 0,01 khối trong vùng đánh. Trên sàn thử, boss lao từ X 12,5 tới 10,5. Hộp trúng đi theo và giữ vị trí sau khi hủy. Bốn lượt chạy hết và bốn lượt hủy đều sạch. Danh sách âm báo khớp tài nguyên 26.3 cục bộ.

**Chờ client.** Cần kiểm tra góc nhìn sát trượng, khả năng đọc dấu trên tuyết, nội suy khi lao và phản ứng kéo khi người chơi đang chạy. Phép thử bằng bò không đo sát thương sau giáp hoặc cảm giác điều khiển.

## Tam Tỷ Phù Thủy · 007–010

[Động tác và tọa độ](../../tools/v5_coven.py) · [Đạo cụ](build_coven.py) · [Đối chiếu bản đóng gói](../../tests/check_v5_directed.py) · [Thử trên Paper](../../tests/build_v5_cast_probe.py)

Kaidaia điều khiển bốn chiêu V5. Sau khi xuất hiện, Malificaia và Sylvanaia vẫn dùng AI và chiêu V4 riêng. Ảnh dưới đây dựng từ model. Trong game, lệnh âm thanh dùng các âm có sẵn của Minecraft. Tâm sát thương cao 1 khối, cách Kaidaia 6 khối về phía trước. Bán kính trên sàn dưới đây áp dụng khi chân mục tiêu cùng cao độ với chân boss.

### 007 · Gọi Tam Tỷ

![Kaidaia đọc sách, hai chị em hiện ra từ hai cổng](witchsummonsisters.jpg)

Kaidaia mở sách, gọi bằng tay cầm trượng rồi xoay người sang tay cầm bình. Tiếng lật trang báo cổng trăng hồng bên phải ở t18 và cổng bướm xanh bên trái ở t32. Hai điểm cách trục giữa 3 khối, tiến về trước 2,5 khối. Sách khép ở t36. Lượt mở đầu này không gây sát thương.

Cả hai điểm dùng hướng lúc mở chiêu. Bốn góc phải có nền thuộc `v4_floor` và đủ chỗ cho thân phù thủy. Cổng bị chắn hoặc đã có chị em tương ứng trong 32 khối thì bỏ qua lần gọi đó. Trên Paper, khi quay 90° tại (9,5 · 94 · 10,5), hai chị em hiện ở (7 · 94 · 7,5) và (7 · 94 · 13,5). Thử chắn đầu cổng không sinh quái. Ép lại chiêu vẫn chỉ có ba phù thủy.

### 008 · Lọ Độc Nguyền

![Bình có dấu đầu lâu rời nút bần, sắp vỡ trong dấu độc](witchhexpotion.jpg)

Kaidaia nghiêng vai, hất bình khỏi tay trái ở t14. Nút bần văng riêng, thủy tinh vỡ tại t26. Mục tiêu trong cầu bán kính 2,4 nhận 6 HP sát thương cơ bản và Độc I trong 2 giây. Rời dấu xanh quá 2,18 khối tính từ tâm trên sàn. Vũng còn lại đến t42 chỉ là hiệu ứng. Kaidaia hạ tay và về thế nghỉ ở t52.

### 009 · Nghi Lễ Hắc Ám

![Ba chân nến đồng bùng lửa quanh tâm xanh trống](witchcovenritual.jpg)

Kaidaia nâng trượng, đánh lửa ba ngọn nến ở t6, t12 và t18 rồi giáng xuống ở t24. Vành cầu từ 2 đến 4,8 khối đánh 8 HP một lần. Trên nền phẳng, đứng trong vòng xanh cách tâm dưới 1,73 khối hoặc ra ngoài 4,70 khối. Nến tắt lần lượt, ngọn cuối biến mất ở t44, thân trở về tư thế ban đầu ở t56.

Trong lúc thử đã hạ Malificaia ở t14. Vành lửa vẫn xuất hiện đúng ở t24. Sau lượt, model và marker của Malificaia đã được dọn, Sylvanaia còn sống.

### 010 · Lời thề song ảnh

![Kéo bạc cắt qua gương xanh, sợi chỉ hướng đến gương hồng](witchmirrordebt.jpg)

Hai tấm gương xoay mặt, tiếng kéo vang trước mỗi nhát 2 tick. Kaidaia xoay vai đánh dấu xanh ở t26, đổi tay cắt dấu hồng lệch 2 khối sang trái của boss ở t32. Mỗi vùng là một cầu bán kính 1,8 khối, tương ứng khoảng 1,50 khối trên nền phẳng. Lùi ra khỏi cả hai dấu. Mục tiêu ở chỗ giao chỉ nhận một lần 7 HP cơ bản. Kéo thu về ở t42, thân và mũ ổn định ở t58.

**Chờ client 26.3.** Cần thử sát thương và Độc I trên người chơi Sinh tồn, kiểm tra khả năng nhìn hai dấu khi đứng sát gương, độ sáng của vòng xanh và tiếng báo giữa lúc cả ba phù thủy cùng ra chiêu.

## Royal Guard · 004–006

[Thân và vùng đánh](../../tools/v5_guard.py) · [Mô hình hiệu ứng](build_guard.py) · [Kiểm tra từng khớp](../../tests/check_v5_directed.py) · [Kịch bản Paper](../../tests/build_v5_cast_probe.py)

Ảnh dựng từ bản thử. Lệnh khóa hướng theo lính gác lúc mở chiêu. Mỗi vùng là hợp các hình cầu bán kính 0,95 khối có tâm cao 0,7 khối. Bề ngang dưới đây ước lượng cho mục tiêu đứng cùng cốt nền. Nhảy hoặc đứng trên bậc có thể làm thay đổi biên trúng.

### 004 · Đâm Thương Hoàng Gia

![Cánh thép bung ở đầu thương, trên làn xanh lúc t16](guardspearthrust.jpg)

- **t0–12** Rút vai phải, ép cán về hông, giữ khiên chắn sườn. Hai vạch xanh và mũi tên chỉ hướng đâm. Ống bọc trượt theo chính đầu giáo trên tay.
- **t14–20** Tiếng vút đi trước cú đâm. Tại t16, chớp sáng và hai cánh thép cùng chạm gần (0 / 1,01 / 5,21). Tám tâm đánh từ 1,5 đến 5 khối, cách nhau nửa khối, nối kín làn rộng khoảng 1,2 khối. Tối đa 8 HP.
- **t22–42** Thu cán, gập cánh, nhấc giáo thẳng đứng. Tua giáo và áo choàng trễ theo tay.
- **Paper** Đầu làn, khoảng giữa cũ ở 3,75 khối và cuối làn cùng trúng. Mục tiêu lệch 0,8 khối, sau lưng hoặc quá tầm giữ nguyên máu.

### 005 · Tường Khiên Phalanx

![Ba mặt khiên khóa thành hàng ở bước thứ hai](guardphalanxwall.jpg)

- **t0–18** Kéo khuỷu trái, đóng khiên, mở hai cánh quanh bản lề. Ba vạch ngang báo ba điểm dừng. Vương miện ở giữa và chốt ngọc giúp đọc hướng tiến.
- **t20 / 26 / 32** Mỗi tiếng kim loại nặng đánh dấu một bước tới 2 / 3,5 / 5 khối. Hàng khiên rộng khoảng 5 khối. Mỗi nhịp có thể đẩy 1 khối theo hướng tiến. Tổng sát thương cả lượt tối đa 6 HP.
- **t34–54** Tháo chốt, khép cánh, hạ tấm giữa và thu chân. Đường đẩy kiểm tra bốn góc, ba độ cao và bốn khoảng cách. Nếu vướng tường hoặc thiếu nền tại đích thì bỏ dịch chuyển.
- **Paper** Mục tiêu quay ba hướng khác nhau đều bị đẩy về trước theo hướng khiên. Một mục tiêu đi từ 2,5 đến 5,5 khối qua ba nhịp, chỉ mất 6 HP. Đã thử thêm vào muộn, ngoài cánh, sau hàng, tường chắn và hụt nền.

### 006 · Cắm cờ giữ đất

![Cờ đỏ đuôi én và hàng giáo ngược về phía lính gác](guardbannerpin.jpg)

- **t0–18** Tiếng chuông báo dấu thập cách 6 khối. Tại t12, cờ gập rời đầu giáo, cán vươn dài khi bay. Viền cam và mũi tên chỉ hướng đánh ngược.
- **t20–24** Cờ chạm đất ở t20. Hai phần vải mở lệch nhịp. Giáo đỏ trồi từ đầu hẹp về phía lính gác. Tại t24, 21 điểm trong sáu hàng tạo hình nêm mở rộng từ 5 về 1,5 khối. Tối đa 8 HP. Qua sau cờ hoặc bước ra khỏi viền để né.
- **t26–54** Giáo hạ trước, đuôi cờ gập sau. Thu cán và xóa marker ở t48. Lính gác trả giáo về tư thế nghỉ.
- **Paper** Hai đầu cánh gần lính gác, giữa nêm và đầu hẹp đều trúng. Mục tiêu ngay sau cờ ở 6,05 khối và hai mục tiêu ngoài nêm không mất HP. Với góc 90°, marker cách điểm neo đúng 6 khối.

Đã ép đủ ba chiêu trên Paper 26.3, kiểm tra lúc kết thúc và hủy riêng từng chiêu. 11 tình huống kiểm tra cơ chế dùng bò thay bộ chọn người chơi Sinh tồn. Còn chờ client để xem độ rõ của vạch trên nhiều loại nền, tiếng báo, cảm giác đẩy, tầm nhìn sát khiên và HP sau giáp.

## Mimic · 001–003

[Chuyển động thân](../../tools/v5_mimic.py) · [Mô hình hiệu ứng](build_mimic.py) · [Kiểm tra hình học](../../tests/check_v5_directed.py) · [Thử trên Paper](../../tests/build_v5_cast_probe.py)

Các ảnh dưới đây dựng từ model và ma trận của bản thử. Khoảng cách tính theo hướng khóa lúc mở chiêu, tính bằng khối. Bán kính dùng khoảng cách 3D từ chân mục tiêu. Mỗi chiêu chỉ ghi nhận một lần trúng trên cùng mục tiêu.

### 001 · Quất Lưỡi

![Đầu móc vừa chạm vùng xa ở tick 16](mimictonguelash.jpg)

- **t0–12** Rương nghiêng nắp, cuộn ba đốt lưỡi sang một bên. Hai vệt nhớt hồng báo hai điểm cách rương 3 và 6 khối.
- **t14–18** Tiếng phóng móc báo cú quất. Dải cơ nối đúng đầu lưỡi. Móc vàng khép lại sau khi kiểm tra ở t16, cao 1 khối, bán kính 1,4, tối đa 7 HP. Tường kín chặn cú đánh.
- **t18–42** Tiếng thu dây đi cùng móc rút về và giọt nhớt văng ra. Người trúng có thể bị kéo 1,5 khối. Đường kéo kiểm tra bốn góc ở ba độ cao và bốn khoảng cách. Bậc chắn hoặc điểm đáp thiếu nền sẽ hủy kéo.
- **Paper** Hai mục tiêu trước rương cùng mất 7 HP và dịch chuyển đúng 1,5 khối. Hai bên, sau lưng và khoảng giữa hai vệt đều an toàn. Đặt tường chặn cả sát thương lẫn kéo. Khi chỉ có bậc thấp hoặc hố tại đích, mục tiêu vẫn mất máu và đứng nguyên.

### 002 · Nhảy Vồ Ngoạm

![Rương và chân cùng lao xuống khóa thép ở tick 22](mimicleapingchomp.jpg)

- **t0–12** Rương khóa nắp, dồn chân sau. Lỗ khóa trên sàn cách rương 4 khối. Hai má sắt nâng dần hàng răng ngà.
- **t14–24** Rương bật lên, mở nắp trên đỉnh quỹ đạo, rồi sập hàm cùng tiếng gỗ vỡ. Đánh một lần tại t24, cao 0,9 khối, bán kính 2,2, tối đa 9 HP.
- **t26–50** Dăm gỗ và đinh tán văng ra, nắp kẹt rồi bật ngược. Vồ hụt phát tiếng đứt xích và đặt hồi thế 24 tick.
- **Paper** Khi quay 90°, vùng nhận đòn của thân đi từ (4,5 / 90 / 8,5) đến (0,5 / 90 / 8,5), về vị trí đầu sau đòn và sau khi hủy. Zombie điều khiển vẫn ở điểm neo. Đã kiểm tra riêng trúng, hụt và bộ đếm hồi thế.

### 003 · Mưa tiền giả

![Hai đồng mắt xanh dựng nanh, ba đồng mồi rơi nằm ở tick 20](mimiccointrap.jpg)

- **t0–16** Rương hắt năm đồng xu theo quạt. Ba tiếng kim loại nối nhau khi xu xoay. Hai vòng xanh dưới đất báo bẫy, lệch trái và phải 2,5 khối, cách rương 5 khối về trước.
- **t18–26** Ba đồng lỗ vuông rơi nằm. Hai đồng có mắt xanh dựng đứng, phát tia lửa rồi cắn tại t22 trong bán kính 1,5, tối đa 6 HP. Nanh rút và hai điểm đánh bị xóa tại t26.
- **t28–54** Đồng có nanh tan trước, đồng mồi biến mất sau. Rương nhìn lần lượt sang hai bên rồi hạ nắp. Không tạo vật phẩm nhặt được.
- **Paper** Hai mục tiêu tại bẫy mất 6 HP mỗi con, ba mục tiêu ở đồng mồi giữ nguyên máu. Có đúng hai marker khi đáp và không còn marker sau khi rút nanh.

Đã ép cả ba chiêu trên Paper 26.3 và kiểm tra riêng lúc kết thúc và hủy giữa chừng. Tám tình huống dùng bò thay bộ chọn người chơi ở các nhánh xét trúng. Còn cần chơi bằng client để xác nhận góc nhìn, tiếng động, độ sáng, va chạm trên nền dốc và sát thương sau giáp.

## Warped Mosco · 072–074

[Hoạt ảnh](../../tools/v5_mosco.py) · [Bộ dựng](build_mosco.py) · [Kiểm tra từng điểm](../../tests/check_v5_directed.py) · [Kịch bản Paper](../../tests/build_v5_cast_probe.py)

Hình dựng ngoài game. Tọa độ ngang tính bằng khối sang trái và về trước từ góc nhìn của boss. Lệnh xét trúng theo khoảng cách 3D. Mỗi người nhận sát thương tối đa một lần trong cả lượt của từng chiêu.

### 072 · Kén rơi

![Mosco thả kén thứ ba khi kén thứ hai chạm đất](moscolarva.jpg)

Mosco xoay bụng, nhấc chân và phóng ba kén theo đường chéo. Kén chạm đất ép dẹt, bốn đầu tơ bật lên. Chạy ngang khỏi hàng dấu tơ. Tâm đánh cao 1 khối. Mỗi lần đáp xét bán kính 1,8 khối, tối đa 7 HP và làm chậm II trong 1 giây. Tơ còn lại trên nền không đánh thêm.

| Tick | Trái | Trước | Phản ứng |
|---|---|---|---|
| 22 | −3 | 6 | Kén đầu vỡ, bụng bật ngược |
| 32 | 0 | 8 | Kén giữa chạm nền, bầu cuối rời bụng |
| 42 | 3 | 10 | Kén cuối ép dẹt, Mosco quay đầu về trước |

- [x] Paper ghi nhận đúng ba vị trí, đường kính dấu tơ 3,6 khối. Ba mục tiêu trúng có hiệu ứng làm chậm, mục tiêu ngoài vùng không bị ảnh hưởng. Hủy ở t32 và đánh hết đều dọn sạch.
- [ ] Xem kén từ phía người chơi, kiểm tra thời lượng làm chậm và quỹ đạo dưới trần thấp.

### 073 · Cắt gió

![Hai lưỡi và vệt gió quay trong khi mũi tên đứng yên](moscorotor.jpg)

Mosco thu chân, vặn ngược lấy đà rồi quét hai lưỡi cánh. Theo mũi tên xanh vào tâm dưới 3 khối hoặc theo mũi tên vàng ra ngoài 5,2 khối. Cả vành đánh ở t24, t28, t32, t36, t40 và t44, tối đa 8 HP. Không đứng giữa hai lưỡi để né. Vệt gió nhấc lên khi phanh, cánh hạ và thân trở lại tư thế ban đầu ở t66.

- [x] So hướng quay của cả hai lưỡi với thân ở sáu nhịp đánh. Paper ghi nhận hai đường kính 6 và 10,4 khối. Mục tiêu đứng trong vành qua sáu nhịp chỉ bị tính một lần. Dọn sạch khi kết thúc và hủy ở t34.
- [ ] Quan sát độ mượt ở 20 TPS trên client khi đứng sát cánh và kiểm tra mũi tên trên nền sáng.

### 074 · Chích hút

![Ngạnh kim chạm điểm xa tại t28](moscosiphon.jpg)

Mosco rút vòi rồi phóng kim ở t28. Bước ngang khỏi hai dấu cách boss 4 và 7 khối, tâm cao 1 khối, bán kính 1,6 khối, tối đa 10 HP. Trụ đặc chắn được kim. Trong số người bị chích, chỉ người gần nhất trong 8 khối giữ dây. Boss hồi 1 HP ở từng mốc t36, t44, t52 nếu dây vẫn nối. Khi mất mục tiêu, có vật chắn hoặc người đó vượt 8 khối, đường hút và bầu sáng tắt. Dây đã đứt sẽ không tự nối lại.

- [x] Sửa trường hợp người đứng gần nhưng không trúng đòn vẫn khiến boss hồi máu. Kiểm tra lại người trúng theo mã boss và lượt đánh mỗi hai tick. Dùng đường dò cách nhau 0,4 khối từ độ cao 1,35 đến gần mắt. Các khối thuộc `#trip_monogatari:v4_clear` cho dây đi qua.
- [x] Paper xác nhận hai ngạnh chạm (0, 1, 7), trượt thì tắt bầu và giọt truyền. Hủy ở t26 và đánh hết đều dọn sạch.
- [ ] Kiểm tra trong trận nhiều người, nhất là người bơi, bò, đăng xuất và đứng sát cạnh trụ. Phép dò theo ô khối có thể khác hình va chạm của hàng rào hoặc bậc thang.

| Kịch bản trên Paper, máu ban đầu 60,5 HP | Số mục tiêu trúng | Máu sau cùng |
|---|---|---|
| Giữ dây đến hết | 1 | 63,5 |
| Trượt, vẫn có người ở gần | 0 | 60,5 |
| Mục tiêu chạy ra 9 khối rồi quay lại | 1 | 60,5 |
| Dựng trụ sau nhịp đầu rồi bỏ đi | 1 | 61,5 |
| Trụ chắn ngay lúc phóng kim | 0 | 60,5 |
| Trúng hai mục tiêu, người gần hơn chạy xa | 2 | 60,5 |

Các trường hợp trên chạy nhánh chiến đấu trong gói với bộ chọn đổi sang bò thử. Không dùng số liệu này để suy ra HP thực mất của người chơi có giáp.

## Warped Mosco · 069–071

[Chuyển động](../../tools/v5_mosco.py) · [Dựng hiệu ứng](build_mosco.py) · [Kiểm tra hình học và từng tick](../../tests/check_v5_directed.py) · [Bài thử Paper](../../tests/build_v5_cast_probe.py)

Ảnh dựng ngoài game. Ba chiêu dùng chung tư thế nghỉ của Mosco. Vùng tương tác đầu bám theo thân bay, còn thực thể giữ máu đứng tại điểm xuất phát. Lệnh đo khoảng cách 3D. Mỗi mục tiêu nhận sát thương tối đa một lần trong lượt.

### 069 · Vồ Đập Trọng Lực

![Mosco hạ cánh vào giữa hai vòng, đá văng lên](moscopounceslam.jpg)

Mosco chùng chân rồi vỗ mạnh hai cánh trước. Khi bụng nhấc lên, chọn chỗ sâu trong vòng xanh hoặc ra hẳn ngoài 5,5 khối. Tâm đáp nằm trước boss 5 khối, tâm xét trúng cao 0,5 khối. Hai đợt chung mức trần 9 HP.

| Tick | Chuyển động | Vùng trúng |
|---|---|---|
| 8–22 | Gập sáu bàn chân, vọt lên và chúi đầu | Chưa gây sát thương |
| 24 | Chân bung ra, đá vỡ quanh tâm | Từ 2 đến 5 khối |
| 30 | Cánh ép xuống, đỉnh sóng dâng ngoài mép | Từ 3 đến 5,5 khối |
| 38–60 | Vỗ cánh lùi về, đặt chân xuống | Hết vùng trúng |

- [x] Paper ở góc 90° ghi nhận đường kính trong và ngoài lần lượt 4/10 và 6/11. Thử thêm ở 0°, hủy trên không đưa đáy vùng tương tác đầu từ Y 95,0064 về 90,8.
- [ ] Xem trên client từ tâm vòng và sát mép khi nền dốc.

### 070 · Phun Tia Huyết Tương

![Giọt huyết tương ở vùng thứ ba, phía đã quét qua tắt dần](moscohemolymphspray.jpg)

Một giọt đỏ tích ở vòi. Mosco nghiêng người và phun từ phải qua trái theo góc nhìn của boss. Bốn vùng có bán kính 2,6 khối, tâm cao 1 khối. Né bằng cách áp sát hoặc băng qua phía vừa tắt. Sát thương tối đa 7 HP. Tia thu ở t40 và thân hạ xuống trước t58.

| Tick | Sang trái | Về trước |
|---|---|---|
| 18 | −3,86 | 4,60 |
| 24 | −1,45 | 5,82 |
| 30 | 1,45 | 5,82 |
| 36 | 3,86 | 4,60 |

- [x] Đối chiếu gốc tia với đầu vòi sau khi Java làm tròn góc. Paper trả đúng bốn vị trí của giọt. Mục tiêu thử ở vùng chồng chỉ mất 7 HP.
- [ ] Xem độ liền giữa vòi và tia khi client nội suy, nghe hướng phun.

### 071 · Cuồng Huyết

![Cú đầu bên dấu một chấm, dấu hai chấm báo trước nhánh kế tiếp](moscobloodfrenzy.jpg)

Hai bầu huyết dưới ngực đập lệch nhau bốn tick. Mosco lao đến dấu một chấm ở t32, phanh bằng cánh rồi lùi qua đáy chữ V và lao vào dấu hai chấm ở t46. Hai tâm cùng cao 1 khối, cách 6 khối về trước và lệch 3 khối sang hai bên. Tránh hai dấu bán kính 2,5 khối. Hai vệt cắt tan trước khi thân trở về mốc xuất phát ở t84.

- [x] Sửa trường hợp chỉ cú thứ hai trúng mà boss không hồi. Kiểm tra bằng mục tiêu thử trên Paper với máu ban đầu 60,5 HP. Trượt cả hai còn 60,5 HP. Chỉ trúng cú sau hoặc trúng cả hai mục tiêu đều đạt 62,5 HP. Mỗi mục tiêu trúng mất 11 HP.
- [ ] Xem dấu một và hai chấm khi đứng dưới cánh, kiểm tra hồi máu trong trận nhiều người.

Đã ép riêng cả ba chiêu trên Paper và kiểm tra dọn sạch khi kết thúc hoặc hủy giữa chừng. Khi hủy ở góc 90°, vùng tương tác đầu trở về (9,1 / 90,8 / 8,5) với boss tại (11,5 / 90 / 8,5).

## Forsaken · 066–068

[Hoạt ảnh thân và tọa độ đòn](../../tools/v5_forsaken.py) · [Mô hình](build_forsaken.py) · [Kiểm tra từng điểm](../../tests/check_v5_directed.py)

Ảnh dựng ngoài game. Các cặp tọa độ bên dưới tính theo số khối sang trái và về trước từ góc nhìn của boss khi khóa hướng. Lệnh đo khoảng cách trong không gian 3D. Dấu trên nền thể hiện bán kính rộng nhất. Mỗi người có thể trúng tối đa một lần trong cả lượt của một chiêu.

### 066 · Dội âm

![Thoi sáng đã chạm lăng kính và bật qua hai đầu vàng](forsakenecho.jpg)

Forsaken móc tay vào lõi, rồi phất cổ tay phóng thoi sáng. Đầu và cánh xoay theo góc bật. Hãy né hai cặp vạch theo thứ tự xanh rồi vàng. Tường không cản đòn.

| Tick | Dấu hiệu | Tâm đánh ở độ cao 1 khối |
|---|---|---|
| 12–18 | Lăng kính nghiêng, nghe tiếng gió rít | Chưa gây sát thương |
| 20 | Thoi chạm lăng kính, pha lê ngân | (0, 5) và (0, 9) |
| 30 | Thoi bật chéo, đầu vàng vỡ | (3, 7) và (6, 5) |
| 34–52 | Tia tắt, lăng kính thu lại và vai hạ | Hết vùng trúng |

- [x] Bán kính 1,6 khối tại mỗi đầu tia, tối đa 6 HP. Paper ghi nhận thoi ở (0, 1, 9) và (6, 1, 5) đúng t20 và t30. Hủy ở t20 hoặc đánh hết đều dọn sạch.
- [ ] Thử né giữa hai đầu tia và sát lăng kính trong client.

### 067 · Chuông mồi

![Chuông nứt và chuông đồng có quả lắc tại t26](forsakenbell.jpg)

Hai tay nâng hai chuông trên giá tách rời. Từ t12 chuông đồng ngân nhẹ và hiện vòng cam. Cánh tay phải giật xuống khi quả lắc văng chéo. Rời vòng trước t26. Chỉ chuông đồng ở (4, 6) đánh ở mặt đất, bán kính 3,2 khối, tối đa 8 HP. Chuông xám ở (−4, 6) đứng yên và rụng mảnh vỡ lúc t42. Hai giá thu lên trước khi boss về thế ở t62.

- [x] Trên Paper, boss ở (6,5 / 90 / 6,5) quay 90°. Hai tâm ở (0,5 / 90 / 10,5) và (0,5 / 90 / 2,5). Đường kính vòng khi đánh là 6,4 khối. Ép chuông hai lần chỉ còn hai marker. Đổi ngay sang Dội âm, hủy lúc t24 hoặc đánh hết đều dọn sạch.
- [ ] Thử đứng dưới từng chuông, kiểm tra âm thanh định hướng và độ rõ của quả lắc trong client.

### 068 · Chôn tiếng động

![Bàn tay đá trồi lên ở cuối đường nứt](forsakenburial.jpg)

Forsaken cắm tay trái xuống đất, tay phải kéo dọc đường nứt. Bước ngang ra ngoài các dấu trước khi chúng trồi lên. Bốn vùng có tâm cao 1 khối, bán kính 1,8 khối, tối đa 9 HP cho cả chiêu.

| Tick | Vật trồi lên | Tâm trên nền |
|---|---|---|
| 24 | Hai phiến đá tách ra | (0, 3) |
| 30 | Xương sườn khép xiên | (0, 5.5) |
| 36 | Đốt ngón đội đất | (2.5, 7.5) |
| 42 | Cổ tay đẩy bàn tay lên | (4.5, 9.5) |

- [x] Paper ghi nhận bốn vị trí và thời điểm trên. Bàn tay đổ xuống ở t52, không gây sát thương thêm. Cổ tay chìm trước khi boss đứng thẳng ở t68. Hủy ở t44 hoặc đánh hết đều dọn sạch.
- [ ] Kiểm tra chênh cao trên nền dốc và khả năng nhận ra điểm cuối khi đứng dưới bàn tay.

## 065 · Bóng Tối Vực Thẳm

![Nhật thực và hai vùng trú trong lần quét thứ nhất, hình dựng ngoài game](darkness.jpg)

Forsaken nâng một mặt trời đen lên trên đầu. Hãy đứng gần tâm của một trong hai dấu xanh ở phía trước boss cho đến khi đợt thứ ba đi qua. Hai vùng trú có bán kính 2,2 khối và cách boss lần lượt 6 và 10 khối. Đường viền bát giác nằm trong tiết diện vùng an toàn trên mặt phẳng. Chênh lệch độ cao làm giảm phạm vi trú thực tế.

| Tick | Tín hiệu | Bán kính tính từ boss |
|---|---|---|
| 34 | Tay trái hạ, viền lửa mở ra | 8 khối |
| 46 | Tay phải quét ngang, đá mọc xiên | 11,5 khối |
| 58 | Hai cánh giật xuống, mặt trời vỡ và nền nứt | 14,5 khối |

- [x] [Chuyển động](../../tools/v5_darkness.py) và [mô hình](build_darkness.py) chạy một lượt. Dùng chung tọa độ với lệnh xét trúng. Một người chỉ nhận sát thương tối đa một lần trong cả lượt, mức gốc 11 HP.
- [x] Thử trên Paper ở hướng 90°. Ba đợt có hệ số ngang 16, 23 và 29 tại t34, t46 và t58. Mốc giữa hai dấu xanh giữ ở 8 khối. Sáu bộ phận biến mất sau khi đánh xong và khi hủy sau đợt đầu.
- [ ] Xác minh tầm nhìn trong client và lượng máu mất khi đứng ở tâm, mép và ngoài vùng trú.

## 064 · Vồ Bóng Tối

![Móng chạm đất ở t26, hình dựng ngoài game](pounce.jpg)

| Tick | Chuyển động và cách né |
|---|---|
| 0–14 | Mắt xanh mở trên nền cách 6 khối. Forsaken co chân, nghiêng vai và gập cánh. |
| 16–24 | Boss bật tới khi mắt khép. Chạy khỏi vòng đứt nét trước khi móng chạm đất. |
| 26 | Một lần xét trúng, tâm cao 0,8 khối, bán kính 2,2 khối, tối đa 9 HP. |
| 28–36 | Hai bên đá văng lệch nhịp. Ba vết cào tồn tại sau va chạm và không gây thêm sát thương. |
| 38–56 | Cánh đẩy thân lùi về chỗ cũ. Hồi chiêu 11 giây. |

- [x] [Hoạt ảnh](../../tools/v5_pounce.py) và [hiệu ứng](build_pounce.py) riêng. Chọn `ForsakenShadowPounce` trong `out/boss_v5_dev/models/forsaken_v5.bbmodel`.
- [x] Trên Paper, ép chiêu ở 0° và 90° kể cả sau khi một boss khác dùng biến UID. Ở t20, vùng tương tác tiến 1,5 khối và nhấc cao 1,3125 khối. Tại t26, thân tiến 3,625 khối, móng và điểm đánh ở phía trước. Vùng tương tác trở về khi kết thúc hoặc hủy. Thực thể giữ máu đứng tại chỗ để tránh dịch chuyển vào vật cản.
- [ ] Kiểm tra trong client ở địa hình dốc và khi cận chiến, gồm độ trễ giữa mô hình, vùng tương tác và phản hồi sát thương.

## 063 · Tiếng Thét Sóng Âm

![Forsaken ở tick 20, hình dựng minh họa ngoài game](screech.jpg)

*Hình dựng ngoài game. Sân, ánh sáng và góc máy dùng để xem chuyển động.*

| Tick | Dấu hiệu trong trận |
|---|---|
| 0–14 | Forsaken nghiêng đầu, kéo một vai ra sau và mở hai nhánh bên tai. Các vạch trên nền báo hai mép vùng nguy hiểm. |
| 16–18 | Hàm mở, thân chúi xuống. Một hàm nanh bằng sóng âm tách khỏi miệng và mở rộng tới mốc 6 khối. |
| 20 | Đầu sóng đến mốc 12 khối. Bốn vùng trúng cùng kích hoạt một lần, tối đa 8 HP trước giảm trừ. |
| 22–26 | Vạch báo tắt, đầu sóng và đuôi sóng tan ở phía xa. Không gây thêm sát thương. |
| 28–50 | Hàm khép, hai cánh hạ lệch nhịp rồi thân trở về tư thế ban đầu. |

Để né, chạy ngang ra ngoài hàng vạch trước tick 20. Bốn tâm cách boss 3, 6, 9 và 12 khối, cao 1 khối. Bán kính tương ứng là 1,8 / 2,8 / 3,6 / 4,4 khối. Vạch lấy mẫu tiết diện rộng nhất trên nền bằng. Mép xa có thể tới 16,4 khối. Lệnh đánh không kiểm tra tường chắn.

- [x] [Dựng thân](../../tools/v5_screech.py) và [hiệu ứng](build_screech.py) độc lập. Mở `out/boss_v5_dev/models/forsaken_v5.bbmodel` và chọn `ForsakenSonicScreech`. [File hiệu ứng](../../models/vfx/forsaken/forsakensonicscreech.bbmodel) chạy một lượt dài 36 tick.
- [x] Thử Paper bằng lệnh ép chiêu. Có 6 display khi bắt đầu. Tại t20, vị trí tương đối của đầu sóng là [0, 2, 12]. Kết thúc và hủy giữa chừng đều sạch.
- [x] Thử bộ chọn chiêu V5 trên Forsaken. Khi có lựa chọn khác, trọng số chiêu vừa dùng về 0. Khi chỉ còn chiêu thường vừa dùng, AI chờ hai lần, mỗi lần 12 tick. Với trọng số thử 10, ba lần kiểm tra liên tiếp cho tổng 0, 0, 10. Chiêu cuối vẫn bị chặn nếu vừa dùng.
- [ ] Chơi bằng client vanilla để kiểm tra tầm nhìn ở sát hàm, độ sáng, khả năng né ở mép vùng và số HP thực mất.

## Dựng lại

Tại gốc dự án, dùng Python 3.12 với thư viện trong `.agents/skills/minecraft-rpg-3d-modeling/requirements.txt`.

```sh
python boss_studio/v5/build_cast_props.py
python tools/build_boss_v5_dev.py --local
python tests/check_art_models.py
python tests/check_boss_v5_dev.py
python tests/check_v5_screech.py
python tests/check_v5_pounce.py
python tests/check_v5_directed.py
python tests/validate.py
```

Chạy `python tools/build_boss_v5_dev.py` khi có đủ hai resource pack bên ngoài trong manifest. Trong `out/boss_v5_dev/`, dùng một resource pack `boss_v5_dev_unified.zip` trên client và một datapack lõi `zzzz_trip_monogatari_26_3.zip` trên máy chủ thử có sẵn các gói phụ thuộc Trip. Không bật cùng lúc hai bản lõi V4 và V5. File `boss_v5_dev_local.zip` chỉ có tài nguyên Trip.

## Quy ước biên tập

- [Bảng SHOTS và bộ dựng](build_cast_props.py) ánh xạ ID sang hình, kiểu chuyển động và các điểm đặt. Mỗi điểm có tọa độ trái, trước tính theo khối và độ trễ tính theo tick so với `contact_tick`. Góc nhìn lấy từ boss khi bắt đầu. Kích thước 16 đơn vị Blockbench bằng một khối.
- Ví dụ, hai xu của Mimic ở trái ±2,5 và trước 5 khối tại t22. Hai chuông Forsaken đặt đối xứng, chuông thật rung và sáng. Sáu kiếm của Shogun lao xuống ở hai làn ngoài. Mưa kiếm vẫn dùng đòn lướt tiếp theo trong phần chiến đấu.
- [Trình biên dịch](../../tools/v5_cast_art.py) đọc các xương, xuất item model, giữ UID của boss và lượt thi triển, gửi tư thế trước 2 tick để client nội suy. Đạo cụ nằm tại gốc, dịch chuyển bằng ma trận. Đạo cụ không gây sát thương, không có loot và không thực hiện dịch chuyển người chơi.
- [x] Kiểm tra ngoại tuyến 74 file qua profile Java display, lấy mẫu độ cao ở 20 TPS, đối chiếu 270 đường dẫn item → model → atlas và 222 hàm thật trong ZIP. Đã cố định hạt giống tạo atlas theo tên boss để chạy lại không làm đổi màu ngẫu nhiên.
- [x] Sửa 20 hàm `hit_apply` có tiền tố macro sai, hạt xu của Mimic, màu flash thiên thạch và đăng ký `trip_monogatari:boss_lux_fire`. Loại sát thương riêng dùng hiệu ứng cháy và hệ số cố định. Không thêm vào nhóm bỏ qua giáp.
- [ ] Kiểm tra bằng client vanilla 26.3, đặc biệt hướng xoay, độ sáng trên tuyết và tầm nhìn ở sát boss. Các đòn nhiều nhịp cần so từng vùng gây sát thương với hình ảnh. Chưa nghiệm thu đủ 100 chiêu trong trận.

## Kiểm tra máy chủ Paper 26.3 build 220

Đã chạy trong thế giới thử trống, Java 25, không plugin, dùng bảng loot trống cho các cấu trúc bên ngoài bị thiếu. Không kiểm tra loot hay địa hình trong lượt này. Gói thử ban đầu có 22 hàm không nạp được. Lần khởi động cuối không có hàm bị từ chối. Việc kiểm tra phiên bản Paper và dịch vụ xác thực bên ngoài gặp lỗi kết nối.

Để tái hiện trên máy chủ thử dùng một lần, chạy `python tests/build_v5_cast_probe.py`, chép thêm `art_qa.zip` vào thư mục datapack rồi khởi động lại. Gói này tạo và xóa mục tiêu thử, chỉ dùng khi sân trống. Không phát hành gói này.

```mcfunction
forceload add 0 0
tick freeze
execute positioned 8 90 8 rotated 90 0 run function cast_qa:props
scoreboard players get #passed v5.hits
scoreboard players get #contact v5.hits
scoreboard players get #clean v5.hits
execute positioned 8 90 8 run function cast_qa:hits
scoreboard players get #damage v5.hits
scoreboard players get #once v5.hits
execute positioned 8 90 8 rotated 90 0 run function cast_qa:mosco
scoreboard players get #mosco v5.hits
execute positioned 8 90 8 rotated 90 0 run function cast_qa:siphon
scoreboard players get #siphon v5.hits
execute positioned 8 90 8 rotated 90 0 run function cast_qa:mimic
scoreboard players get #mimic v5.hits
execute positioned 8 90 8 rotated 90 0 run function cast_qa:guard
scoreboard players get #guard v5.hits
execute positioned 8 90 8 rotated 90 0 run function cast_qa:coven
scoreboard players get #coven v5.hits
execute positioned 8 90 8 rotated 90 0 run function cast_qa:challenger
scoreboard players get #court v5.hits
tick unfreeze
```

| Phép thử | Kết quả thực tế |
|---|---|
| Sinh, thử xóa sai lượt, kiểm tra UID và item | 270/270 bộ phận còn đúng |
| Hiện hoặc đã tắt đúng lịch khi chạm | 270/270 bộ phận |
| Xóa đúng lượt | 74/74 chiêu sạch |
| Gọi mỗi hàm gây sát thương hai lần cùng UID và lượt, truyền 3 HP lên bò thử | 20/20 có mất máu, 20/20 chỉ tăng bộ đếm một lần |
| Chạy lại nhánh đánh của 069–073 với bò thử thay cho bộ chọn người chơi Sinh tồn, đối chiếu máu và số lần đánh trúng | 7/7 tình huống đạt |
| Kiểm tra Chích hút, gồm đổi khoảng cách và dựng trụ tạm trong ô không khí | 6/6 tình huống đạt |
| Thử 001–003 với bò, tường và nền tạm trong vùng trống | 8/8 tình huống đạt |
| Thử 004–006 với bò, ba hướng nhìn, tường và bục tạm | 11/11 tình huống đạt |
| Thử 008–010 bằng bò ở tâm, hai phía của biên, chỗ giao và ngoài tầm | 12/12 đúng HP và hiệu ứng, đúng số lượt trúng |
| Thử 011–014 bằng bò với hai hướng quay, tường và nền tạm | 37/37 vị trí đạt, đúng số lần trúng |
| Ép 011–014, quay 90°, hết lượt và hủy giữa đòn | 4/4 dọn sạch ở cả hai cách kết thúc |
| Ép 007–010, quay 90°, hết lượt và hủy khi còn hiệu ứng | 4/4 dọn sạch ở cả hai cách kết thúc |
| Ép 004–006, quay 90°, hết lượt và hủy giữa đòn | 3/3 dọn sạch ở cả hai cách kết thúc |
| Ép 001–003, quay 90°, hết lượt và hủy giữa đòn | 3/3 dọn sạch ở cả hai cách kết thúc |

Các phép thử hàm trực tiếp không đo sát thương thực của từng chiêu lên người chơi, không xác nhận giao diện hay texture trong client.
