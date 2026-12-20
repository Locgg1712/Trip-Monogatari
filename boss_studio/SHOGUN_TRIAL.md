# Shogun V4 · Bản thử trên Paper 26.3

Trạng thái **IMPLEMENTING**. Nhánh gốc `codex/boss-remaster-v4`, commit `a8b6ade`. Bản này chỉ thay trận Shogun trên máy thử. Chưa có kết quả chơi thật, số đo MSPT hoặc biên bản duyệt để nhân rộng.

## Cài trên bản sao máy chủ

1. Dùng bản sao riêng của máy chủ Trip Monogatari đã cài các gói nền theo INSTALL_PAPER_26_3.md, Paper 26.3 với Java 25, thế giới thử mới. Gói này là bản cập nhật, không kèm máy chủ hoặc các datapack bên thứ ba. Dừng máy thử và lưu lại ba tệp cũ để khôi phục.
2. Thay gói lõi ở `world/datapacks/zzzz_trip_monogatari_26_3.zip` và plugin ở `plugins/TripMonogatariCore-1.0.0.jar`. Chỉ giữ một bản mỗi loại. Bật `boss-system.enabled`.
3. Dùng `shogun_unified.zip` làm resource pack duy nhất cho Vanilla Client 26.3. Nếu máy chủ phân phối pack thì cập nhật URL và SHA-1 theo SHA1.txt. Khởi động lại máy thử. Kiểm tra log, /datapack list và việc tải pack trên client.
4. Trong sân thử bằng phẳng ít nhất 24 × 24, cao 8 block, dùng quyền quản trị và gọi `/function trip_monogatari:dp_boss/spawn/master_samurai`. Lệnh này tạo boss trực tiếp để thử. Người tham gia cần ở Survival. Không dùng lệnh dọn toàn bộ boss trên thế giới đang chơi.
5. Khi kết thúc thử, dừng máy và khôi phục cả ba tệp cùng bản sao thế giới ban đầu. Không nạp lại giữa trận để đổi phiên bản.

## Đối chứng và kết quả cần quan sát

Bản gốc dùng 16 display, một hitbox, báo 20 tick rồi gọi skill/master_samurai_exec gây 18 sát thương và Weakness toàn vùng 10 block. Bản thử giữ nguyên dữ liệu triệu hồi, HP cấu hình 1.150, tier, loot và hitbox. 26 display gồm sáu kiếm riêng. BossMechanicsListener tiếp tục tính phản đòn và hệ số sát thương. BossHitboxBridgeListener chuyển sự kiện từ hitbox về boss.

| Thử | Kết quả kỳ vọng |
|---|---|
| Áp sát rồi né ngang | Hai nhát chém tại tick 16 và 38. Từ phase 2, nếu cả hai hụt có thể nối Cư Hợp sau cảnh báo mới. |
| Đứng cách 4–8 block | Cư Hợp báo 16 tick, đi từng block tới 8 block, dừng trước tường hoặc hố. Thử thêm bậc thang, cửa, hàng rào. |
| Đánh khi kiếm sáng | Thế thủ kéo dài 24 tick sau báo đòn. Đòn chính diện phản 6, đánh sau lưng phá thế và mở 40 tick choáng. Plugin dùng 2 giây thực cho hệ số ×1,40 nên cần đo khi server lag. |
| Dưới 45% HP, sân trống | Hai lối rộng 3 block có hạt xanh ở hai bên. Ba cặp kiếm phóng ở tick 28, 31, 33. Chỉ trúng tối đa một lần 18 sát thương gốc kèm Weakness 3 giây mỗi người. Kiếm trở về vô hại. Từ tick 48 có 60 tick phản công ×1,25. |
| Hai Shogun gần nhau | Mỗi bộ kiếm đi theo đúng chủ. Kiểm tra hai người lần lượt đổi làn, rời trận, đăng nhập lại, chuyển chunk, reload và giết boss giữa chiêu. Theo dõi tag khi đăng nhập lại. |
| Kết thúc | Hitbox và bossbar biến mất, loot một lần, clip chết 72 tick rồi dọn display và marker. So sánh MSPT trên cùng sân bằng spark khi có 1 và 2 boss, solo và tổ đội. |

Thông số thử do người triển khai chọn gồm hồi thường 8 giây, hồi tuyệt kỹ 24 giây, tầm bay 7 block, lấy sát thương cơ sở 16 cho chém và lướt. Hành lang được kiểm tra theo các mẫu block trên sân phẳng. Phép trúng lấy mẫu mỗi nửa block, bán kính 0,75 quanh chân người chơi. Chưa chứng minh va chạm đủ chính xác trên dốc, khi nhảy, lag hoặc khi địa hình thay đổi sau cảnh báo. AI di chuyển và đánh thường của Vindicator vẫn hoạt động ngoài thời gian ra chiêu và hồi phục.

## Tái tạo

Áp dụng source/shogun.patch lên commit gốc bằng git apply. Cài boss_studio/requirements.txt. Đặt hai resource pack đúng SHA-512 theo external-packs/MANIFEST_26_3.json. Chạy từ gốc kho:

```sh
python tests/check_boss_studio.py
python tests/check_shogun_trial.py
python tests/validate.py
python tools/build_shogun_trial.py
(cd plugin-source/TripMonogatariCore && gradle test build --no-daemon)
```

Python tạo hai ZIP trong out/shogun_trial. Gradle 9.9.3 và Java 25 tạo JAR trong build/libs. Builder làm việc trên bản sao tạm, giữ nguyên datapack và resource pack gốc. Dùng dp_lint.py với hai ZIP đã giải nén. Bộ kiểm tra offline không mô phỏng người chơi. Minecraft CommandFunction.fromLines chỉ kiểm tra cú pháp, macro cần xác minh thêm khi thực thi.

## Mốc tiếp theo

Ghi hình đối chứng và bản thử, đo hiệu năng, xác minh hai lối né, phản đòn, chuyển phase và dọn thực thể. Theo mục 4 đề xuất V4, sau khi duyệt Shogun mới mở rộng sang Royal Guard, Mimic, ba chị em phù thủy và Void Worm. 22 rig tương ứng 20 trận.
