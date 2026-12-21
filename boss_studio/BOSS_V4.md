# Trip Monogatari · Boss V4 trên Paper 26.3

Xem [tiến độ 55 chiêu và việc tiếp theo](Tien-do-55-chieu-boss-V4.md) để biết từng boss còn thiếu gì.

**Bản thử V4 đã gộp vào main.** Mã và gói thử đã qua kiểm tra ngoại tuyến. Chưa có xác nhận chơi thật trên Paper 26.3 với Vanilla Client 26.3. Bản thử được dựng riêng để không thay bộ phát hành hiện hành.

## Địa hình và bàn tế

![20 đấu trường V4 trong Minecraft Java 26.3](20-dau-truong-F2.jpg)

Ảnh F2 chụp trên thế giới phẳng TripTour27. Các trang boss trên wiki có [27 ảnh trong game](../wiki/public/assets/media/arenas-v4), gồm 7 góc bổ sung dùng hiệu ứng nhìn đêm. Vị trí và địa hình xung quanh khi sinh tự nhiên sẽ khác.

[Xem tiến độ, biome và cách thử từng công trình](Tien-do-ban-te-va-dia-hinh-V4.md) · [Sơ đồ 20 khu vực từ NBT](mat-bang-V4.png) · [Phối cảnh đầm lầy và rừng](dam-lay-va-rung-V4.png) · [Mặt cắt hang và Nether](hang-va-nether-V4.png) · [Phối cảnh sườn núi và đồng trống](suon-nui-va-dong-trong-V4.png)

Bản dựng V4 thêm công trình trong chunk mới và thay quy tắc khám phá tại công trình cũ. Luôn sao lưu thế giới trước khi thử. Khôi phục cả bản sao thế giới nếu cần hoàn tác vì các khối và thực thể đã sinh vẫn tồn tại khi gỡ gói.

Từ thư mục gốc, dùng Python có Pillow và NumPy để kiểm tra ngoại tuyến khi chưa có RP ngoài.

```bash
python tools/build_boss_v4.py --local
python tests/check_v4_sanctuaries.py --local
python tests/check_v4_distribution.py --local
python tests/check_boss_v4.py --local
python tests/check_skill_clips.py --local
python tests/check_v4_ai.py
```

Cờ `--local` tạo thư mục riêng `out/boss_v4_local` với datapack và RP chỉ chứa tài nguyên Trip. Để cập nhật [sơ đồ](mat-bang-V4.png), chạy `python tools/preview_v4_sites.py --local` trên máy có font DejaVu Sans Bold. Bản thử này không kèm JAR, tài nguyên Stellarity hoặc Crop & Kettle. Khi đã có đủ hai RP đúng checksum theo manifest, bỏ cờ `--local` ở các bước trên để dựng và kiểm tra cặp ZIP hợp nhất tại `out/boss_v4`. Plugin được build riêng bằng Gradle.

Dùng `python tools/preview_v4_woodlands.py --local` sau khi dựng để tạo lại ảnh phối cảnh của sáu mẫu. Thêm `--caves` để dựng mặt cắt bốn hang, ẩn trần và một phần vách. Dùng `python tools/preview_v4_woodlands.py --local --highlands` để dựng bốn sân trên núi, đồng tuyết, taiga và sa mạc. Cần font DejaVu Sans và DejaVu Sans Bold. Công cụ đọc vị trí khối từ ZIP, tô màu minh họa, chưa ghép địa hình ngoài công trình.

## Chuẩn bị gói hợp nhất và kiểm tra lệnh

Từ thư mục gốc trên nhánh `codex/boss-remaster-v4`, dùng Python có Pillow và NumPy cùng JDK 25 có `java` trong PATH. Máy cần truy cập được Modrinth, PaperMC và Mojang.

```bash
python tools/prepare_boss_v4.py
```

Công cụ đối chiếu SHA-512 của hai RP với `external-packs/MANIFEST_26_3.json`. Với Stellarity, công cụ tra cứu trên Modrinth theo SHA-512. Nếu không tìm thấy bản khớp, đặt bản gốc đúng mã vào `external-packs/resourcepacks-26.3/Stellarity-6.0.1-RP.zip` rồi chạy lại. Tệp có sẵn sai mã sẽ được giữ nguyên và báo lỗi. Khi thiếu RP, công cụ vẫn dựng và kiểm tra gói nội bộ nhưng trả mã lỗi cho lần thử hợp nhất.

Paper 26.3 build 220 và Vanilla Server 26.3 được kiểm tra theo mã băm từ nhà phát hành, lưu ở `out/v4_dependencies/`. Công cụ dùng thư viện Vanilla để chạy `tests/CheckBossCommands.java` trên bốn nhóm hàm trong ZIP vừa dựng. Sau đó `tests/CheckV4Bubbles.java` nạp mẫu đền bằng bộ chuyển đổi phiên bản NBT của Vanilla và gọi mã tạo bọt ở bốn hướng. Phép thử dùng vùng nước mô phỏng, chưa đo lực đẩy người chơi. Mỗi lần chạy đều cần mạng để lấy thông tin phiên bản, kể cả khi dùng `--local` để bỏ qua hai RP ngoài. Công cụ không khởi động máy chủ, chấp thuận EULA hay sửa thế giới.

Để kiểm tra riêng công cụ bằng dữ liệu giả lập khi ngoại tuyến, chạy `python tests/check_v4_dependencies.py`.

### Thử triệu hồi và 55 chiêu bằng Vanilla GameTest

Sau khi chuẩn bị bundle Vanilla và dựng gói, dùng JDK 25 chạy `python tests/check_v4_rituals.py` (thêm `--local` nếu dùng gói nội bộ). Lệnh này chạy riêng, khởi động GameTest trong thư mục tạm và tự dọn thế giới thử. Bộ thử đặt các mẫu bằng lệnh, dùng người chơi Survival giả lập, chạy hàm bàn tế và gọi hàm tiếp cận thủ hộ ở từng sân. Dùng mã sinh boss từ ZIP, thêm bộ đếm lần gọi và một nhánh chủ động báo thất bại cho ca thử trả lễ vật. Sau khi thử 20 khu vực, bộ thử ép từng chiêu chạy trên sàn phẳng, đếm các lệnh đổi tư thế thành công và các đợt đánh. Các bước chạy tăng tốc trong cùng tick, không đo thời gian thực, độ mượt, quyết định AI hay sinh công trình theo biome. Xem [kết quả và phần còn thiếu](Tien-do-ban-te-va-dia-hinh-V4.md).

Bộ thử còn đo sát thương ở một điểm trong đợt đầu của từng mẫu đấu trường. Mỗi lượt độc lập cách nhau 22 tick. Với mục tiêu xa hơn 2,5 block, bộ thử gọi riêng hàm xét trúng khi có tường đá rồi dỡ tường để đo đòn thật. Kết quả 84 mẫu gồm 51 đòn AI và CovenStar ở các cự ly khác nhau.

Riêng Shogun có 16 ca gồm cú chém tâm, sáu làn kiếm, hai lối né, ba trường hợp vật cản khi phóng kiếm, hai lần lướt và hai lần đỡ. Từng kiếm xét vật cản theo nửa block ở độ cao 1,1 block. Khi va chạm, mô hình dừng ở vị trí thông thoáng cuối cùng và làn đó ngừng gây sát thương. Thử phá thế bằng cách đặt cờ do plugin gửi. Trường hợp dỡ tường sau va chạm vẫn chặn kiếm bay nhưng cú lao sau đó có thể đi qua đường vừa mở. Cần thử đòn trước mặt và sau lưng với plugin trên Paper.

Bộ thử còn đặt hai người Survival giả lập để kiểm tra chọn đối thủ khi bị che tầm nhìn, đi khom và ở dưới trần thấp. Việc chọn mục tiêu được thử riêng với Mimic, Shogun, Forsaken và Mega Knight.

### Thử nạp toàn bộ lõi với datapack nền

Sau khi chuẩn bị Vanilla bằng Java 25, chạy `python tests/check_v4_load.py <thư_mục_ZIP_nền>`. Thư mục chỉ gồm các ZIP đang dùng và gói tương thích End theo [thứ tự nạp](../external-packs/LOAD_ORDER_AND_AUDIT_26_3.md). Lệnh sao chép chúng vào thế giới tạm cùng ZIP lõi, chạy bài thử mặc định của Vanilla, kiểm tra từng gói đã được đưa vào và tìm lỗi trong log. Có thể thêm `--local` để dùng lõi thử nội bộ. Bài thử này chỉ xác nhận quá trình nạp. Xem [ghi chú Stellarity đợt 12](Tien-do-ban-te-va-dia-hinh-V4.md) trước khi so sánh.

Chạy `python tests/check_v4_rituals.py --fluids` để thử nước và dung nham trên vỏ ba sân ngầm và 20 ngưỡng của năm hang, cùng lực đẩy của cột bọt và vật phẩm ở Hullbreaker. Có thể thêm `--local`. Thế giới GameTest tạm nạp sáu mẫu NBT trong Overworld. Vẫn cần kiểm tra dòng lava trực tiếp trong Nether.

### Điểm sinh Jigsaw

Dùng `python tests/check_v4_load.py --worldgen` cho địa hình Vanilla. Thêm đường dẫn thư mục ZIP nền ở cuối để nạp cả lõi và ba cấu hình địa hình ngoài. Bộ thử lấy seed 0 và 263, xét các ô theo vòng vuông từ gốc, tối đa 64 vòng. Với mỗi công trình, dừng ở điểm đầu tiên qua điều kiện đặt, biome và ghép mảnh. [Bảng tọa độ dự kiến](vi-tri-Jigsaw-V4.csv) giúp đối chiếu trên bản sao thế giới. Không dùng các tọa độ này làm điểm dịch chuyển an toàn.

## Cài trên máy thử

Dùng bản sao máy chủ Trip Monogatari có các datapack nền theo INSTALL_PAPER_26_3.md, Java 25 và thế giới thử mới. Gói tải là bản cập nhật. Nó không chứa bản sao thế giới, Paper hay các datapack bên thứ ba. Dừng máy thử và sao lưu trước khi thay đồng thời các tệp sau.

| Đường dẫn trong gói | Cách dùng |
|---|---|
| world/datapacks/zzzz_trip_monogatari_26_3.zip | Thay duy nhất gói lõi trong thư mục thế giới thử. |
| plugins/TripMonogatariCore-1.0.0.jar | Thay JAR cũ và giữ boss-system.enabled bật. |
| resourcepacks/boss_v4_unified.zip | Dùng làm resource pack hợp nhất duy nhất trên Vanilla Client. Nếu máy chủ cấp pack, cập nhật URL và SHA-1 trong SHA1.txt. |
| models/ | Mở tệp .bbmodel bằng Blockbench, chọn Animate rồi chọn mã chiêu như MegaLeapSlam hoặc ShogunCrimsonStorm. |

Khởi động lại, kiểm tra console và `/datapack list`. Dùng sân trống 36 × 36, cao 16 block, riêng Hullbreaker thử dưới nước. Lệnh trực tiếp cho quản trị viên trên máy thử là `/function trip_monogatari:dp_boss/spawn/royal_guard`. Thay royal_guard bằng ID trong bảng. Người chơi tham gia cần ở Survival. Để hoàn tác, dừng máy, khôi phục bản sao thế giới và cả ba tệp cũ.

## Nội dung và tiêu chí kiểm tra

22 mô hình tạo nên 20 trận. 51 đòn trong danh sách dùng AI đấu trường. Khi sẵn sàng, AI xét tối đa bốn người chơi Survival gần nhất, kiểm tra đường nhìn, ưu tiên đòn vừa tầm và tránh lặp nếu có lựa chọn khác. Mỗi boss lưu số hiệu người bị nhắm gần nhất trong v4.last. Nếu có mục tiêu khác đủ điều kiện thì ưu tiên đổi người. Khi đánh solo hoặc không có lựa chọn khác, boss quay lại mục tiêu trước. Năm đòn nhảy kiểm tra trần và chỗ đáp ngay khi chọn chiêu. Từng boss giữ hồi chiêu riêng theo từng đòn. Trước khi đánh, hướng và khoảng cách mục tiêu được khóa. Kỹ năng thường báo 16 tick, tuyệt kỹ báo 28 tick, mở khi máu dưới 45% và nghỉ 60 tick. Mỗi người chỉ trúng sát thương trực tiếp một lần mỗi lượt tung chiêu của cùng boss, kể cả khi các vùng giao nhau.

Kaidaia gọi hai chị em khi xuất hiện và giữ đòn ngôi sao hỗ trợ. Shogun có ba kỹ năng riêng và chuỗi chém cơ bản. Shogun dùng sát thương 20, 18, 28 cho ba chiêu. Cài cả JAR mới để nhận phản đòn V4. Đừng cộng đòn sao, đòn đánh thường và các biến thể khoảng cách vào 55 chiêu.

| ID triệu hồi | Cần quan sát |
|---|---|
| master_samurai | Sáu kiếm theo ba cặp, hai hành lang né. Xem SHOGUN_TRIAL.md về cơ chế riêng. |
| royal_guard | Né cú húc và vòng sườn. Kiểm tra khiên hạ khi hồi phục. |
| mimic | Dụ cú vồ rồi né điểm cắn. Quan sát cửa sổ phản công. |
| witch_kaidaia | Ba người lần lượt vẽ sao, ném độc và niệm vòng nổ. Đánh từ 6 sát thương khi niệm để ngắt và tạm bỏ giảm sát thương trên người bị ngắt. |
| fair_challenger | Né ra sau hình quạt lệch. Đánh sau lưng hoặc đòn mạnh khi lên thế để phá phản đòn. |
| farseer | Mắt giữa có đồng tử dọc. Né tia thẳng rồi canh nhịp xung lan. |
| magnetron | Đợt hút chuyển sang đẩy ở biến thể dài. Phá hai khối sắt để ngừng tác động. |
| mega_knight | Cột tia lửa chỉ điểm đáp, sóng lan sau đó. |
| redstone_golem | Vết nứt chữ thập, bãi mìn nổ lần lượt và sóng quá tải. Phá ba trụ để giảm giáp. |
| the_immortal | Phá hai đèn trước khi máu qua ngưỡng 20% để chặn hồi sinh. |
| grimgar_bugbear | Né khe nứt phân nhánh và đường ngang trễ. |
| morbex_feared | Phá cầu linh hồn, tránh lưỡi hái quét hai lớp. |
| blighted_marrow | Tách người chơi trên 3 block. Kiểm tra lan một tầng dịch cho người bên cạnh. |
| blazing_devil | Né ba nhánh lửa. Phá hai vật liên kết để tránh bị đốt. |
| forsaken | Đi khom để tránh bị chọn làm mục tiêu của chiêu âm thanh, vẫn có thể trúng nếu đứng trong vùng. |
| warped_mosco | Né đường bổ nhào và phá túi máu để chặn hồi phục khi trúng chiêu. |
| hullbreaker | Tránh dòng hút sau vật chắn, đánh từ 6 sát thương lúc báo để ngắt. |
| tremorzilla | Tránh chuỗi tia quét lần lượt từ bên này sang bên kia. |
| void_worm | Né tia thẳng, tìm khe thoát khi vòng thân siết và tránh tâm nổ. Kiểm tra sát thương vùng đầu. |
| luxtructosaurus | Tìm khe hở trước khi vành lửa khép vào, tránh đường cuối. |

## Xem chuyển động

Nguồn duy nhất là 22 tệp V4 trong [models/bosses](../models/bosses). Bộ dựng xuất bản sao trong `out/boss_v4/models/`, có sẵn texture và 55 clip mang tên trong [đặc tả chiêu thức](../specs/TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md). Chọn đúng tên kỹ năng trong Animate. Các clip cũ được giữ để tham khảo. Kaidaia dùng WitchSummonSisters, Malificaia dùng WitchHexPotion và Sylvanaia dùng WitchCovenRitual. CovenStar là đòn phụ.

Các chuyển động dồn lực và hồi thế nằm trong [v4_weight.py](../tools/v4_weight.py). [v4_impact.py](../tools/v4_impact.py) gắn âm thanh và hạt vào thời điểm trúng. Với đợt trễ từ 4 tick trở lên, tối đa 12 điểm sáng nhắc trước 4 tick dọc vùng sắp phát đòn. Hướng đã khóa được giữ nguyên. Mỗi mục tiêu chỉ chịu sát thương trực tiếp một lần trong một lượt triển khai kỹ năng.

Các mốc trong `tools/v4_clips.py`, `tools/v4_raid_clips.py` và `tools/v4_world_clips.py` tính theo tick. Sửa các mốc này rồi dựng lại để bản Blockbench và datapack cùng dùng một bộ chuyển động. Khi dựng lại, công cụ ghi đè các tệp trong thư mục đầu ra. Hãy lưu riêng các thay đổi thủ công trong Blockbench.

Để dựng video so sánh 20 trận, cài FFmpeg, ffprobe và phông DejaVu Sans Bold. Sau khi dựng gói, chạy `python tools/preview_skill_clips.py` để tạo `out/boss_v4/Trip-55-Animations.mp4`. Có thể dựng lại từng trận, ví dụ `python tools/preview_skill_clips.py 7 9`, rồi ghép các đoạn bằng `python tools/preview_skill_clips.py --join`. Mỗi chương tương ứng một trận theo thứ tự trong đặc tả.

## Tái tạo từ mã nguồn

Chạy từ gốc repo bằng Python 3.12. Cài boss_studio/requirements.txt. Khôi phục hai ZIP tài nguyên theo external-packs/MANIFEST_26_3.json vào external-packs/resourcepacks-26.3. Builder kiểm SHA-512 trước khi ghép. Dùng JDK 25 và Gradle 9.9.3 cho plugin.

```sh
python tests/check_boss_studio.py
python tests/check_remaster_v3.py
python tests/check_shogun_trial.py
python tools/build_boss_v4.py
python tests/check_v4_ai.py
python tests/check_boss_v4.py
python tests/check_skill_clips.py
python tools/preview_boss_v4.py
python tests/validate.py
(cd plugin-source/TripMonogatariCore && gradle test build --no-daemon)
```

Bộ kiểm tra ZIP xác nhận liên kết ảnh trong `textures/item/boss_dp` của từng phần mô hình V4. Bộ đọc lệnh Java kiểm tra bốn nhóm `dp_boss`, `summon_altar`, `structure_boss` và `loop/marker`. Số tệp đầu vào chưa xác nhận cú pháp cho đến khi bộ đọc báo 0 lỗi.

Hai ZIP và GIF nằm trong out/boss_v4. Quy trình phát hành cũ không tự chạy builder thử. Dùng dp_lint.py với hai ZIP đã giải nén. Chạy `java tests/CheckBossCommands.java out/boss_v4/zzzz_trip_monogatari_26_3.zip` với server Vanilla 26.3 đã giải nén và các thư viện trên CLASSPATH để kiểm tra cú pháp, có thay thử UID 101 trong macro V4.

## Giới hạn và việc còn lại

- Bản V3 chỉnh hình dáng, vẽ họa tiết và tạo track báo đòn trên bộ xương V2. Bản xuất giới hạn 18 display mỗi rig mới, riêng Shogun 26. Có 375 part tĩnh nếu cộng mọi rig, chưa tính vật thể phụ khi đánh. Đây không phải số thực thể luôn hoạt động.
- Lint coi cả file Blockbench là một Java item sẽ báo vượt kích thước, góc và ngân sách khối. Tremorzilla có 235 khối, Void Worm có 184. Bộ dựng chia nhỏ và quy đổi góc. Bài kiểm tra ZIP xác nhận giới hạn tọa độ, UV và góc của từng part. Cần so sánh trong game với Blockbench vì các xương gộp và góc làm tròn có thể khác.
- GIF signature cũ chỉ minh họa tư thế chung. 55 clip riêng chứa chuyển động xương. Vị trí trong sân, quỹ đạo nhảy, vật thể phụ và phần lớn hiệu ứng do datapack xử lý. Sáu kiếm của Shogun dùng xương riêng.
- Mimic, Mega Knight, Blazing Devil, Forsaken và Mosco dùng đường parabol lấy mẫu hai tick, kiểm tra đoạn đường trước khi nhảy và khi di chuyển. Khoảng cách điểm đáp được làm tròn theo từng dải hai block. The Immortal ẩn mô hình, tạm khóa sát thương và thu vùng nhận đòn khi độn thổ. Vệt linh hồn báo điểm trồi lên. Void Worm siết theo 15 đốt tại tick 16, 22 và 28. Ba vùng nhận đòn theo đầu, thân và đuôi khi thi triển. Tám mảnh đá xoáy vào khe nứt. Vật thể bay là item_display, vùng trúng do datapack tính. Cần kiểm tra trên địa hình dốc, dưới trần thấp và khi có vật cản mới xuất hiện.
- Chưa đo MSPT, chưa xác minh độ trễ nội suy, sát thương khi đổi độ cao, mục tiêu ra vào chunk, mất kết nối, chết giữa chiêu, đổi phase và hai boss cùng loại. Kiểm tra vật thể phụ sau khi boss rời xa 32 block. Thử solo và tổ đội 2–4 người, ghi hình, đo bằng spark và kiểm tra dọn hitbox, bossbar, tag, loot. Chỉ ghi TESTED sau khi xác minh trực tiếp.
