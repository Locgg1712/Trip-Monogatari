# Chơi thử Trip Monogatari V4 trên Paper 26.3
[Test nhanh Creative và TP](CHOI_THAT.md) · [Phiếu 26 điểm](LUOT_CHOI.csv) · [Tìm đường theo seed](TIM_DUONG.txt)

Chạy client và server **trên cùng máy**. Địa chỉ `127.0.0.1:25567` chỉ dùng được từ máy đang chạy Paper. Nếu Paper ở Cloud, mở Minecraft trong desktop của Cloud. Muốn chơi trên Windows cá nhân, dựng server thử ngay trên Windows theo các bước dưới đây.

## 1. Chuẩn bị Minecraft Java

- [Trang Legacy Launcher](https://llaun.ch/en) đang thông báo ngừng cung cấp bản tải. Nếu đã có Legacy, mở launcher, chọn hồ sơ `test` cho bài thử offline và chọn **Java Edition 26.3**. Trên Cloud của đợt thử này, nếu còn file cũ, mở terminal trong desktop và chạy `/workspace/trip-jdk25/bin/java -Duser.home=/workspace/scratch/legacy-home -jar /workspace/scratch/legacy-bootstrap.jar`. File launcher và hồ sơ không được lưu trong Git.
- Trên máy mới, tải [Minecraft Launcher](https://www.minecraft.net/download), đăng nhập tài khoản có Java Edition. Trong **Installations → New installation**, chọn **release 26.3**, đặt thư mục game riêng, lưu và chạy một lần. Dùng chế độ online ở bước 3.
- Trong Minecraft, vào **Options → Resource Packs → Open Pack Folder**. Chép `boss_v4_unified.zip` vào thư mục vừa mở, bật gói và bấm **Done**. Khi đổi bản, bỏ gói Trip cũ để tránh trùng model.

## 2. Chuẩn bị server riêng

Cài [JDK 25](https://adoptium.net/temurin/releases/?version=25) và kiểm tra bằng `java -version`. Tạo thư mục mới `TripTest` ngoài thư mục server chính. Dùng [Paper 26.3](https://papermc.io/downloads/paper) build 220 như bản đã thử, đổi tên thành `paper.jar`.

Nếu build từ mã nguồn, xem [chuẩn bị V4](../boss_studio/BOSS_V4.md). Từ gốc repo chạy `python tools/prepare_boss_v4.py` và `python tools/build_boss_v4.py`. Paper nằm trong `out/v4_dependencies/`, hai ZIP trong `out/boss_v4/`. Dùng Gradle 9.9.3 chạy `gradle -p plugin-source/TripMonogatariCore build`, lấy JAR trong `plugin-source/TripMonogatariCore/build/libs/`.

Mở terminal tại `TripTest`. Chạy lệnh sau lần đầu để tạo `eula.txt`. Sau khi đọc và đồng ý [EULA Minecraft](https://www.minecraft.net/eula), đặt `eula=true`. Hoàn thành cấu hình bên dưới **trước khi chạy lại**.

```sh
java -Xms1G -Xmx3G -jar paper.jar --nogui
```

## 3. Cấu hình host thử

Tạo hoặc sửa `TripTest/server.properties`. Thay giá trị các khóa đã có, tránh ghi trùng.

```properties
server-ip=127.0.0.1
server-port=25567
level-name=world
generate-structures=true
gamemode=survival
difficulty=normal
white-list=true
online-mode=true
enforce-secure-profile=true
```

Riêng hồ sơ offline `test` trên server nội bộ, đổi `online-mode=false` và `enforce-secure-profile=false`. Giữ nguyên IP loopback và whitelist. Không chuyển tiếp cổng hoặc đưa server offline ra Internet. Dùng thế giới riêng khi đổi chế độ xác thực vì UUID người chơi có thể thay đổi.

Đặt file trước khi sinh thế giới lần đầu.

Với world thử đã có sẵn, xác nhận độ khó riêng từng chiều sau khi Paper khởi động. Trên seed kiểm định, Overworld trả Normal nhưng các chiều khác vẫn trả Peaceful. Điều này có thể chặn boss thù địch kể cả khi bàn tế nhận vật phẩm.

```text
execute in minecraft:overworld run difficulty
execute in minecraft:the_nether run difficulty
execute in minecraft:the_end run difficulty
execute in trip_monogatari:spirit_realm run difficulty
```

Trên server thử, nếu một chiều trả Peaceful, thêm ` normal` vào cuối dòng tương ứng và kiểm tra lại trước khi kết luận lỗi spawn.

| Vị trí trong TripTest | File |
|---|---|
| `plugins/` | `TripMonogatariCore-1.0.0.jar` cùng bản với datapack |
| `world/datapacks/` | [Các gói nền 26.3 và gói tương thích](../external-packs/LOAD_ORDER_AND_AUDIT_26_3.md) |
| `world/datapacks/` | `zzzz_trip_monogatari_26_3.zip` thay cho `trip_monogatari.zip` cũ, nạp cuối |

Giữ nguyên ZIP. Không dùng gói loot giả của môi trường test tự động để kiểm tra phần thưởng. Xem [hướng dẫn cài đầy đủ](../INSTALL_PAPER_26_3.md) khi cần thử thêm GravesX và plugin khác.

## 4. Kết nối và kiểm tra

Chạy lại lệnh Java ở bước 2. Chờ dòng `Done`. Nhập từng lệnh vào console Paper, thay `test` bằng tên tài khoản nếu đăng nhập online.

```text
whitelist add test
plugins
datapack list enabled
```

Kiểm tra Core đã bật, `boss-system.enabled=true` trong `plugins/TripMonogatariCore/config.yml` và không có lỗi nạp function trong `logs/latest.log`. Từ Minecraft vào **Multiplayer → Direct Connection**, nhập `127.0.0.1:25567` rồi chọn **Join Server**.

- [ ] Vào lần đầu thấy chọn tộc, túi và sách. Gõ `/trigger tm_dialog` trong chat để mở menu.
- [ ] Kiểm tra sách và NPC có hình đúng. Nếu tím đen, kiểm tra gói tài nguyên đang bật.
- [ ] Khi thử boss, ghi tên, tọa độ, XP và số đồ trước và sau. Trong console dùng `data get entity test XpTotal` và `clear test * 0` để đếm. Giữ số 0 để không xóa đồ. Boss tự biến mất không được phát thưởng. Hạ bằng người chơi Survival chỉ được nhận thưởng một lần.
- [ ] Ghi kết quả vào [tiến độ](../TIEN_DO_CAI_TIEN.md), phân biệt chơi tay với dùng lệnh. Dừng bằng `stop` trong console trước khi thay JAR hoặc ZIP.

### Kiểm tra giới hạn máu trên Paper

Đọc cả hai giá trị trên cùng boss khi đứng gần trong Survival.

```text
execute at test as @n[tag=tm.dp_boss_core,distance=..32] run attribute @s minecraft:max_health base get
execute at test as @n[tag=tm.dp_boss_core,distance=..32] run attribute @s minecraft:max_health get
```

Nếu giá trị thực thấp hơn cấu hình, kiểm tra settings.attribute.maxHealth.max trong spigot.yml. Mặc định máy thử là 1024. Để đối chiếu, máy thử thứ hai đặt 8192 rồi khởi động lại. Thay đổi này áp dụng cho toàn server và không bảo đảm đủ cho mọi mức nhân máu nhiều người chơi.
