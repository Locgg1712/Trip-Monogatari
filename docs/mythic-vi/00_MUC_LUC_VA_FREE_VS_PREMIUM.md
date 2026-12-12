# 📚 Bộ Cẩm Nang MythicMobs Tiếng Việt (Dịch từ `mythic-chinese/`)

> **Nguồn gốc:** Toàn bộ 6 cuốn cẩm nang trong `docs/mythic-vi/` được dịch chuẩn hóa thuật ngữ Minecraft từ thư mục wiki `mythic-chinese/`, đồng bộ với kiến trúc **Paper 26.3 · MythicMobs 5.14 (Free) + BetterModel 3.8 + TripMonogatariCore**.
> **Quy ước:** Giữ nguyên toàn bộ từ khóa YAML (`Type`, `Skills`, `Options`, `@PlayersInRadius`, `~onTimer`), tên mechanic và placeholder để copy-paste dùng thẳng; bổ sung đánh dấu `[FREE]` / `[PREMIUM]` và gợi ý áp dụng trực tiếp vào **Boss Trip Monogatari V3**.

---

## 📑 Mục Lục 6 Cuốn Cẩm Nang

| # | Tài liệu | Nội dung chính | Link mở nhanh |
|---:|---|---|---|
| **0** | **Mục Lục, Free vs Premium & Gỡ Lỗi** | Tổng quan, bảng phân biệt **Free 5.14 vs Premium**, lệnh/quyền admin, `config.yml`, ModelEngine/BetterModel, xử lý lỗi YAML | *(File hiện tại)* |
| **1** | **Cơ Chế Nâng Cao (6 Hướng Dẫn Chuyên Sâu)** | Chuyển hóa sát thương · Chia sẻ máu & Giáp ảo · Phát thưởng theo hạng · Tụ lực vật phẩm · Chia đội ngẫu nhiên (`MARK`) · Thực thể bay | [01_CO_CHE_NANG_CAO.md](01_CO_CHE_NANG_CAO.md) |
| **2** | **Hiệu Ứng VFX, Hạt & Bộ Đếm Thời Gian** | Vòng tròn mở rộng · Ngũ mang tinh ma pháp nằm ngang · Đa Timer & Placeholder đếm ngược · Danh sách Particle & Effect | [02_HIEU_UNG_VFX_VA_TIMER.md](02_HIEU_UNG_VFX_VA_TIMER.md) |
| **3** | **Thực Thể, AI, Threat, BossBar & Spawn** | Cấu trúc Mob · `Options` · AI (`Goal`/`Target` Free vs Premium) · `ThreatTables` cho Tank · `DamageModifiers` · Spawner & RandomSpawn | [03_THUC_THE_AI_THREAT_VA_BOSS.md](03_THUC_THE_AI_THREAT_VA_BOSS.md) |
| **4** | **Kỹ Năng, Trigger, Targeter, Biến & Điều Kiện** | MetaSkill · Triggers (`~onSpawn`, `~onDamaged`, `~onTimer`) · Targeters (`@Target`, `@Trigger`, `@EIR`, `@Origin`) · Variables & Placeholders · Biểu thức toán · Điều kiện | [04_KY_NANG_TRIGGER_TARGETER_BIEN.md](04_KY_NANG_TRIGGER_TARGETER_BIEN.md) |
| **5** | **Vật Phẩm & Bảng Rơi Đồ (`DropTables`)** | Cấu trúc Item Mythic · Thuộc tính Vanilla (`Attributes`) · Hiệu ứng (`Potion`) · Phù phép · `DropTables`, trọng số & `cmd` | [05_VAT_PHAM_VA_DROP_TABLE.md](05_VAT_PHAM_VA_DROP_TABLE.md) |

---

## 💡 5 Kỹ Thuật Đáng Áp Dụng Ngay Cho Boss Trip Monogatari V3

1. **Chia Sẻ Máu & Thanh Giáp Ảo (`Shared HP` / Virtual Shield):** Dùng biến `caster.shared_hp` + `cancelevent` + `samefaction` + `damage{a=0;pk=true;pi=true}` để các thực thể cùng phe (ví dụ **Tam Tỷ Phù Thủy** hoặc **Cột Trụ Bảo Hộ**) chia sẻ chung bể máu hoặc dùng giáp ảo không phá vỡ animation nhận đòn đỏ.
2. **Hệ Thống Biến & Công Thức (`caster.var.*`, `target.var.*`, `math`):** Lưu tích lũy Nhiệt độ (`heat`), Đếm đòn đánh, hoặc Trạng thái đánh dấu (`MARK`) ngay trên entity/player trong MythicMobs **Free** mà không cần thêm plugin ngoài.
3. **Ngũ Mang Tinh & Vòng Tròn Mở Rộng Bằng Math/Vector:** Tạo hiệu ứng ma pháp **2D/3D nằm ngang** (`particleline` + `setvariable` góc quay `sin`/`cos`) bằng particle vanilla thuần — tuân thủ tuyệt đối khóa **Zero-Shader** trên Vanilla Client 26.3.
4. **Đa Bộ Đếm Thời Gian (`Timers`) + Placeholder Đếm Ngược:** Hiển thị thời gian hồi chiêu / đếm ngược tan chảy lò / nghi thức ngay trên ActionBar hoặc BossBar mà không bị lệch tick.
5. **Khóa Mục Tiêu Theo Bảng Đe Dọa (`ThreatTables`) & `Options` Chuẩn:** Giúp Boss ưu tiên Tank hút sát thương thay vì liên tục đổi mục tiêu sang DPS đứng xa khi đánh tổ đội.

---

## 1. Giới Thiệu Chung Về MythicMobs

MythicMobs cho phép chỉnh sửa toàn bộ thuộc tính thực thể vanilla và tạo ra Boss, quái tùy biến cùng thư viện kỹ năng, trigger, điều kiện và cơ chế sinh quái hoàn chỉnh:
- **Kỹ năng (`Skills`):** Kết hợp điều kiện (`Conditions`), độ trễ (`delay`), hồi chiêu (`cooldown`) để tạo chuỗi chiêu phức tạp.
- **Thuộc tính (`Mobs`):** Tùy chỉnh `Health`, `Damage`, `Armor`, `Power` (sức mạnh kỹ năng), `FollowRange`, `MovementSpeed`.
- **Trang bị (`Equipment`) & Rơi đồ (`Drops`):** Gắn vật phẩm Mythic/Vanilla vào các ô trang bị và rơi qua `DropTables`.
- **Điều chỉnh sát thương (`DamageModifiers`):** Chỉnh hệ số nhân/miễn nhiễm cho từng loại sát thương (`FIRE`, `PROJECTILE`, `ENTITY_EXPLOSION`, v.v.).
- **Bảng đe dọa (`ThreatTables`):** Khóa mục tiêu theo người gây đe dọa/sát thương cao nhất (**ghi đè AI TargetSelectors**).
- **Quản lý Phe (`Factions`):** Quy định bạn/thù giữa Boss và lính triệu hồi (lưu ý: kỹ năng `damage` vẫn có thể gây sát thương cùng phe nếu không lọc bằng `samefaction` hoặc `TargetConditions`).
- **Tương thích Model 3D:** Trong dự án Trip Monogatari dùng **`BetterModel 3.8` (MIT)** với mechanic giống ModelEngine (`model{mid=...;damagetint=true}` và `state{mid=...;s=...;li=...;lo=...}`). *(Lưu ý: `mythic-chinese/Model-Engine.md` gốc ghi nhận ModelEngine tạo xương bằng `ArmorStand`/Display nên tiêu tốn tài nguyên nếu quá nhiều bone).*

> **Lưu ý cài đặt & reload:** **Không dùng PluginMan** để load/unload/reload MythicMobs. Luôn dùng `/mm reload` hoặc khởi động lại server.

---

## 2. Phân Biệt MythicMobs 5.14 `[FREE]` vs `[PREMIUM]` (Từ `付费版内容.md`)

> Cực kỳ quan trọng cho server **Trip Monogatari (đang dùng bản `MythicMobs-5.14.0` Free)**: tránh viết nhầm tính năng chỉ có ở bản trả phí.

| Tính năng | Bản Free (`5.14`) | Bản Premium | Ghi chú thay thế trên Free |
|---|---:|---:|---|
| Skill lõi (`damage`, `pull`, `throw`, `leap`, `projectile`, `missile`, `effect:*`, `sound`, `command`, `setvariable`) | ✅ | ✅ | Đủ toàn bộ để dựng Boss V3 |
| Biểu thức toán cơ bản trong `setvariable` / `varmath` | ✅ | ✅ | Tính trong skill hoặc chuyển sang `TripMonogatariCore` |
| **RayTrace (`raytrace`) & Chain Missile (`chainmissile`)** | ❌ | ✅ | Dùng `projectile{v=30;i=1;sb=true;onTick=...;onHit=...}` hoặc `BossCombatListener` |
| **Custom Damage Types & Custom Modifiers** | ❌ | ✅ | Xử lý sát thương Nguyên Tố & Phase Gate trong `TripMonogatariCore` |
| **Dùng placeholder/toán trong thuộc tính gốc của Mob (`Health`, `Damage`) hoặc Item/Drop** | ❌ | ✅ | Boss Scaling & Fatigue xử lý trong `TripMonogatariCore` |
| **Custom Skill Parameters (`<skill.var.*>`)** | ❌ | ✅ | Đặt biến trên `caster` (`caster.var.*`) trước khi gọi sub-skill |
| **Hit Conditions trong `projectile{onHitCondition=...}`** | ❌ | ✅ | Đặt `TargetConditions:` ngay trong sub-skill `onHit=...` |
| **Điều kiện một dòng (`?isplayer`, `?distance{...}`) & Targeter Filter phức tạp** | ❌ | ✅ | Tách thành sub-skill có `Conditions:` / `TargetConditions:` riêng |
| **AI GoalSelectors/TargetSelectors nâng cao** *(một số mục gắn mác Premium)* | ⚠️ Một phần | ✅ | Dùng AI Goal cơ bản hoặc `ThreatTables` |
| **`origin=@Targeter` vị trí bất kỳ** | ❌ | ✅ | Gọi `skill{s=Sub} @TargetLocation` rồi dùng `@Origin` trong `Sub` |
| **`/mm i browser` (GUI duyệt vật phẩm)** | ❌ | ✅ | Dùng `/mm i list` và `/mm i get` |

---

## 3. Lệnh & Quyền Quản Trị Cơ Bản (`命令与权限.md`)

Tham số trong `< >` là tùy chọn; thêm `-s` ở nhiều lệnh test để tắt thông báo chat (`silent`).

### 3.1. Lệnh hệ thống (`/mm`)
- `/mythicmobs` (viết tắt `/mm`) — Xem menu lệnh.
- `/mm reload` (`/mm r`) — Nạp lại toàn bộ Mobs, Skills, Items, DropTables.
- `/mm debug <0..3>` — Bật log gỡ lỗi (`0` tắt, `1` hiện hạt tại spawner, `2` log skill/death/drop, `3` rất nặng).
- `/mm debugmode true|false` — Tắt tạm Spawner/RandomSpawn khi đang thử nghiệm.
- `/mm save` — Ép lưu toàn bộ thực thể và Spawner.

### 3.2. Lệnh Mob (`/mm m`) & Skill Test (`/mm t`)
- `/mm m spawn <TênMob>[:level] [số_lượng] [world,x,y,z,yaw,pitch]` (`/mm m s`) — Triệu hồi Boss tại điểm nhìn hoặc tọa độ chỉ định.
- `/mm m list` / `/mm m listactive` — Liệt kê định nghĩa mob / số lượng mob đang sống.
- `/mm m kill <Prefix>` / `/mm m killall` (`/mm m ka`) — Xóa mob theo tiền tố hoặc xóa hết.
- `/mm m info <TênMob>` / `/mm m stats` — Xem thông số mob & thống kê sống.
- `/mm t cast <TênSkill>` — Ép bản thân thi triển 1 skill bất kỳ để test VFX/Telegraph.
- `/mm t mechanic <dòng_mechanic>` — Chạy thử trực tiếp 1 dòng mechanic (ví dụ: `damage{a=10} @Target`).
- `/mm t addthreat <số>` / `reducethreat <số>` — Cộng/trừ điểm đe dọa thử nghiệm cho ThreatTable.
- `/mm signal <UUID> <tên_tín_hiệu>` — Gửi tín hiệu tới mob theo UUID (`~onSignal:<tên>`).
- `/mm u activeinfo <UUID>` / `/mm u gettargetinfo` / `/mm u listallentities` — Soi toàn bộ trạng thái nội bộ (HP, Stance, ThreatTable, Tag) của mob.

### 3.3. Lệnh Item (`/mm i`) & Spawner (`/mm s`)
- `/mm i get <TênItem> [số_lượng]` · `/mm i give -d <Player> <TênItem> [số_lượng]` · `/mm i list` · `/mm i import <TênItem> [file]`
- `/mm s create <TênSpawner>[:Nhóm] <TênMob>` · `/mm s info <Tên>` · `/mm s listnear <bán_kính>` · `/mm s resettimers <Tên>` · `/mm s activate <Tên>`

### 3.4. Phân quyền
- `mythicmobs.admin`: Toàn quyền tất cả lệnh.
- `mythicmobs.command.<lệnh>` (ví dụ `mythicmobs.command.mobs.list`, `mythicmobs.command.test.cast`, `mythicmobs.command.signal`).

---

## 4. Cấu Hình Tổng Quát `config.yml` (`配置.md`)

Các khóa quan trọng trong `plugins/MythicMobs/config.yml` cần chú ý khi tối ưu server Paper 26.3:
- `Clock.ClockInterval`: `1` (mức tick tối thiểu cho `~onTimer`, đổi giá trị này bắt buộc restart server).
- `Clock.CleanupInterval`: `600` (giây dọn rác thực thể không hợp lệ).
- `Targeters.Filters.Default`: cấu hình mặc định bộ lọc mục tiêu:
  - `TargetSelf: false`, `TargetArmorStands: false`, `TargetMarkers: false` *(giữ nguyên `false` để Boss không đánh nhầm `item_display`/`marker` VFX!)*.
  - `TargetCreativeMode: true` *(có thể đổi `false` nếu muốn Boss không nhắm vào Admin Creative)*.
- `Mobs.DespawnByDefault: true`, `EnableThreatTables: true`, `EnableTimerSkills: true`, `PreventOtherDropsByDefault: false`.
- `RandomSpawning.GenerateSpawnPoints: false`: Nếu dùng `RandomSpawns` chế độ `ADD`, nhớ bật `true` và cấu hình `PointsPerSecond` (`Land`, `Sea`, `Air`, `Lava`).

---

## 5. Checklist Gỡ Lỗi YAML Nhanh (`常见报错.md` · `错误排查.md` · `萌新の一百个问题.md`)

1. **Mob biến thành Skeleton thường khi spawn:** Tên `Type:` viết sai (ví dụ `fallingblock` thay vì `falling_block`), tên mob có dấu cách, hoặc chọn entity vô hại/không có thuộc tính máu hợp lệ.
2. **`~onTimer` không chạy:** Sai chữ hoa chữ thường — bắt buộc viết đúng **`~onTimer:20`** (chữ `T` viết hoa, không có dấu cách sau dấu hai chấm).
3. **`Conditions:` viết nhầm hoặc lọc sai chỗ:**
   - Lỗi chính tả `Condiitons` (phải là `Conditions` / `TargetConditions` / `TriggerConditions`).
   - Nếu trong sub-skill đã lọc `TargetConditions`, **không** viết thêm targeter phạm vi mới như `@EIR{r=16}` đằng sau nữa, vì targeter đó sẽ chọn lại toàn bộ thực thể chưa được lọc!
4. **Hành động `@Trigger` tự đánh chính Boss:** Nếu trigger là `~onTimer`, người kích hoạt là chính Boss (`@Self`) — chỉ dùng `@Trigger` với `~onAttack`, `~onDamaged`, `~onInteract`.
5. **Skill có `Damage` đánh ra 1 máu hoặc không dính:**
   - Quái dính bất tử miễn sát thương tick (`DamageModifiers` hoặc `preventimmunity=true` bị thiếu khi đánh liên thanh nhiều hit trong 10 ticks).
   - Quên `hnp=true` (`hitnonplayers`) trên `projectile` khi muốn đạn trúng cả mob không phải người chơi.
6. **Lỗi `spigot.yml` giới hạn Max Health:** Trong Paper/Spigot, kiểm tra `settings.attribute.maxHealth.max` trong `spigot.yml` nếu Boss đặt máu trên `2048` bị cắt trần.
7. **Tụt TPS khi viết targeter:** Tuyệt đối tránh `@PIR{r=1024}` hay phạm vi hàng trăm block trong `~onTimer`; giữ bán kính kiểm tra vừa đủ (thường `<= 48–64` block).
8. **Lỗi `SavedData` khi crash server:** Nếu server sập khiến `/mm` báo `NullPointerException` ở `MobRegistry` hoặc `PlayerManager`, tắt server, xóa thư mục `plugins/MythicMobs/SavedData/` và khởi động lại.
