# Trip Monogatari · Đề xuất nâng cấp 20 trận boss

**PROPOSED · Bản duyệt 01 · Minecraft 26.3 · 20 trận, 22 model**

## Quyết định đề nghị duyệt

Làm trọn một trận **Shogun – Kiếm Thánh** trên Paper trước khi sản xuất đại trà. Người chơi phải nhận ra lúc nào nên né ngang, ngừng đánh hoặc tìm đường an toàn chỉ bằng tư thế và hiệu ứng trong game. Sau trận, họ phải giải thích được vì sao mình trúng đòn.

Phạm vi duyệt lần này gồm kiểm tra bản hiện hành, làm thử Shogun và đo kết quả. Giữ nguyên HP, sát thương đã khóa, phân hạng, phần thưởng, tiến trình, điều kiện triệu hồi và kiến trúc. Các ý tưởng cho 19 trận khác ở cuối tài liệu là hướng thảo luận. Chưa thay model đang phát hành.

## 1. Vì sao ưu tiên trận đánh trước khi làm lại toàn bộ ngoại hình

| Quan sát từ mã và tài sản gốc | Hệ quả cần kiểm tra khi chơi | Thay đổi đề xuất |
|---|---|---|
| 22 file có 264 clip. Bộ dựng gom hình thành 345 part hiển thị, dùng tư thế chung theo vai trò | Động tác đặc trưng có thể mất khi vào game | Chuyển từng clip cần thiết sang chuyển động của các part, kiểm tra bản dựng trong game cạnh bản Blockbench |
| 10 chiêu dạng đĩa, 7 vành khăn, 3 tia kèm vành, 1 đường kèm đĩa, 1 hình quạt | 17/22 đòn đặc trưng dựa vào một trong hai dạng tròn cơ bản | Đổi quyết định người chơi phải đưa ra. Giữ vòng cho đòn thực sự lan quanh boss |
| Nhánh hình quạt của Fair Challenger đang rơi vào xử lý hình tròn | Né ra sau vẫn có thể trúng | Tính góc, tầm, độ cao và đường nhìn từ cùng dữ liệu dùng để vẽ cảnh báo |
| Hồi chiêu cơ sở trong bảng đòn đặc trưng chỉ từ 7 đến 9 giây. Nhiều phase dùng chung buff và giảm hồi chiêu | Người chơi có thể lặp một cách né | Thêm điều kiện khoảng cách, lịch sử sử dụng, trạng thái phòng thủ và đòn nối riêng từng boss |
| Shogun gọi hiệu ứng kiếm rồi đánh toàn vùng 10 block, gây 18 sát thương và Weakness | Đứng giữa hai lưỡi kiếm vẫn bị trúng | Chỉ gây sát thương trong đường kiếm đã báo. Bỏ đòn tròn cũ khi bật chiêu mới |

Đây là nhận định tĩnh về nhánh đòn đặc trưng. Số liệu không bao gồm mọi đòn thường, AI của mob nền hoặc các cơ chế riêng đã có. Chưa có dữ liệu để kết luận người chơi thật sự chán ở trận thứ mấy.

## 2. Trận mẫu Shogun · Raid Tier 3 · 1.150 HP

Giữ mũ Kabuto, mặt nạ, khăn đỏ, giáp nhiều lớp và sáu kiếm của [bản V3.1](../boss_studio/shogun_v3/shogun_muramasa_v3_1.bbmodel). Vòng sau lưng đứng yên trong tuyệt kỹ. Phần thể hiện dưới đây là ý đồ chiến đấu, chưa phải kết quả đã chạy trong server.

![Khung hình phóng kiếm từ Blockbench](../boss_studio/shogun_v3/volley.png)

| Tình huống | Tín hiệu và hành động của Shogun | Người chơi đáp lại |
|---|---|---|
| Áp sát | Tay hạ xuống chuôi, chém đôi rồi dừng một nhịp | Né sang sườn, đánh khi vừa hết đòn |
| Mục tiêu giữ khoảng cách | Cư Hợp khóa một đường thẳng, lướt tới điểm đã báo và dừng trước vật cản | Né ngang sau khi đường chém hiện ra |
| Bị tấn công liên tục từ trước | Vào Thế Thủ, kiếm sáng và phát âm kim loại | Ngừng đánh, vòng ra sau hoặc chờ hạ kiếm |
| Sang giai đoạn hai | Có thể nối Cư Hợp sau đòn chém hụt. Vẫn có tín hiệu riêng trước khi lướt | Đọc tay kiếm thay vì phản công ngay |
| Mở tuyệt kỹ | Sáu kiếm rời vòng rồi phóng theo ba cặp, hai hành lang an toàn giữ nguyên | Chọn lối trước phát đầu, tránh cả ba đợt rồi phản công |
| Giai đoạn cuối | Thay đổi thứ tự đòn và vị trí tiếp cận, giữ nguyên thời gian báo nguy hiểm | Đổi vị trí, không cần đoán một đòn vô hình |

**Luật công bằng.** Chọn mục tiêu trong lúc chuẩn bị, chốt hướng trước khi vẽ vùng nguy hiểm. Không xoay đường kiếm theo người chơi sau khi đã báo. Không dùng Cư Hợp để đánh vào hành lang an toàn ngay lúc kết thúc tuyệt kỹ. Khi thiếu chỗ cho cả hai lối, đổi vị trí hoặc chọn đòn khác. Cảnh báo có hình dạng và âm thanh riêng để người chơi không phải phân biệt màu đỏ và xanh.

### Nhịp Huyết Phong Bão Kiếm

| Tick tương đối | Dự kiến hiển thị và xử lý |
|---|---|
| 0–27 | Chốt hướng, vẽ sáu làn và hai lối trống. Kiếm tách khỏi vòng. Chưa gây sát thương |
| 28, 31, 33 | Phóng lần lượt ba cặp theo mốc gần nhất của clip 2,4 giây. Chỉ xét trúng khi lưỡi kiếm đi qua |
| 34–47 | Hoàn thành đường bay và thu kiếm. Kiếm thu về vô hại |
| Từ 48 | Mở cơ hội phản công theo quy tắc recovery đang được duyệt cho ultimate. Dọn đối tượng tạm |

Đề xuất lần thử đầu chỉ tính **một lần sát thương mỗi người mỗi lượt tuyệt kỹ**, không nhân sáu mức sát thương gốc. Chưa chốt mức sát thương thay thế. Dùng chung một nguồn tọa độ cho đường báo, vị trí kiếm và vùng trúng. Kiểm tra cả đoạn đường giữa hai lần cập nhật để kiếm nhanh không xuyên qua người chơi.

### Những chỗ cần đối chiếu trước khi đổi thông số

| Nguồn | Cách xử lý |
|---|---|
| [STATUS.md](../STATUS.md) B5, D8 và phần Phase Gate | Ưu tiên số khóa. Chiêu thường báo 16 tick, ultimate 28 tick. Tách hồi chiêu thường 7–12 giây và ultimate 22–27 giây. Một số dẫn chiếu còn trỏ hệ cũ, cần kiểm chứng trên Paper |
| [Hồ sơ Shogun](../inventory/HE_THONG_20_BOSS_STEP4.md) và [thiết kế V3](TRIP_MONOGATARI_BOSS_COMBAT_REDESIGN_V3.md) | Giữ ý tưởng mở tuyệt kỹ dưới 45% HP, sáu làn và hai lối rộng 3 block để thử. Phân biệt ngưỡng mở chiêu với chuyển phase 65% và 35%. Không tự áp thông số sát thương cũ vào bản mới |
| [Bộ sinh datapack](../tools/build_datapack_boss_rigs.py) và [hàm Shogun hiện tại](../datapack/trip_monogatari/data/trip_monogatari/function/dp_boss/skill/master_samurai_exec.mcfunction) | Đòn gộp hiện báo 20 tick, hồi cơ sở 7 giây. Ghi lại bản hiện hành làm đối chứng, chỉ thay trong bản thử. Không chạy hai đường gây sát thương đồng thời |

## 3. Cách làm trên datapack

1. **Kiểm tra hiện trạng.** Lần theo spawn → chọn chiêu → báo đòn → trúng → hồi phục → chết. Đối chiếu listener thực sự bật với [sổ ngoại lệ](../.ai/PLUGIN_EXCEPTION_REGISTER.md). Kiểm tra marker Shogun được tạo cao 1,6 block nhưng selector gán thời gian sống chỉ tìm trong 1 block. Thử hai Shogun đứng gần nhau để phát hiện kiếm bị điều khiển nhầm.
2. **Dựng hình và chuyển động.** Dùng Python đọc pivot, xương cha, UV, keyframe và nội suy từ Blockbench lúc build. Tách riêng sáu kiếm nếu việc gộp part làm mất chuyển động. Thử idle, đi, chém, đỡ, lướt, tuyệt kỹ và chết trước. Bản V3.1 chưa có clip chuyên biệt cho mọi đòn. Không xuất thẳng toàn bộ model làm một Java item.
3. **Điều khiển đòn.** Mỗi boss giữ trạng thái và đồng hồ riêng. Datapack quyết định chiêu hợp lệ theo khoảng cách, tầm nhìn và phase, tránh lặp chiêu vừa dùng nếu còn lựa chọn khác. Khi mất mục tiêu, hủy an toàn hoặc tiếp tục theo hướng đã báo. Không truy đuổi vô hạn.
4. **Hiển thị và va chạm.** Dùng item_display, interaction, scoreboard và function. Gắn part, kiếm, marker và lịch sử trúng với đúng boss và lượt tung chiêu. Không tạo thêm sáu kiếm hiệu ứng nếu đã có sáu part chuyển động được. Không để nhiều mẫu va chạm cùng gây damage. Giữ các phần Java đã đăng ký cho hitbox và xử lý sự kiện cần thiết. Không thêm plugin gameplay.
5. **Chi phí và dọn dẹp.** Chỉ cập nhật part thay đổi, giới hạn tìm entity gần trận đấu. Đo số display, marker, lệnh và thời gian tick trước và sau. Thử chết giữa đòn, người chơi thoát, rời chunk, reload và hai trận đồng thời. Không để sót kiếm, bossbar, hitbox hay sát thương trễ.
6. **Phát hành và quay lui.** Sinh từ builder vào bản thử riêng, giữ namespace bên thứ ba. Dùng một resource pack hợp nhất không shader. Chuyển datapack và pack hình tương ứng cùng phiên bản. Nếu lỗi, khôi phục cặp phiên bản cũ sau khi kết thúc trận thử.

## 4. Lộ trình và điều kiện đi tiếp

| Đợt | Sản phẩm để duyệt | Điều kiện đi tiếp |
|---|---|---|
| A · Đối chứng | Video hoặc ảnh trận gốc, bảng số liệu, danh sách clip và part của Shogun | Xác định được hàm nào gây sát thương, listener nào can thiệp và chi phí gốc |
| B · Shogun | Một trận hoàn chỉnh, xem được trong Blockbench và chơi được trên server thử | Hai lối an toàn đúng cảnh báo, phản đòn có cách phá, không đánh trùng, chuyển phase không kẹt |
| C · Thử khả năng tái sử dụng | Royal Guard, Mimic, ba chị em phù thủy và Void Worm | Chứng minh được đỡ theo hướng, phục kích, đấu nhóm và thân nhiều đoạn. Đo lại hiệu năng |
| D · Mở rộng | 15 trận còn lại theo nhóm nhỏ, mỗi nhóm có ảnh, video và biên bản kiểm tra | Người chơi mô tả được cách đối phó riêng của từng boss, không phải né cùng một vòng tròn |

**Kế hoạch kiểm thử đề xuất.** Solo và tổ đội 2–4 người, trang bị cùng cấp, đánh cận chiến và tầm xa. Mỗi tình huống thử ít nhất ba lần. Ghi thời gian hạ boss, số lần dùng từng chiêu, số lần trúng sai cảnh báo, nguyên nhân chết và thời gian tick p95. So với cùng đấu trường, cùng số người trên bản gốc. Yêu cầu không có cú đánh trong lối an toàn, không sát thương trùng, không rò entity. Nếu p95 vượt 50 ms/tick hoặc tăng đáng kể so với đối chứng, xử lý hiệu năng trước khi nhân rộng.

Chạy kiểm tra model, animation, `python tests/validate.py`, `dp_lint.py --target 26.3` cho cả hai pack và JUnit khi liên quan. Chỉ ghi **TESTED** sau khi thử thật trên Paper 26.3, Java 25 LTS và Vanilla Client 26.3. Ghi rõ những tình huống chưa thử.

## 5. Bản sắc của 19 trận tiếp theo

Mỗi dòng là một giả thuyết thiết kế. Kiểm kê cơ chế đã có trước khi bổ sung.

| Trận | Điều người chơi phải học |
|---|---|
| Mimic | Nhìn khe nắp, nhử cú vồ rồi đánh khi hàm mắc kẹt |
| Royal Guard | Kéo hướng khiên, vòng sườn hoặc phá thế sau cú húc |
| Witch Sisters | Nhận ra chị em nào đang nối phép và cắt liên kết đúng lúc |
| Fair Challenger | Đọc hướng chém hình quạt, bước qua phía không cầm kiếm |
| Farseer | Theo mắt thật giữa ảo ảnh, tránh đường nhìn của tia |
| Magnetron | Dùng đợt hút hoặc đẩy để đưa mảnh kim loại ra khỏi lõi |
| Mega Knight | Nhử điểm đáp, vượt sóng chấn động rồi phản công |
| Redstone Golem | Ngắt trụ đang cấp điện thay vì đánh giáp lúc quá tải |
| The Immortal | Tìm và phá vật chứa linh hồn trước lần tái sinh |
| Grimgar | Dẫn cú đập theo đường nứt, tận dụng lúc vũ khí mắc đất |
| Morbex | Giành lại linh hồn trước khi lưỡi hái thu về |
| Blighted Marrow | Quản lý cộng dồn dịch bệnh và vị trí cách ly |
| Blazing Devil | Dụ đinh ba cắm xuống để phá liên kết xiềng lửa |
| Forsaken | Đổi nhịp di chuyển khi boss dò âm thanh |
| Warped Mosco | Né bổ nhào và cắt hút máu khi nó hạ thấp độ cao |
| Hullbreaker | Dùng vật che chắn để chống dòng hút, ngắt đòn áp suất |
| Tremorzilla | Đọc hướng nạp năng lượng, bám sườn khi tia quét |
| Void Worm | Đọc cửa ra kế tiếp, đánh đầu khi trồi lên và tránh thân |
| Luxtructosaurus | Chọn đường rút trước khi dung nham khép vùng đứng |

## 6. Bộ công cụ

Blockbench để xem và duyệt hình. BBModel để đọc, render và kiểm tra clip. MineCode và Minecraft Developing hỗ trợ kiểm tra kỹ thuật, cần xác minh phạm vi hỗ trợ 26.3 trước khi tin kết quả. Graphify chỉ tra phụ thuộc sau khi có quyền truy cập phù hợp. Không phụ thuộc dịch vụ ngoài để build hoặc chạy trận đấu.

**Đề nghị duyệt A và B trước.** Sau khi chơi thử Shogun, quyết định dựa trên ba câu hỏi. Người chơi có nhìn thấy cơ hội né không? Họ có biết khi nào được phản công không? Trận đấu có giữ được nhịp khi nhiều người cùng tham gia không?
