# BÁO CÁO GIAI ĐOẠN 5 — THU HẸP PLUGIN (`PHASE 5: PLUGIN SHRINK`)

> **Dự án:** Trip Monogatari (`Paper 26.3` · `Java 25 LTS` · `100% Vanilla Client 26.3` · `Zero-Shader`)  
> **Ngày hoàn tất kiểm định tĩnh & unit test:** `2026-12-14`  
> **Trạng thái chính thức:** **`IMPLEMENTED`** *(chưa **`TESTED`** — chỉ chuyển `TESTED` sau khi chạy thực nghiệm Giai đoạn 6 trên server Paper 26.3 thật)*  
> **Tài liệu nguồn:** [`BAT_DAU_CHUYEN_DOI_PLUGIN_SANG_DATAPACK.md`](BAT_DAU_CHUYEN_DOI_PLUGIN_SANG_DATAPACK.md) (Mục Giai đoạn 5), [`STATUS.md`](STATUS.md), [`.ai/DATAPACK_FIRST_ARCHITECTURE.md`](.ai/DATAPACK_FIRST_ARCHITECTURE.md), [`.ai/PLUGIN_EXCEPTION_REGISTER.md`](.ai/PLUGIN_EXCEPTION_REGISTER.md).

---

## 1. Tóm Tắt Kiến Trúc Sau Giai Đoạn 5 (Minimal Kernel)

`TripMonogatariCore` đã được thu hẹp về mô hình **Minimal Kernel** (chỉ khởi tạo và đăng ký đúng các ngoại lệ kỹ thuật đã chứng minh trong `.ai/PLUGIN_EXCEPTION_REGISTER.md`). Toàn bộ 10 nhóm logic đã chuyển sang Datapack 26.3 ở Đợt 1–4 **không còn khởi tạo đối tượng hay đăng ký listener nhàn rỗi** khi khởi động ở cấu hình mặc định, nhưng **vẫn giữ nguyên mã nguồn & cờ rollback** trong `config.yml` để bật lại tức thì nếu cần trong Giai đoạn 6.

| Lớp sở hữu | Thành phần chạy mặc định (Production / Default `config.yml`) | Trạng thái |
|---|---|---|
| **Datapack 26.3 (`zzzz_trip_monogatari_26_3.zip`)** | EndPortalGuard, Thirst/Temp + Unified ActionBar HUD, Waystones 16 điểm (`dialog`), WHQ Bàn Tế Rèn 3D & Combat/Geode, Curios 6 Ô (`dialog`) + Ironclad Counter, 8 Tộc × 9 Nguyên Tố (`dialog` + Ấn Thức Tỉnh + 9 kỹ năng), 20 Boss DropTables co-op, Boss Dynamic HP Scaling V1 + Solo `×0.75` HP, Rank Bàn Tế I–III, Ôn Dịch Blighted Marrow + Purify, `TRIP_DUMMY` Live 5s DPS, 16 Mắt Ender 3D, 40 món SOL, 28 Loài Cá, 4 Tab Thành Tựu (`92` mốc), `Fast Leaf Decay` | `IMPLEMENTED` |
| **Java Minimal Kernel (`TripMonogatariCore-1.0.0.jar`)** | 1. `CustomItemCraftGuard` (bảo vệ item `trip_monogatari:*` ở lưới chế tạo/ghép sửa vanilla)<br>2. `BackpackManager` (Ba Lô 3D cầm tay `9 → 180` ô · 4 trang · chứa Shulker Box · bọc 3×3)<br>3. `BossMechanicsListener` (chỉ nhân đồng bộ: Phase Gate clamp `65/45/35%`, Phylactery Immortal, nhân/giảm damage góc mặt/parry/recovery/solo `×0.85`, Fatigue 24h UTC)<br>4. `BossCombatListener` (chỉ bộ đếm Multi-role Contribution DMG/Heal/Tank; tắt HP Scaling)<br>5. `EquipmentSetBonusListener` (chỉ hook `EntityRegainHealthEvent` `-10%` Soul Decay; tắt toàn bộ proc WHQ đã về DP) | `IMPLEMENTED` |
| **Plugin Ngoài Phạm Vi / Tạm Giữ** | `GravesX-2026.4.9.3.jar` (`NOT_IN_MIGRATION_SCOPE`, đã sửa `death.entity: true` & `death.environmental: true`), `BetterModel 3.8` (`NEEDS_TECHNICAL_VALIDATION`, Quyết định D4), `MythicMobs 5.14` (`NEEDS_TECHNICAL_VALIDATION`, DropTables ủy quyền 1 dòng sang DP), và 6 plugin hạ tầng (`EssentialsX`, `PlaceholderAPI`, `VaultUnlocked`, `Multiverse-Core`, `Chunky`, `SkinsRestorer`). **`oraxen-1.221.0.jar`** bỏ triển khai (`REJECTED`). | `APPROVED` / `NEEDS_TECHNICAL_VALIDATION` |

---

## 2. Đối Chiếu Đầy Đủ 7 Hạng Mục Bắt Buộc Của Giai Đoạn 5

### 2.1. Tắt logic plugin đã được thay thế & Loại bỏ listener nhàn rỗi
- [`TripMonogatariPlugin.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/TripMonogatariPlugin.java):
  - Đổi toàn bộ giá trị mặc định fallback của các module đã chuyển sang Datapack thành `false` (và các cờ `datapack-owned` thành `true`).
  - Áp dụng **khởi tạo lười (lazy instantiation)**: chỉ khởi tạo và gọi `registerEvents(...)` khi cờ rollback trong `config.yml` bật `true`. Ở cấu hình mặc định: **0 object / 0 listener / 0 task** được tạo cho `EndPortalGuardListener`, `ThirstTempTask`, `WaystoneManager`, `SmithingEquipmentListener`, `CuriosGuiManager`, `IroncladCounterListener`, `CorpseGraveManager`, và toàn bộ 7 class trong gói `character.*`.
  - In bảng tóm tắt `[Java Kernel Active]` và `[Datapack-Owned]` rõ ràng trong log khởi động server.

### 2.2. Xác nhận không còn module nào phụ thuộc vào module đã tắt
- [`TripCommand.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/command/TripCommand.java): Null-safe cho mọi tham chiếu module rollback (`curios`, `waystones`, `graves`, `characterGui`, `raceManager`, `elementManager`, `awakeningManager`, `elementSkillManager`, `profileStorage`, `bossCombat`, `bossMechanics`, `backpacks`).
- [`ElementSkillManager.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/character/ElementSkillManager.java): Bọc kiểm tra `if (bossCombat != null)` trước khi gọi `isTrackedBoss(...)` để tránh NPE khi bật rollback `race-element` nhưng tắt `boss-system`.
- [`CustomItemCraftGuard.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/guard/CustomItemCraftGuard.java):
  - Không còn return sớm khi `preparedResult` là Ba Lô/WHQ — chỉ miễn trừ đúng ô đầu vào hợp lệ (`slot 4` cho nâng cấp Ba Lô 3×3; `slot 1` cho bản mẫu WHQ khi rollback) và vẫn quét toàn bộ 8 ô còn lại để ngăn người chơi vô tình đốt Trophy/Di Vật/Vũ Khí Boss.
  - Bổ sung hàm tĩnh `hasTripCustomData(String componentSnbt)` chỉ quét bên trong khối `minecraft:custom_data={...}`, loại bỏ nguy cơ chặn nhầm tên đe (Anvil) hoặc sách ghi chữ chứa `"trip_monogatari:"`.
- [`BackpackManager.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/survival/BackpackManager.java):
  - Đã chặn `SWAP_OFFHAND`, `InventoryDragEvent`, thêm `saveAllOpenSync()` trong `onDisable()`.
  - Bắt buộc người chơi phải mang theo Ba Lô Lữ Hành trong túi đồ (`findHeldOrAnyBackpack(player) != null`) khi gọi `/trip backpack` hoặc bấm nút mở kho trong GUI Nâng Cấp (ngăn bypass mở kho từ xa mà không cần chế tạo Ba Lô).

### 2.3. Kiểm tra log, biên dịch & cảnh báo runtime
- [`gradle.properties`](plugin-source/TripMonogatariCore/gradle.properties) & [`build.gradle.kts`](plugin-source/TripMonogatariCore/build.gradle.kts): Khóa chính xác tọa độ Maven Paper 26.3 là `26.3.build.220-stable` và bổ sung `testImplementation` cho `paper-api`.
- Thay toàn bộ 11 lời gọi `DataComponentTypes.CUSTOM_DATA` (không tồn tại trong Paper 26.3 API) bằng `getItemMeta().getAsComponentString()`.
- [`RaceManager.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/character/RaceManager.java): Chuyển `setDuration(int)` đã deprecated sang `setDuration(float)` kèm chặn `duration > 0f`.
- Kết quả biên dịch & kiểm thử trên **JDK 25.0.5.1 LTS (`Temurin-25`) + Gradle 9.9.3**:
  - `gradle clean test build --no-daemon` → **`BUILD SUCCESSFUL`** (tạo `plugin-source/TripMonogatariCore/build/libs/TripMonogatariCore-1.0.0.jar`, `236,584` bytes).
  - **`8/8` bộ test JUnit 5 (`43/43` test case) PASS, `0` failures, `0` errors:**
    - `BackpackManagerTest` (`4`), `BossContributionTrackerTest` (`3`), `BossMechanicsEngineTest` (`14`), `BossScalingCalculatorTest` (`6`), `IroncladCounterStateTest` (`4`), `Phase5KernelConfigTest` (`4`), `RaceBalanceRulesTest` (`5`), `SmithingEquipmentTest` (`3`).

### 2.4. Kiểm tra Database & dữ liệu hiện có
- [`DatabaseManager.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/db/DatabaseManager.java):
  - Bổ sung hàm thuần `resolveRequiredTables(backpacks, bossFatigue, curios, waystones, graves, raceElement)` đã được unit test trong [`Phase5KernelConfigTest.java`](plugin-source/TripMonogatariCore/src/test/java/com/tripmonogatari/core/Phase5KernelConfigTest.java).
  - Trên database mới ở chế độ Minimal Kernel, chỉ khởi tạo **3 bảng thực sự sử dụng**: `meta`, `handheld_backpacks`, `boss_fatigue` (không tạo 5 bảng rác `curios_slots`, `waystones`, `graves`, `player_profiles`, `profile_audit_log`).
  - **Không bao giờ `DROP TABLE`** các bảng cũ nếu mở lại database từng dùng trước đó (bảo toàn 100% đường rollback).
  - Gia cố `runSync()` (khôi phục `Thread.currentThread().interrupt()` khi bị ngắt, log `e.toString()`) và `shutdown()` (chờ tối đa 2 giây sau `shutdownNow()` trước khi đóng kết nối SQLite).

### 2.5. Kiểm tra lệnh & phân quyền
- [`TripCommand.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/command/TripCommand.java):
  - Các lệnh đã chuyển Datapack (`/trip curios`, `/trip character`, `/trip waystone`, `/trip rank`, `/trip grave`) trả thông báo hướng dẫn người chơi dùng đúng `/trigger tm_*` hoặc `/graves` (GravesX).
  - `/trip status` in đầy đủ trạng thái Minimal Kernel (`[Java Kernel Active]` vs `[Datapack-Owned]`, kèm trạng thái từng cờ).
  - `suggest(...)` lọc gợi ý tab-completion động theo quyền `tripmonogatari.admin` (ẩn `admin`/`reload` với người chơi thường) và ẩn các subcommand rollback đang tắt.

### 2.6. Kiểm tra hiệu năng & cổng xác thực tự động
- Bổ sung cổng `[PHASE5-CHECK]` (`check_phase5_plugin_shrink()`) vào [`tests/validate.py`](tests/validate.py), tự động kiểm tra mỗi lần chạy:
  1. `config.yml` không có thực thi trùng lặp (tất cả 10 cờ đã chuyển đều tắt / `datapack-owned: true`).
  2. `paper-plugin.yml` không còn phụ thuộc thừa `Oraxen`, `PlaceholderAPI`.
  3. Toàn bộ 20 bảng rơi trong `plugin-config/MythicMobs/DropTables/trip_boss_drops.yml` ủy quyền sạch sang `trip_monogatari:boss_system/drops/*` (không còn lệnh thực thi `<trigger.name>` ngoài dòng comment).
  4. Không còn lời gọi `boss_vfx/*` thiếu `execute at <caster.uuid>` (tránh sai chiều Nether/End).
  5. `plugin-config/GravesX/config/grave.yml` giữ đúng `death.entity: true` và `death.environmental: true`.
- Kết quả chạy `tests/validate.py` sau cùng:
  - **`dp_lint` (target 26.3):** `478` JSON files, `530` mcfunctions, `612` RP JSON files — **`0` errors**.
  - **`[RP-CHECK]` & `[DIST-RP-CHECK]`:** `274` item defs, `332` models, `465` PNGs; `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` (`4,526` files · `19.60 MB` · SHA-1 `b572982d8073e2a5ac09f602f4165033a94ca303`) — **0 shaders**.
  - **`[PLUGIN-CHECK]` & `[PHASE5-CHECK]`:** `22` `.bbmodel`, `32` MythicMobs mobs, `147` skills, `20` drop tables — **`ALL CHECKS PASSED: 0 errors, 0 warnings`**.

### 2.7. Loại bỏ dependency không còn dùng
- [`paper-plugin.yml`](plugin-source/TripMonogatariCore/src/main/resources/paper-plugin.yml):
  - Đã xóa `Oraxen` và `PlaceholderAPI` khỏi danh sách `dependencies.server` của `TripMonogatariCore`.
  - Giữ `MythicMobs` ở chế độ `required: false, join-classpath: false` (chỉ kiểm tra qua tag/command, 0 compile coupling).
- **Bảo toàn `server-plugins/`:** Không xóa `PlaceholderAPI-2.12.3.jar` khỏi `server-plugins/` vì các plugin hạ tầng (`GravesX`, `Multiverse-Core`, `SkinsRestorer`) vẫn sử dụng; `oraxen-1.221.0.jar` tiếp tục được đánh dấu không chép khi triển khai (`INSTALL_PAPER_26_3.md`).

---

## 3. Quy Trình Rollback Tức Thì (Nếu Phát Hiện Lỗi Khi Test Live GĐ6)

1. **Rollback từng module bằng cấu hình:** Mở `plugins/TripMonogatariCore/config.yml`, bật lại cờ module tương ứng (ví dụ `curios.enabled: true` hoặc `boss-system.datapack-owned.scaling: false`) và khởi động lại server (`TripMonogatariPlugin` sẽ tự khởi tạo listener + bảng SQLite tương ứng).
2. **Bản sao lưu toàn bộ trước chuyển đổi:** Được lưu nguyên vẹn tại `scratch/pre_migration_backup/` trong thư mục hội thoại.
3. **Không mất mã nguồn:** Toàn bộ 28 file `.java` nguồn và file cấu hình gốc vẫn còn trong repo, chưa xóa cho tới khi hoàn tất Giai đoạn 6 (`TESTED`).

---

## 4. Hạng Mục Chờ Kiểm Thử Live Giai Đoạn 6 (Để Đạt `TESTED`)

> Mọi mục dưới đây hiện ở trạng thái **`IMPLEMENTED`** và bắt buộc phải chạy kiểm chứng trực tiếp trên **Paper 26.3 (Java 25 LTS) + Vanilla Client 26.3** trước khi đánh dấu `TESTED`:

1. **Khởi động & Log:** Chép `TripMonogatariCore-1.0.0.jar`, `27` datapack `dist/datapacks/*.zip`, `trip_monogatari_unified_rp_26_3.zip` (SHA-1 `b572982d8073e2a5ac09f602f4165033a94ca303`) lên Paper 26.3; xác nhận log khởi động `[Java Kernel Active]` / `[Datapack-Owned]` sạch lỗi, DB SQLite mới chỉ tạo 3 bảng `{meta, handheld_backpacks, boss_fatigue}`, và `/trip status` hiển thị chuẩn.
2. **Đường dẫn Datapack-First Đợt 1–3:**
   - EndPortalGuard (thử click mắt Ender vanilla ở góc lệch & mắt trade dân làng).
   - Thirst/Temp HUD + hồi nước + reset khi chết.
   - Waystones (`Shift + Chuột phải` Lodestone / `/trigger tm_waystone` + `dialog/waystones.json` + CD 45s + tải chunk khi `/tp`).
   - WHQ Bàn Tế Rèn 3D (nâng cấp giữ 100% enchant, khóa nhánh Stellarity, nhân bản 7 Kim Cương → 2 Template, Soul Decay `-10%` heal từ Java).
   - Curios 6 Ô (`/trigger tm_curios`, trần B2, chặn Stellarity trinket, `Ironclad Counter` phản chấn 100% DP).
   - 8 Tộc × 9 Nguyên Tố (`/trigger tm_char`, rút 3 chọn 1 bền vững, Ấn Thức Tỉnh chuột phải + `/trigger tm_skill` + kiểm chứng lực đẩy `Gale Dash` khi mặc giáp Netherite KB-resist 40%).
   - 20 Boss DropTables co-op 48b, Boss Dynamic HP Scaling V1 + Solo `×0.75` HP, Rank Bàn Tế I–III (`/trigger tm_rank`), Ôn Dịch Blighted Marrow + Sữa/Purify, `TRIP_DUMMY` (`/trigger tm_dummy`).
3. **Nhân Java Minimal Kernel & Ngoại lệ:**
   - `CustomItemCraftGuard` (bảo vệ Trophy/Vũ Khí Boss ở cả 8 ô ngoài khi nâng cấp Ba Lô 3×3 và không chặn nhầm item đổi tên Anvil).
   - `BackpackManager` (từ chối `/trip backpack` khi không mang Ba Lô; mở/đóng/chuyển trang `9→180` ô; nhét Shulker Box; chặn lồng Ba Lô & `SWAP_OFFHAND`; kiểm chứng `saveAllOpenSync()` khi `/stop`).
   - `BossMechanicsListener` (Phase Gate clamp `65/45/35%`, Phylactery Immortal, Fatigue 24h UTC) & `BossCombatListener` (BXH Multi-role Contribution).
   - `GravesX` (tạo bia mộ khi chết bởi Boss/Quái/Lava/Rơi) và benchmark TPS/MSPT `spark` với `BetterModel 3.8` + `MythicMobs 5.14` (3–5 Boss đồng thời).
