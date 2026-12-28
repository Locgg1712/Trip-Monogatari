# Boss V5 · Kịch bản cho dev

**PROPOSED • Paper 26.3 • 20 trận • 100 chiêu chính**. Đối chiếu [số đo V4](../../tests/SAT_THUONG_BOSS_V4.md). Đây là thông số thử nghiệm. Chỉ thay đổi cân bằng sau khi kiểm thử. [Danh mục 100 chiêu](CHIEU.md) · [Dữ liệu JSON](skills.json) · [Phần hình ảnh](MODEL.md).

Bắt đầu bằng 3 chiêu Lux ở dưới. Dùng vật thể tạm đúng kích thước cho tới khi có model. Dev sở hữu điều kiện ra đòn, tick, sát thương, lực đẩy, vùng an toàn và vòng đời thực thể. Người dựng model nhận các mốc này để căn chuyển động. Cùng dùng một vị trí gốc và một đồng hồ.

## Chọn chiêu ngoài dự đoán, né được bằng quan sát

Giữ mốc máu dùng trong V4. Cổng 1 mở ngay, 2 khi dưới 65%, U dưới 45%, 3 dưới 35%. Cổng 0 chỉ diễn một lần khi sinh. Đã mở thì giữ đến hết trận, kể cả hồi máu. Năm mini đơn và Tam Tỷ dừng ở pha 2. Chiêu cũ tiếp tục là ứng viên. Không ép tung tuyệt chiêu ở mốc máu.

- Mỗi lần hết nghỉ, xét tối đa bốn mục tiêu Survival còn sống trong sân. Dùng khoảng cách 3D cho Hullbreaker. Bỏ người vừa chết, đã ra ngoài hoặc chưa tải chiều. Ưu tiên người khác lượt trước khi có thể. Chốt một người rồi mới bốc chiêu.
- Lọc cứng theo cổng, hồi riêng, người thi triển còn sống, tầm tối đa, đường nhìn, đủ chỗ cho cơ thể, đường đi của vật thể và **một đường né thực sự đi được**. Không xuyên trần, tường hay đáy. Khi cần bề mặt, nước, nguồn âm hoặc vật thể mà không có thì loại. Các điều kiện hành vi như tụ nhóm, đứng lâu, bám lưng chỉ tăng ưu tiên. Khi solo vẫn phải có phương án.
- Với mỗi ứng viên, bắt đầu 10 điểm, cộng 10 khi khớp hoàn cảnh, cộng 5 nếu chưa dùng trong 3 lượt. Trừ 6 nếu vừa dùng cùng kiểu né. Giảm một nửa nếu trùng lượt áp chót. Làm tròn xuống, tối thiểu 1. Nếu còn lựa chọn khác, bỏ chiêu vừa ra. Không tung hai U liền, không xâu chuỗi hai đòn khống chế. Sau cú hất, cấm kéo, hất và khóa chân cùng nạn nhân cho tới khi tiếp đất an toàn + 40t.
- Bốc số nguyên đều từ 1 tới tổng trọng số một lần khi ra quyết định. Chọn khoảng cộng dồn chứa số đó. Ví dụ ba trọng số 20, 15, 10 tương ứng 1–20, 21–35, 36–45. Ghi UID, lượt, mục tiêu, ứng viên, điểm, số bốc và lý do bỏ chiêu trong chế độ thử. Hai trận có cùng lượng máu có thể diễn ra khác nhau.
- Nếu chỉ có chiêu vừa dùng, cho di chuyển 12t rồi xét lại. Sau hai lần chờ có thể dùng lại chiêu thường nếu hợp lệ và đổi góc hoặc mục tiêu trong giới hạn an toàn. Nếu rỗng, tìm lại vị trí, không bỏ qua CD. Đánh thường cũng phải tránh lúc báo đòn, thi triển hoặc hồi phục. Dùng nhịp nghỉ tối thiểu 16t sau đòn thường, 30t sau đòn diện rộng, 60t sau U. CD riêng chạy từ khi bắt đầu báo.
- Tại t0 lưu hướng, sàn, vùng tác động, lối thoát, thứ tự các đợt và mã lượt. Người chơi đổi hướng sau t0 không làm tâm đòn đổi theo. Hủy nếu sàn mất, trần bị xây chắn hoặc sân không còn người. Bị ngắt thì tắt mọi vùng đánh còn lại, cho 24t phản công. Chuyển pha khi đang thi triển phải kết thúc hoặc hủy sạch đòn cũ trước khi báo đòn mới.

### Ví dụ dùng cùng một mức máu

Lux còn 31% máu. Ba tình huống dưới đây kiểm tra khả năng thích nghi chứ không đặt trước thứ tự chiêu.

| Điều kiện | Ứng viên được ưu tiên | Lý do có thể thay đổi |
|---|---|---|
| Đứng phía sau, cách 6 khối, trần thấp | Đuôi Lò Rèn | Loại thiên thạch. Có thể đổi sang Phổi Tro nếu mục tiêu giãn khoảng cách trước lượt kế. |
| Hai người tách nhau 10 khối ngoài trời | Giẫm Thiên Thạch hai viên | Cần hai lối thoát. Khi vừa dùng chiêu này, ưu tiên phương án khác. |
| Đã có đá nguội, không ai đang bị khống chế | Đại Họa hoặc Mưa Thủy Tinh | Nếu U đang hồi, bỏ U. Nếu đá sắp tan, gia hạn khi khóa đòn hoặc mở khe rộng. |

Không xét lại điểm ưu tiên giữa hoạt ảnh. Với cú hất, giới hạn lực dù người chơi có nhảy hoặc đứng trên bậc. Nếu va chạm xảy ra đúng lúc bắt đầu tắt hiệu ứng, kiểm tra trạng thái bằng UID và số lượt trước khi trừ HP.

### Những chỗ bắt buộc đổi so với V4

1. [v4_ai.py](../../tools/v4_ai.py) đang ghép ba vị trí 1, 4, 2 bằng zip, dùng mode 3 cho nghỉ và nhận diện U bằng thời gian báo đúng 28t. Nối thêm chiêu vào cuối ROSTER sẽ mất chiêu. Tách mã chiêu, loại U, trạng thái và CD theo từng ID. Giữ bộ ánh xạ V4 cho tương thích. Thử bắt buộc chọn được cả chiêu thứ 8 của Lux.
2. [build_boss_v4.py](../../tools/build_boss_v4.py) sinh lệnh chọn và hit. Bổ sung lựa chọn có trọng số thay cho ưu tiên lần lượt. Vùng báo, vùng kiểm tra và chuyển động vật thể phải lấy từ cùng dữ liệu [v4_patterns.py](../../tools/v4_patterns.py). Với nhịp 2 tick, quét cả đoạn giữa hai vị trí để tránh lọt va chạm.
3. [build_shogun_trial.py](../../tools/build_shogun_trial.py) có bộ điều khiển riêng. Tắt tự nối lướt bắt buộc sau chém hụt, cho lướt vào tập ứng viên. Phản đòn chỉ xảy ra khi có đòn chính diện trong cửa sổ đỡ. Giữ chém thường ngoài 100 mã. Phối hợp với Core vì hiện phản đòn lấy 18 HP trong Java. Đừng áp thêm sát thương từ datapack lên cùng lần phản.
4. Tam Tỷ dùng đồng hồ điều phối chung. Gọi chị em lúc mở màn một lần, Malificaia dùng lọ độc, Sylvanaia niệm nghi lễ, Kaidaia giữ CovenStar phụ của V4 và khởi phát Song Ảnh. Khi thiếu người cần thiết thì hủy dây. Không để hai vùng nguy hiểm bít hết lối thoát. CovenStar và chém thường của Shogun không tính vào 100.
5. Datapack điều khiển trận. Mỗi vật thể đi kèm UID boss và số lượt, không chọn vật thể chỉ bằng khoảng cách gần nhất. Không thêm plugin model. Xóa display, marker, interaction và dấu hit khi hết hạn, boss chết, sân dỡ, người chơi rời hoặc lệnh hủy. Khi chunk tải lại, dọn vật thể không còn chủ trước khi tiếp tục. Không phá block, đặt lava thật, sinh TNT hay cho vật thể hiệu ứng rơi loot.

## Mẫu triển khai trước · Luxtructosaurus

### 01 · Giẫm Thiên Thạch · LuxMeteorStomp

**Mục tiêu** — thấy rõ khối thiên thạch bay xuống đúng chỗ đã báo. Đòn có cảm giác nặng ngay cả khi đứng ngoài vòng.

| Tick | Diễn biến | Phần dev kiểm soát |
|---|---|---|
| 0–8 | Nhấc chân phải, bụi dồn dưới móng, tiếng đá trượt trầm. | Khóa điểm sàn P tại chân mục tiêu cách boss 4–14 khối. Kiểm tra khoảng trời và đường thoát. |
| 8–20 | Chân giẫm xuống. Viền răng cưa cố định bán kính 3,5 xuất hiện, tâm có dấu cộng và bóng đen. | Cú giẫm mở màn không gây sát thương. Vòng trong thu dần về tâm tới t44. Viền ngoài giữ nguyên. |
| 20–42 | Tảng thiên thạch 3D xoay, đuôi khói dựng sau lưng, tiếng gió rít tăng dần. T36 phát hai tiếng gõ ngắn. | Dùng khoảng rơi H từ 8 tới 16. Tâm đá cao 1,1 + H × (1 − u²) với u = (t − 20)/24. Chừa 2,2 khối cho đường kính. Kiểm tra trần từ t0. |
| 44 | Đá chạm nền. Tiếng nổ đùng, chớp lõi trắng một nhịp, 6 mảnh bắn theo cung, bụi giãn ra ngoài. | Gây một hit 12 HP trong 2 khối, 7 HP ở vành tới 3,5. Ngoài viền 0. So khoảng cách ngang và chênh cao chân ≤2,5. Đá nguội chắn được tia từ tâm tới người. |
| 46–78 | Mảnh tắt, bụi tan, boss chống chân thở. | Không thêm hit từ bụi hay mảnh. Hết t78 dọn toàn bộ đạo cụ. |

Pha 3 có thể chọn biến thể hai viên khi có hai mục tiêu, hai tâm cách ≥9 và còn lối thoát. Báo cả hai từ đầu, viên thứ hai trễ 12t từ lúc tạo vòng tới khi nổ. Cùng giới hạn một hit mỗi người. Nếu trần thấp hơn 10,2 khối thì bỏ ứng viên hoặc chọn vị trí khác **trước** khi báo. Không tạo vụ nổ vô hình.

### 02 · Núi Lửa Phun Trào · LuxVolcanicEruption

- **t0–12** — Boss ghì cằm xuống, tấm lưng sáng dọc từ đầu tới đuôi. Một tiếng rền chạy dưới chân. Từ cằm vẽ khe chữ Y tới ba tâm cách boss 4, 7 và 10 khối. Khóa các tâm cách nhau ≥4,5. Chừa hai hành lang rộng 3.
- **t12–30** — Ba miệng đá phồng lên. Vành rạn bán kính 2 hiện một, hai, ba vạch tương ứng thứ tự phun. Khói phụt trước từng nhịp 6t, tiếng rít đổi cao độ.
- **t32, 44, 56** — Mỗi nhịp phun một cột dung nham cao 5 trong 8t. Va chạm trong hình trụ bán kính 2 gây 10 HP một lần. Tảng nóng văng lên rơi lại trong viền, không gây hit riêng. Nham chảy xuống mép bằng texture động, không đốt công trình.
- **Sau mỗi lần phun 12t** — Miệng co thành đá bazan nguội cao 2, rộng 2,4, viền trắng. Dùng kiểm tra đoạn thẳng với hộp che để chắn nhiệt và thiên thạch. Đá là vật che kỹ năng, người chơi vẫn đi xuyên được. Cho tồn tại 240t, tối đa 3 đá mỗi boss. Nếu đang che cho đòn đã báo, giữ đến hết đòn đó, rồi tan trong 12t.
- **Cách phản công** — Chạy giữa hai khe và vòng vào sườn lúc boss còn ghì đầu tới t98. Không buộc phải chờ Núi Lửa mới dùng được Đại Họa.

### 03 · Đại Họa Diệt Chủng · LuxExtinctionCataclysm

- **t0–16** — Boss dựng thẳng, mặt trời vỡ treo trên lưng. Âm nền ngắt một nhịp rồi vang ba nhịp trống. Khóa tâm O, bán kính 14 và hai khe đối diện rộng 50° mỗi khe. Hai dải mũi tên trắng chỉ lối thoát, giữ suốt lượt. Nếu không có đá nguội, mở khe lên 70°. Tâm bán kính 2 dưới thân không phải vùng trú.
- **t16–38** — Hai chân trước dang rộng. Cột tro hút lên cao, bụi đá nhấc khỏi nền. Kiểm tra cho từng người khoảng trống trên đầu và điểm đáp còn trong sân.
- **t40–54** — Hai chân đập xuống cùng lúc. Mép sóng nâng chạy từ O ra 14 khối trong 14t. Mỗi nhịp 2t quét vành từ bán kính cũ tới mới. Người trong khe hoặc sau đá không bị hất. Còn lại nhận 5 HP, hất thẳng lên khoảng 4–5 khối, không đẩy ngang ra ngoài sân. Dùng hiệu ứng bay lên ngắn có giới hạn, đo lại độ cao trên Paper. Nếu trần thấp, thay bằng khựng tại chỗ 6t. Không dịch chuyển xuyên khối.
- **t56–74** — Chuyển sang rơi chậm trước đỉnh quỹ đạo. Luồng nhiệt quét ngang ở t68, gây 9 HP trong vùng đỏ từ sàn tới cao 7. Ai đã trúng sóng được che khỏi lần sát thương thứ hai, để họ có thể quan sát quỹ đạo an toàn. Người còn lại có thể chạy vào khe hoặc nấp sau đá. Hai nhánh loại trừ nhau nên tối đa 9 HP mỗi người. Không cộng sát thương rơi.
- **t76–136** — Boss quỵ, lộ tim, cho 60t phản công. Dọn hiệu ứng theo UID, giữ bảo vệ rơi đến khi chạm đất. Không xóa hiệu ứng có sẵn từ nguồn khác. Không ném người vào dung nham, hố hoặc trần. Nếu không thể bảo đảm điểm đáp thì dùng biến thể khựng.

## Cách nghiệm thu

- [ ] Ép từng ID ngoài môi trường phát hành để kiểm tra hình học và nhịp. Chạy riêng 30 lượt bốc chiêu mỗi nhóm máu với 1 và 3 người, ghi lý do loại. Kiểm tra đủ 8 ID Lux có đường vào hợp lệ. Không bắt mọi lượt chơi có cùng thứ tự.
- [ ] Kiểm tra dưới và đúng các mốc 65%, 45%, 35%. Không lặp U, không khóa chân khi đang rơi. Ép ngắt, chết và dỡ chunk ở lúc báo, bay và nổ. Hai boss cùng loại sát nhau không lấy nhầm đạo cụ.
- [ ] Thiên thạch thử tâm, 2,1 và 3,6 khối, sau đá, dưới trần. Núi lửa thử cả ba mốc và đá nguội hết hạn. Đại Họa thử khe, trần thấp, bay lên, tiếp đất và bước khỏi khe sau sóng. Quay lại khi để hạt ở mức tối thiểu.
- [ ] Đo lượng HP mất ở Normal với 20 HP không giáp, Netherite và bộ RPG tương ứng. Ghi sát thương theo thời gian và sát thương rơi riêng. Giới hạn tổng mỗi người một lần thi triển, kể cả khi trúng nhiều vùng. Nếu có độc, trừ phần độc khỏi ngân sách bằng nhịp sát thương có kiểm soát. Không áp thêm độc gây vượt trần. Đòn vật lý vẫn hưởng giảm sát thương của giáp.
- [ ] Thử 1, 4 và 10 người. So sánh thời gian tick và số thực thể trước, trong, sau trận. Tắt bớt khói trang trí trước khi giảm độ rõ của cảnh báo. Xác nhận không còn đạo cụ, không nhân thưởng và hồi sinh theo quy tắc sân cũ.
