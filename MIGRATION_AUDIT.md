# MIGRATION_AUDIT.md — Kiểm Kê Giai Đoạn 0 (Datapack-First Migration)

> **Dự án:** Trip Monogatari · **Mục tiêu:** Chuyển đổi kiến trúc theo luật **Datapack-First, Plugin-Only-When-Necessary** (`BAT_DAU_CHUYEN_DOI_PLUGIN_SANG_DATAPACK.md`)  
> **Trạng thái chiến dịch:** Đã hoàn tất Giai đoạn 0 (khảo sát), sửa toàn bộ lỗi GĐ0 đã xác minh, tạo đủ bộ tài liệu kiến trúc (`AGENTS.md`, `.ai/DATAPACK_FIRST_ARCHITECTURE.md`, `.ai/PLUGIN_EXCEPTION_REGISTER.md`, `BOSS_20_AUDIT.md`), triển khai **Đợt 1 → Đợt 4 (`IMPLEMENTED`)**, và hoàn tất **Giai đoạn 5 — Thu hẹp Plugin (`TripMonogatariCore` Minimal Kernel, [`PHASE5_PLUGIN_SHRINK_REPORT.md`](PHASE5_PLUGIN_SHRINK_REPORT.md))**. Toàn bộ mã Java & cấu hình cũ vẫn được giữ nguyên (lazy-disabled mặc định qua `config.yml`) để rollback tức thì cho tới khi kiểm thử live trên Paper 26.3 (`TESTED`).  
> **Phân biệt trung thực:** `TripMonogatariCore-1.0.0.jar` (`298,238` B) đã biên dịch sạch & pass `11/11` bộ test JUnit 5 (`61/61` tests), `TripMonogatariTestSuite-1.0.0.jar` (`185,737` B) pass `8/8` bộ test (`25/25` tests) = **`86/86` JUnit 5 tests PASS** trên **JDK 25 + Paper `26.3.build.220-stable`**, cùng `tests/validate.py` (`0` errors, `0` warnings, đã mở rộng kiểm tra đủ Đợt A–E V4). Toàn bộ **6 Đợt V4 (Đợt A: UX vật lý/Waystone W1/Hộp Cổ Vật; Đợt B: 22 Boss → 100% Datapack + Hitbox đa vùng; Đợt C: True Ending Dragon Add-on + 26 NeoEnchant; Đợt D1: Spirit Realm + 4 Nguyên Tố Bending + SQLite v5; Đợt D2: 5 Chức Nghiệp Skill Tree mở rộng; Đợt E: Câu Cá Tide V2 End-Safe)** đã đạt mức **`IMPLEMENTED`** — chỉ chuyển `TESTED` sau kiểm thử live trên Paper 26.3!  
> **Quyết định mới nhất của người dùng:** Giữ nguyên plugin bên ngoài **`GravesX`** (`NOT_IN_MIGRATION_SCOPE`) — không tái hiện hay chuyển đổi hệ thống Bia Mộ sang Datapack.

---

## 1. Xác Nhận Môi Trường Mục Tiêu & Tài Liệu Bắt Buộc

### 1.1. Môi trường mục tiêu (xác thực từ `STATUS.md`, `INSTALL_PAPER_26_3.md`, `build.gradle.kts`, `pack.mcmeta`)
- **Branch Git:** `main` (đang có các thay đổi chưa commit từ đợt dọn asset & rework trước đó — chưa đụng chạm trong Giai đoạn 0).
- **Minecraft / Server:** Minecraft Java Edition **26.3** · **PaperMC 26.3** (`paper-api:26.3-R0.1-SNAPSHOT`) · **Java 25 LTS**.
- **Client & RP:** **100% Vanilla Client 26.3** · **Zero-Shader** · **1 Unified Resource Pack duy nhất** (`dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip`).
- **Datapack format:** `datapack/trip_monogatari/pack.mcmeta` (`min_format: [121, 0]`, `max_format: [121, 99]`), 2 namespace (`minecraft`, `trip_monogatari`), 409 JSON + 374 `.mcfunction` + 2 `.nbt`.
- **Tương thích bắt buộc:** Không ghi đè namespace/loot table của **Stellarity 6.0.1** và **25 Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Nullscape`, `Dungeons & Taverns` + 9 Overhauls, `Crop & Kettle v1.4`, `Timber`, ...).

### 1.2. Tình trạng tài liệu bắt buộc (Section 2.1)
| Tài liệu | Trạng thái trong repo | Ghi chú |
|---|---|---|
| `.AGENT.md` | **Đã đọc** | Tồn tại ở root (lưu ý tên là `.AGENT.md`, không phải `AGENTS.md`). |
| `AGENTS.md` | **THIẾU** | Chưa tồn tại tại root repository. |
| `STATUS.md` | **Đã đọc** | Nguồn sự thật duy nhất (phát hiện lệch nhỏ mục A4: ghi 175 advancement trong khi thực tế trên đĩa là 180). |
| `.ai/DATAPACK_FIRST_ARCHITECTURE.md` | **THIẾU** | Thư mục `.ai/` chưa tồn tại. |
| `.ai/PLUGIN_EXCEPTION_REGISTER.md` | **THIẾU** | Cần tạo ở Giai đoạn 1 sau khi người dùng duyệt kế hoạch & các ngoại lệ. |
| `README.md` | **Đã đọc** | Tổng quan kiến trúc, lệnh và pipeline `tools/`. |
| `INSTALL_PAPER_26_3.md` | **Đã đọc** | Danh sách 9 plugin nền + quy trình cài đặt 4 bước. |
| `BAT_DAU_CHUYEN_DOI_PLUGIN_SANG_DATAPACK.md` | **Đã đọc** | Luật cứng và quy trình 7 giai đoạn (0 → 6). |
| `specs/` (3 file) & `inventory/` (5 file) | **Đã đọc** | Đủ đặc tả Boss V3, Race & Element V0.2, 16 Mắt Ender, 20 Boss, 24 Vũ khí, SOL & Câu cá, WHQ Equipment. |

---

## 2. Hiện Trạng Codebase (Số Liệu Đếm Thực Tế Trên Đĩa)

1. **Java Plugin `TripMonogatariCore`** (`plugin-source/TripMonogatariCore/`):
   - **28 file `.java` chính (7.540 dòng)** + **7 file unit test JUnit 5 (719 dòng)** + **3 file `.yml` (395 dòng)** (`paper-plugin.yml`, `config.yml`, `boss-mechanics.yml`).
   - **SQLite WAL (`schema_version = 4`, 8 bảng):** `meta`, `curios_slots`, `waystones`, `graves`, `player_profiles`, `boss_fatigue`, `profile_audit_log`, `handheld_backpacks`.
   - **0 import API Java trực tiếp** tới MythicMobs, BetterModel, PlaceholderAPI, Oraxen, Vault hay GravesX — toàn bộ tích hợp chỉ là kiểm tra `customName()`/scoreboard tag/PDC/`custom_data` hoặc gọi lệnh.
2. **Datapack lõi `trip_monogatari`** (`datapack/trip_monogatari/`):
   - **786 file:** 409 `.json`, 374 `.mcfunction`, 2 `.nbt`, 1 `pack.mcmeta`.
   - Đã chạy bằng Datapack thuần: **16 Mắt Ender 3D × Stellarity**, **40 món SOL**, **28 Loài Cá + VFX Câu Dung Nham**, **24 Phần Thưởng Boss V2 + 12 `_technical` enchantments**, **Bàn Tế Rèn 3D & 6 Bàn Tế Triệu Hồi + 14 Thủ Hộ**, **17 hàm 3D `boss_vfx/*`**, **7 native 26.3 `dialog`**, **180 advancements (4 tab 92 mốc + 40 SOL + 48 event)**, **Đấu Trường Tremorzilla Jigsaw 51×23×37**, **Fast Leaf Decay**.
3. **MythicMobs & BetterModel** (`plugin-config/`):
   - **MythicMobs:** 32 Mob (22 Boss + 9 Add + 1 `TRIP_DUMMY`), **147 Skill entries**, **20 DropTables** (66 lệnh `loot give` gọi thẳng loot table của Datapack).
   - **BetterModel:** 22 file `.bbmodel` (54–235 cube/model), 189 lời gọi `state{...}` khớp 100% animation.
   - **Hook MythicMobs ↔ hệ thống khác:** 33 lệnh `/trip admin <recover|parry|interrupt>`, 12 lệnh gọi `trip_monogatari:boss_vfx/*`, 6 lệnh gắn scoreboard tag cho Add.

---

## 3. Bảng Kiểm Kê Đầy Đủ Các Module Plugin / Java / MythicMobs / BetterModel

| # | Module | Chức năng hiện tại | Nơi xử lý hiện tại | Datapack 26.3 làm được gì? | Phần bắt buộc/cần xác minh ở Plugin | Trạng thái | Mức rủi ro |
|---|---|---|---|---|---|---|---|
| 1 | **End Portal Guard** | Chặn chuột phải `ENDER_EYE` thường lên `end_portal_frame` | `core/guard/EndPortalGuardListener.java` (54 dòng) | Datapack đã khóa recipe `ender_eye` & quét khung cổng; dùng `interaction` hitbox phủ khung + fallback advancement `item_used_on_block` tự xóa mắt vanilla & hoàn trả. | Không cần (cần test góc click lệch & mắt trade dân làng trên Paper 26.3). | `DATAPACK_MIGRATABLE` | **Rất thấp** |
| 2 | **Thirst & Temperature HUD** | Nhiệt độ theo biome/chiều không gian, Khát 0–20, Slowness/Weakness/Freeze, ActionBar hợp nhất | `core/survival/ThirstTempTask.java` (139 dòng) | Staggered loop `40t`, biome tags, `consume_item` hồi nước, `deaths` reset, `title actionbar` hợp nhất với CD kỹ năng Nguyên Tố. | Vanilla không sửa được NBT `TicksFrozen` trên Player (mất viền băng xanh màn hình, thay bằng `/damage minecraft:freeze` + Slowness hoặc giữ 3 dòng helper). | `DATAPACK_MIGRATABLE` | **Thấp** |
| 3 | **Waystones** | `Shift + Chuột phải` Lodestone lưu tối đa 16 điểm; dịch chuyển hồi chiêu 45s | `core/survival/WaystoneManager.java` (156 dòng) | `data storage` lưu danh sách 16 điểm + menu native 26.3 **`dialog`** bấm chọn điểm (UX tốt hơn gõ lệnh) + macro `$execute in $(dim) run tp` + CD `900t`. | Cần xác minh 2 điểm trên Paper 26.3: (1) `any_block_use` có bắn khi bấm tay không vào Lodestone không (nếu không → dùng La bàn/Cuộn Waystone hoặc 10 dòng listener); (2) spike tải chunk của `/tp` đồng bộ so với `teleportAsync`. | `DATAPACK_MIGRATABLE` *(trigger: `NEEDS_TECHNICAL_VALIDATION`)* | **Thấp** |
| 4 | **Ironclad Counter (Bao Tay Thiết Kỵ)** | Tích 1–3 Chấn Lực khi bị đánh → đòn cận chiến tiếp nổ sóng phép 3b | `core/curios/IroncladCounterState.java` (106 dòng), `IroncladCounterListener.java` (208 dòng) | **100% Datapack:** `CuriosGuiManager` chỉ cần bật/tắt 1 tag `tm.curio.ironclad_gauntlets`; Datapack xử lý toàn bộ `entity_hurt_player` tích tầng (ICD 1.5s, 10s), `player_hurt_entity` nổ phép macro, `Motion` đẩy mob & VFX `sonic_boom`. | Không (chỉ đọc 1 tag do Curios GUI phát ra). | `DATAPACK_MIGRATABLE` | **Thấp** |
| 5 | **WHQ Set Bonus & Weapon/Tool Procs** | Set 4/4 Warden/Hell/Quartz, 11 proc vũ khí/công cụ, rớt 1.5% Template khi đào Amethyst Geode | `core/equipment/EquipmentSetBonusListener.java` (501 dòng) | **~80% Datapack:** predicate giáp 4/4, Resonant Sense (1s), Echo Disruption, Soul Decay DoT, Crystal Charge & Prismatic Pulse, toàn bộ 11 proc vũ khí/công cụ (`_technical` enchantments + `player_killed_entity` + `projectile_spawned`), và rớt Template Geode qua `minecraft.mined:*` (0 đè loot table). | **Chứng minh cần Plugin:** giảm `-10%` hồi máu (`EntityRegainHealthEvent` của Hell 4/4). **Cần prototype 26.3:** giảm sát thương % nhỏ (`damage_protection` EPF vs trần Protection IV), rút ngắn thời lượng Potion (`effects_changed` macro), tăng `+5%` damage lên mob bị đánh dấu với mọi vũ khí. | `DATAPACK_PARTIALLY_MIGRATABLE` | **Trung bình** |
| 6 | **8 Tộc × 9 Nguyên Tố & Character GUI** | Chọn 1/8 Tộc, thức tỉnh 3 ứng viên chọn 1, 9 kỹ năng kích hoạt `Shift+F`, cooldown bền vững, audit log | `core/character/*.java` (11 file, 2.378 dòng) | **~80–85% Datapack:** thay 3 Chest GUI bằng native 26.3 **`dialog`**, lưu profile & 3 ứng viên vào `data storage`, thuộc tính 26.3 gốc (`step_height`, `fall_damage_multiplier`, `block_break_speed`, `water_movement_efficiency`, **`oxygen_bonus`**, **`burning_time`**), Human +15% quest XP trực tiếp trong advancement, và 7–8/9 kỹ năng Nguyên Tố (`Flame Burst`, `Water Pulse`, `Thunder Strike`, `Frost Lance`, `Holy Ray`, `Shadow Step`, `Rift Pull`, `Stone Guard` via Absorption). | **Chứng minh cần Plugin:** bắt & hủy `Shift + F` (`PlayerSwapHandItemsEvent` — ~15 dòng phát tín hiệu gọi hàm DP, trừ khi đổi nút cast sang item chuột phải/`/trigger`). **Cần prototype 26.3:** lực lướt `Gale Dash` trên Player (`wind_charge`/explode vs KB-resist 40% Netherite), rút ngắn Curse/Wither của Thiên Tộc, giảm % sát thương độc quyền (Người Lùn/Long Duệ/Thú Nhân), audit log UTC ngoài game. | `DATAPACK_PARTIALLY_MIGRATABLE` | **Trung bình** |
| 7 | **Boss Scaling & Multi-Role Contribution** | Scale HP Boss theo đường cong V1 + solo ×0.75, BXH đóng góp (DMG + Heal + Tank), +300 EXP co-op | `core/boss/BossScalingCalculator.java` (159 dòng), `BossCombatListener.java` (356 dòng) | **Scaling HP & BXH/EXP → Datapack:** đếm `@a[distance=..48,gamemode=survival]` mỗi 5s, bảng tra 40 hệ số dựng sẵn (4 hạng × 10 người) áp qua macro `attribute max_health` + giữ nguyên % máu; xuất BXH `tellraw` & `/xp add`. | **Chứng minh cần Plugin:** đo chính xác đóng góp đa vai trò theo từng người trong combat đông người (`getFinalDamage()`, `EntityRegainHealthEvent` chống overheal + khóa tự gây sát thương 4s, `DamageModifier.BLOCKING`/`ABSORPTION` cho Tank) → chỉ cần 1 bộ đếm nhỏ ghi điểm ra scoreboard cho Datapack. | `DATAPACK_PARTIALLY_MIGRATABLE` | **Trung bình** |
| 8 | **Boss Mechanics V3 (Engine & Listener)** | Phase Gate kẹp HP 65/45/35%, Recovery/Parry/Interrupt, cơ chế chữ ký 20 Boss, Fatigue 24h, Rank Bàn Tế I–III, `TRIP_DUMMY` | `core/boss/BossMechanicsEngine.java` (369 dòng), `BossMechanicsListener.java` (979 dòng), `boss-mechanics.yml` (229 dòng) | **Chuyển sang Datapack:** Rank Bàn Tế I–III (gắn thẳng native attribute `attack_damage` `+4%/cấp` qua `item_modifier` + `dialog`/Altar), 5 stack Ôn Dịch Blighted Marrow + Sữa/Purify Beacon, Thính Giác The Forsaken (scoreboard noise), kích hoạt stagger khi phá Add (Pylon/Blood Sac/Lux Meteor), Grimgar Rage timer, `TRIP_DUMMY` đo DPS 5s. | **Chứng minh cần Plugin:** (1) Kẹp HP đồng bộ tại Phase Gate & Phylactery The Immortal trước khi đòn burst làm tụt/chết boss (`EntityDamageEvent`); (2) Nhân/giảm sát thương tiền-tính-toán theo góc mặt/parry/recovery/solo `×0.85`; (3) Fatigue **24 giờ đồng hồ thực UTC** (Datapack chỉ có `gametime`, dừng khi tắt server). | `DATAPACK_PARTIALLY_MIGRATABLE` | **Cao** |
| 9 | **Custom Item Craft Guard** | Chặn dùng item `trip_monogatari:*` vào công thức vanilla hoặc ghép sửa `repairitem` | `core/guard/CustomItemCraftGuard.java` (72 dòng) | Không làm được ở mức recipe vanilla: `crafting_*` & `repairitem` chỉ khớp Item ID/`#tag`, **không kiểm tra được `minecraft:custom_data` hay `item_model`**. | Giữ nguyên listener ~50–70 dòng `PrepareItemCraftEvent` để chống mất đồ custom. | `PLUGIN_REQUIRED` | **Thấp** |
| 10 | **WHQ Smithing & Template Duplication** | Nâng Netherite + Template + Core trên Smithing Table giữ 100% enchant, khóa nhánh Stellarity, nhân bản 7 Kim Cương → 2 Template | `core/equipment/SmithingEquipmentListener.java` (332 dòng) | **Nếu giữ UX Smithing Table & 3×3:** Vanilla `smithing_transform`/`crafting_shaped` **không lọc được `custom_data`**, không chặn ghi đè giáp Stellarity hay nâng chéo nhánh. **Nếu người dùng đồng ý đổi UX sang Bàn Tế Rèn 3D (Altar):** chuyển được **100% Datapack**. | Giữ `PrepareSmithingEvent` + `PrepareItemCraftEvent` nếu giữ UX Smithing Table (hoặc bỏ 100% nếu chuyển sang Bàn Tế). | `PLUGIN_REQUIRED` *(nếu giữ Smithing Table)* | **Trung bình** |
| 11 | **Curios 6-Slot Inventory GUI** | Khoang 6 ô phụ kiện lưu SQLite chống dupe, chặn trinket Stellarity, cộng dồn & áp trần thuộc tính | `core/curios/CuriosGuiManager.java` (399 dòng) | MC 26.3 `dialog` không có ô kéo-thả vật phẩm thật (`ItemStack`). *(Chỉ chuyển được 100% DP nếu người dùng chấp nhận bỏ Chest GUI, đổi sang menu `dialog` "đeo món đang cầm tay chính").* | Giữ Chest GUI 6 ô + SQLite + chống dupe; phát thêm 1 tag `tm.curio.ironclad_gauntlets` để Datapack chạy logic phản chấn. | `PLUGIN_REQUIRED` *(nếu giữ Chest GUI)* | **Trung bình** |
| 12 | **Ba Lô Cầm Tay 3D 6 Bậc (9→180 Ô)** | Ba lô 4 trang 9–180 ô, chứa được Shulker Box, chặn lồng Ba Lô, nâng 3×3 bậc I–VI, 16 skin 3D | `core/survival/BackpackManager.java` (1.051 dòng) | Datapack/RP giữ công thức chế Bậc I (`8 Da + 1 Rương`) và 16 model 3D. Vanilla không có container cầm tay 180 ô 4 trang, `shulker_box` cấm nhét Shulker vào trong, không chặn click/hotbar-swap/armor-slot và không đọc `custom_data` cho công thức bọc 3×3. | Giữ `BackpackManager` (cần bổ sung flush `onDisable()` tránh mất đồ khi `/stop`). | `PLUGIN_REQUIRED` | **Cao** |
| 13 | **MythicMobs (Boss Runtime)** | 32 Mob, 147 Skill V3, 20 DropTables, `ThreatTable`, `ImmunityTable`, gọi animation BetterModel | `plugin-config/MythicMobs/` (10 file YAML) | **20 DropTables** → 100% Datapack loot tables (sửa lỗi `<trigger.name>` chỉ tặng người kết liễu). Các phần telegraph, AoE, Add spawner, BossBar, timer đều làm được bằng Datapack. | **`ImmunityTable`** (i-frame riêng từng người chơi trong raid 4–10 người — Vanilla dùng chung 1 `HurtTime` khiến đồng đội tự hủy đòn nhau), **`ThreatTable`** đa mục tiêu, và cầu nối kích hoạt **BetterModel** 189 animation. *Cảnh báo:* không chia nửa skill sang DP nửa giữ MM để tránh 3-way split-brain. | `DATAPACK_PARTIALLY_MIGRATABLE` *(thay toàn bộ: `NEEDS_TECHNICAL_VALIDATION`)* | **Rất cao** |
| 14 | **BetterModel 3.8 (22 Rig 3D Boss)** | Hiển thị 22 `.bbmodel` (54–235 cube/model), 189 animation, `damagetint`, `li/lo` blending | `plugin-config/BetterModel/models/*.bbmodel` | `STATUS.md` **D4 (`APPROVED`)** đã chốt chọn BetterModel 3.8 và **bác bỏ `Animated Java` (`REJECTED`)** để tránh hàng trăm entity `item_display` mỗi boss gây tụt TPS. | Giữ BetterModel trừ khi người dùng cho phép benchmark & đảo ngược quyết định D4. | `PLUGIN_REQUIRED` *(Quyết định D4 đã khóa)* | **Rất cao** |
| 15 | **GravesX & `CorpseGraveManager`** | Bia mộ 3D giữ đồ 120 phút, 75% EXP, la bàn, `/graves` | `server-plugins/GravesX-2026.4.9.3.jar`, `plugin-config/GravesX/`, `core/survival/CorpseGraveManager.java` (đang tắt) | **Không chuyển đổi** theo yêu cầu trực tiếp của người dùng (*"plugin graveX đang tốt của bên ngoài nên k cần làm về này"*). | Giữ `GravesX`; không làm mới/chuyển đổi grave; xóa bỏ `CorpseGraveManager` dự phòng ở Giai đoạn 5 nếu được duyệt. | `NOT_IN_MIGRATION_SCOPE` | **Không** |

---

## 4. Kiểm Kê Toàn Bộ 10 Plugin Trong `server-plugins/`

| File `.jar` | Phân loại | Trạng thái chuyển đổi | Ghi chú thực tế từ kiểm kê |
|---|---|---|---|
| `MythicMobs-5.14.0.jar` | Gameplay Boss | `DATAPACK_PARTIALLY_MIGRATABLE` | Chạy 32 Mob / 147 Skills / 20 DropTables; cần chốt Option A hay Option B với người dùng. |
| `bettermodel-3.8.0-paper.jar` | Rendering 3D Boss | `PLUGIN_REQUIRED` *(D4)* | Render 22 `.bbmodel`; khóa theo quyết định D4 trong `STATUS.md`. |
| `GravesX-2026.4.9.3.jar` | Gameplay QoL (Bên ngoài) | `NOT_IN_MIGRATION_SCOPE` | Người dùng xác nhận giữ nguyên. *(Lưu ý phát hiện lỗi config `grave.yml:937-939` ở mục 5!)* |
| `EssentialsX-2.22.0.jar` | Hạ tầng vận hành | `NOT_IN_MIGRATION_SCOPE` | Lệnh quản trị/QoL server cơ bản, không chứa logic gameplay Trip Monogatari. |
| `PlaceholderAPI-2.12.3.jar` | Dependency chung | `NOT_IN_MIGRATION_SCOPE` | Cầu nối placeholder cho GravesX, Multiverse, SkinsRestorer (Java Trip hiện không dùng). |
| `VaultUnlocked-2.20.3.jar` | Dependency chung | `NOT_IN_MIGRATION_SCOPE` | Cầu nối kinh tế/quyền cho EssentialsX, Multiverse, GravesX. |
| `multiverse-core-5.8.2.jar` | Hạ tầng vận hành | `NOT_IN_MIGRATION_SCOPE` | Quản lý đa thế giới. |
| `Chunky-Paper-1.5.66.jar` | Hạ tầng vận hành | `NOT_IN_MIGRATION_SCOPE` | Pre-gen chunk cho 27 datapack thế giới. |
| `SkinsRestorer.jar` | Hạ tầng vận hành | `NOT_IN_MIGRATION_SCOPE` | Khôi phục skin client (soft-dep của BetterModel). |
| `oraxen-1.221.0.jar` | **Không sử dụng** | **Bỏ khỏi triển khai** | `STATUS.md` D2 & `INSTALL_PAPER_26_3.md` đã xác nhận không dùng, 0 config. *(Chưa xóa file ở Giai đoạn 0.)* |

---

## 5. Lỗi & Nợ Kỹ Thuật Phát Hiện Trong Giai Đoạn 0 (Chưa Sửa)

1. **`plugin-config/GravesX/config/grave.yml:937-939` (Nghiêm trọng):** `death.player: true`, nhưng **`death.entity: false`** và **`death.environmental: false`** → hiện tại GravesX chỉ tạo mộ khi bị người chơi khác giết (PvP), **không tạo mộ khi chết bởi Boss/Quái/Lava/Rơi**!
2. **`plugin-config/MythicMobs/Skills/*.yml` (12 lệnh `boss_vfx/*`):** Chạy `execute positioned <caster.l.x> ...` từ console mà **thiếu `in <world>`** → Boss ở Nether/The End (`Void Worm`, `Warped Mosco`, `Blazing Devil`) sẽ sinh VFX 3D sai chiều sang Overworld! Ngoài ra `trip_boss_skills_4d.yml:214` dùng `<origin.l.x>` lệch chuẩn so với `<origin.x>`.
3. **`BossMechanicsEngineTest.java:242,245`:** Gọi `BackpackManager.parseBackpackId(...)` đã bị xóa → **`gradle test` hiện sẽ lỗi biên dịch test**.
4. **`EquipmentSetBonusListener.java:284`:** `witherblade` tra nhầm map `soulDecayTargetCd` theo `attacker.getUniqueId()` và không ghi cooldown → không có CD 8 giây như lore.
5. **`BackpackManager.java`:** Không flush các kho đồ đang mở trong `onDisable()` → nguy cơ mất đồ nếu `/stop` đột ngột lúc người chơi đang mở Ba Lô.
6. **`BossMechanicsListener.java` & `config.yml`:** `boss-mechanics.yml` chỉ đọc mục `defaults.phase_gate` (20 block `bosses:` bị bỏ qua vì hardcode trong Java); `dmg-per-extra`, `cd-reduction-per-rank` và thực thi trừ EXP/Trophy của `boss_fatigue` chưa được nối hoàn chỉnh (Fatigue hiện chỉ thông báo chat).
7. **`datapack/.../function/_cmd/uninstall.mcfunction`:** Thiếu lệnh xóa 10 scoreboard mới (`tm.vfx_ttl`, `tm.lava_window`, `tm.lava_timer`, `tm.combo`, `tm.shield_cd`, `tm.used_stick`, `tm.relic_cd`, `tm.soul_cd`, `tm.wp_cd`, `tm.sa_cd`).
8. **Lệch tài liệu:** `STATUS.md` A4 ghi `175` advancement (thực tế `180`); `build_step8_quests_and_release.py` vẫn ghi text cũ `"22 Mob, 129 Skills"`.
9. **Thứ tự chạy script `tools/`:** `build_clean_ref_expansion.py` có `shutil.rmtree` thư mục `equipment/`, nên bắt buộc chạy **trước** `build_whq_equipment.py`, và chạy `build_step8_quests_and_release.py` sau cùng.

---

## 6. Thứ Tự Chuyển Đổi Đề Xuất & Module Đầu Tiên

### Module đầu tiên nên làm: **`EndPortalGuardListener`** (`#1`)
- **Lý do chọn:** Không trạng thái (0 bảng SQLite, 0 rủi ro mất dữ liệu người chơi), không phụ thuộc module Java nào khác, Datapack đã sở hữu sẵn hệ thống 16 Mắt Ender & khung cổng Stronghold, kích thước nhỏ nhất (54 dòng Java) để kiểm chứng trọn quy trình Giai đoạn 3–6 (prototype → Datapack → test → tắt listener Java → rollback → cập nhật `STATUS.md`).

### Lộ trình 4 Đợt (Waves)
- **Đợt 1 — Ít rủi ro, độc lập hoàn toàn (Giảm polling & kiểm chứng quy trình):**
  1. `EndPortalGuardListener` → 100% Datapack.
  2. `ThirstTempTask` → 100% Datapack (dựng sẵn ActionBar HUD hợp nhất).
  3. `WaystoneManager` → 100% Datapack + native 26.3 `dialog` (sau khi test trigger Lodestone).
- **Đợt 2 — Hệ thống Combat Passive, Vũ khí/Giáp & Tộc-Nguyên Tố (Giảm ~3.000+ dòng Java):**
  4. **Cổng Prototype 26.3:** Kiểm chứng thực tế `damage_protection` EPF, `effects_changed` rút ngắn potion, lực lướt `Gale Dash`, và trigger bấm Lodestone.
  5. `IroncladCounterListener` (100% DP qua 1 tag từ Curios) + `EquipmentSetBonusListener` (~80% DP, giữ hook `-10%` hồi máu tối thiểu).
  6. `RaceManager` + `ElementManager` + `AwakeningManager` + `CooldownManager` + `ElementSkillManager` + `CharacterGui` (~80–85% DP: native `dialog`, `data storage`, thuộc tính 26.3 gốc `oxygen_bonus`/`burning_time`/`fall_damage_multiplier`, 7–8/9 kỹ năng; giữ hook ~15 dòng `Shift+F` nếu giữ nút cast).
- **Đợt 3 — Hệ thống Boss Companion & Drop Tables:**
  7. 20 MythicMobs `DropTables` → 100% Datapack Loot Tables (hỗ trợ co-op, sửa lỗi `<trigger.name>`).
  8. `BossCombatListener` → Datapack giữ Scaling HP + solo `×0.75` + BXH/EXP; Plugin giữ duy nhất bộ đếm đóng góp đa vai trò (DMG/Heal/Tank) đẩy ra scoreboard.
  9. `BossMechanicsListener` → Datapack giữ Rank Bàn Tế I–III, Ôn Dịch/Purify, Thính Giác Forsaken, stagger phá Add, Grimgar Rage timer, `TRIP_DUMMY`; Plugin giữ nhân tối thiểu (Phase Gate HP clamp + Phylactery + nhân/giảm damage góc mặt/parry/recovery/solo + Fatigue 24h UTC).
- **Đợt 4 — Thu hẹp `TripMonogatariCore` & Chốt ranh giới Boss/Model:**
  10. Tạo đầy đủ `.ai/DATAPACK_FIRST_ARCHITECTURE.md`, `.ai/PLUGIN_EXCEPTION_REGISTER.md`, thu gọn `TripMonogatariCore` chỉ còn các ngoại lệ đã chứng minh & phê duyệt, dọn `CorpseGraveManager` dự phòng (giữ `GravesX`), và thực thi phương án MythicMobs đã chọn.

---

## 7. Các Xung Đột Kiến Trúc & Câu Hỏi Cần Người Dùng Quyết Định Trước Khi Sửa Code

1. **WHQ Smithing Table vs Bàn Tế Rèn 3D (`SmithingEquipmentListener`):** Giữ Smithing Table & nhân bản 3×3 (bắt buộc giữ Java vì recipe vanilla không lọc được `custom_data`/khóa nhánh Stellarity) hay chuyển sang Bàn Tế Rèn 3D (100% Datapack)?
2. **Nút thi triển Kỹ Năng Nguyên Tố (`ElementSkillManager`):** Giữ hook ~15 dòng Java để bắt & hủy `Shift + F` hay đổi nút thi triển sang vật phẩm chuột phải / `/trigger` (100% Datapack)?
3. **Giao diện Curios 6 ô (`CuriosGuiManager`):** Giữ Chest GUI kéo-thả 6 ô trong Java (tách logic `IroncladCounterListener` sang Datapack) hay đổi UX sang menu native 26.3 `dialog` đeo từ tay chính (100% Datapack)?
4. **Ranh giới Boss Engine (`MythicMobs 5.14` + `BetterModel 3.8`, Quyết định D4):** Giữ khóa BetterModel D4 và chọn giữa **Option A** (chuyển 20 DropTables + companion logic sang Datapack, giữ MythicMobs + BetterModel làm runtime thống nhất cho 20 Boss tránh split-brain) hay **Option B** (prototype thay toàn bộ MythicMobs bằng Datapack + cầu nối Java tối thiểu cho `ImmunityTable` & BetterModel)?
5. **Boss Fatigue 24h & Tiện ích nhỏ (Waystone/Freeze/DB):** Giữ Fatigue 24h UTC trong plugin hay đổi sang giờ trong game; cho phép dùng La bàn/Cuộn Waystone nếu bấm tay không Lodestone không bắt được trong vanilla; chấp nhận sát thương lạnh không viền băng xanh; và xác nhận dự án đang ở trạng thái **pre-launch** (chưa có database người chơi live cần migrate) + có muốn sửa luôn lỗi `GravesX` `grave.yml:937-939` hay không?
