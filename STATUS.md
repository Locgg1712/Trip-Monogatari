# 📊 STATUS.md — NGUỒN SỰ THẬT DUY NHẤT (TRIP MONOGATARI — PAPER 26.3)

> **Tài liệu này là nguồn đối chiếu chuẩn duy nhất** cho toàn bộ số liệu, quy tắc cân bằng, quyết định kiến trúc và trạng thái triển khai của dự án **Trip Monogatari** (Paper **26.3**, Java **25 LTS**, **100% Client Vanilla · Zero-Shader**).  
> **Quy ước 7 trạng thái chính thức:** `PROPOSED` · `APPROVED` · `IMPLEMENTING` · `IMPLEMENTED` · `TESTING` · `TESTED` · `REJECTED` *(kèm `SUPERSEDED` cho thiết kế cũ đã được bản mới thay thế)*.  
> **Lưu ý trung thực:** Các tính năng Java Plugin & cân bằng số liệu mới ở mức **`IMPLEMENTED`** (đã có mã nguồn/JSON/YAML và vượt kiểm định tĩnh `validate.py`) — chỉ chuyển sang **`TESTED`** sau khi compile `TripMonogatariCore-1.0.0.jar` trên JDK 25 và chạy thực nghiệm trực tiếp trên server Paper 26.3!

---

## 0. Phạm Vi Kiến Trúc Đã Khóa: Zero-Shader (`APPROVED` · `IMPLEMENTED`)

- **Không dùng Shader:** Phát hành **duy nhất 1 Resource Pack** tại `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` *(đã lọc bỏ 100% `shaders/`, không duy trì 2 bản Full/NoShader)*.
- **Emissive / BossBar:** Dùng bone `glow_` với `brightness: {sky:15, block:15}` (Option 1A) hoặc particle/`item_display`; BossBar đổi màu dùng `color`/`style` nguyên bản Vanilla.
- **Kiểm tra tự động:** [`tests/validate.py`](tests/validate.py) kiểm tra cả `resourcepack/trip_monogatari/` lẫn `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` phải chứa **0 file shader**, đồng thời báo lỗi nếu còn file `*_noshaders.zip`.
- **Đã loại bỏ (`REJECTED`):** Mọi mục Iris/LabPBR (`_s.png`), GeckoLib/Bedrock (`_mer.png`), Option 1B (`entity.fsh`), và text shader (`text.vsh` / `animated_text.glsl`) trong [`specs/KAIDAIA_WITCH_SISTERS_PRODUCTION_GUIDE.md`](specs/KAIDAIA_WITCH_SISTERS_PRODUCTION_GUIDE.md).

---

## A. Bảng Số Liệu Chuẩn Duy Nhất (Mục A1–A6)

| Mã | Hạng mục | Số liệu chuẩn duy nhất | Trạng thái | Nguồn xác thực trong code |
|---|---|---|---|---|
| **A1** | **Mắt Ender 3D** | **16 Mắt Ender 3D** (`48` model: GUI 2D + Đá lắp khung + Cầu bay xoay), chỉ cần lắp **bất kỳ 12/16** để mở cổng Stellarity (tặng Bản đồ Stronghold ở mốc `6/16`). | `IMPLEMENTED` | [`tools/build_step3_12_eyes.py`](tools/build_step3_12_eyes.py) |
| **A2** | **Kỹ năng Boss** | **`129` MythicMobs Skill entries** (gồm sub-skill `_Locked`/`_Hit`, VFX `VfxLine*`, phase shift) tương ứng **`55` chiêu thực tế người chơi nhìn thấy** (`13` cho 6 Mini-Boss + `42` cho 14 Boss lớn). | `IMPLEMENTED` | `plugin-config/MythicMobs/Skills/*.yml` |
| **A3** | **Datapacks 26.3** | **`27` file `.zip`** trong `dist/datapacks/` = **`25` Modrinth 26.3** (gồm `Dungeons & Taverns` + **`9` DnT Overhauls**) + `1` cầu nối `zzz_trip_stellarity_nullscape_compat_26_3.zip` + `1` lõi `zzzz_trip_monogatari_26_3.zip` *(tích hợp sẵn `Fast Leaf Decay`, `371 JSON`, `366 mcfunction`)*. Không dùng con số ước lượng mơ hồ `"380+"`. | `IMPLEMENTED` | [`external-packs/MANIFEST_26_3.json`](external-packs/MANIFEST_26_3.json), [`tools/build_step8_quests_and_release.py`](tools/build_step8_quests_and_release.py) |
| **A4** | **Nhiệm vụ & Thành tựu** | `32` chương (`1.922` quest FTB) là modpack Forge gốc (đối chiếu ở `DOI_CHIEU_32_CHUONG_QUEST_GOC.md`); **`4` Tab Thành Tựu (`Phím L`) · `92` mốc hiển thị · `10` chương** (`175` file JSON gồm `40` SOL & `43` event) là hệ thống thay thế chính thức trên Paper 26.3. | `IMPLEMENTED` | `datapack/trip_monogatari/data/trip_monogatari/advancement/` |
| **A6** | **Boss / Mob / Model** | **`20` Boss Encounter** (`19` Boss đơn thể + `1` nhóm Tam Tỷ Phù Thủy) = **`22` Mob MythicMobs & `22` Model `.bbmodel` `256×256`** *(3 chị em `witch_kaidaia`, `witch_malificaia`, `witch_sylvanaia` tách model & mob riêng)*. | `IMPLEMENTED` | `plugin-config/BetterModel/models/`, `plugin-config/MythicMobs/Mobs/` |

### A5. Bảng Chốt Đầy Đủ 24 Phần Thưởng Boss V2 (`IMPLEMENTED`)
> Cơ cấu chính xác: **`12` Vũ Khí** *(`10` cận chiến + `1` Cung Hỗ Trợ Freya + `1` Đinh Ba Aegir)* + **`2` Khiên** + **`4` Pháp Khí Chuột Phải** + **`6` Di Vật Curios** = **`24` món** *(rơi trực tiếp `25%` từ Boss tương ứng, hoặc `20%` với 4 món chế `3×3`, hoặc rèn `100%` trên Bàn Tế Rèn 3D giữ nguyên Phù Phép)*.

| # | Tên Phần Thưởng | ID (`trip_monogatari:item/...`) | Phân loại (`category`) | Slot Curios | Tier | Boss Nguồn / Cách Lấy |
|---:|---|---|---|---|---:|---|
| 1 | **Đại Kiếm Nhật Thực Sunbreak** | `weapon/lux_sunbreak_greatsword` | `weapon` (Cận chiến) | — | 5 | Luxtructosaurus |
| 2 | **Lưỡi Hái Hắc Ám The Forsaken** | `weapon/forsaken_sculk_scythe` | `weapon` (Cận chiến) | — | 4 | The Forsaken |
| 3 | **Đinh Ba Hải Thần Aegir (3D)** | `weapon/aegir_ocean_trident` | `weapon` (Đinh ba) | — | 4 | Chế `3×3` hoặc `20%` Hullbreaker |
| 4 | **Cầu Dẫn Khe Nứt Void** | `weapon/astral_void_blade` | `focus` (Pháp Khí) | — | 4 | Void Worm |
| 5 | **Lõi Phản Ứng Sơ Khai Tremor** | `weapon/tremor_creation_splitter` | `focus` (Pháp Khí) | — | 4 | Tremorzilla |
| 6 | **Thánh Ấn Hộ Mệnh (3D)** | `weapon/holy_well_aegis` | `focus` (Pháp Khí) | — | 4 | Chế `3×3` hoặc `20%` Luxtructosaurus |
| 7 | **Lõi Thủy Triều Vực Thẳm** | `weapon/hullbreaker_abyssal_blade` | `relic` (Di Vật) | `NECKLACE` | 4 | Hullbreaker *(tách khỏi pool vũ khí)* |
| 8 | **Yêu Đao Muramasa** | `weapon/shogun_muramasa` | `weapon` (Cận chiến) | — | 3 | Shogun (`TRIP_BOSS_MASTER_SAMURAI`) |
| 9 | **Găng Tay Huyết Tương Mosco** | `weapon/hemolymph_bloodedge` | `weapon` (Cận chiến) | — | 3 | Warped Mosco |
| 10 | **Đại Rìu Ác Quỷ Địa Ngục** | `weapon/blazing_demon_greataxe` | `weapon` (Cận chiến) | — | 3 | Blazing Devil |
| 11 | **Lôi Búa Từ Trường Mjolnir** | `weapon/magnetron_mjolnir` | `weapon` (Cận chiến) | — | 3 | Magnetron |
| 12 | **Chuông Ôn Dịch Blighted** | `weapon/marrow_plague_longsword` | `focus` (Pháp Khí) | — | 3 | Blighted Marrow |
| 13 | **Ấn Ký Gặt Hồn Morbex** | `weapon/morbex_magi_scythe` | `relic` (Di Vật) | `RING` | 3 | Morbex |
| 14 | **Nhãn Cầu Tiên Tri Farseer** | `weapon/farseer_watcher_claymore` | `relic` (Di Vật) | `NECKLACE` | 3 | Farseer |
| 15 | **Thần Cung Hỗ Trợ Freya (3D)** | `weapon/freya_celestial_bow` | `weapon` (Cung) | — | 3 | Chế `3×3` hoặc `20%` Farseer / Void Worm |
| 16 | **Khiên Hắc Xà Medusa (3D)** | `weapon/medusa_aegis_shield` | `shield` (Khiên) | — | 3 | Chế `3×3` hoặc `20%` Witch / Blighted Marrow |
| 17 | **Chiến Búa Lõi Redstone** | `weapon/redstone_fuse_hammer` | `weapon` (Cận chiến) | — | 2 | Redstone Golem |
| 18 | **Bao Tay Thiết Kỵ** | `weapon/ironclad_counter_gauntlets` | `relic` (Di Vật) | `HANDS` | 2 | Mega Knight *(chuyển từ Giáp Vai)* |
| 19 | **Chiến Phủ Cuồng Nộ Grimgar** | `weapon/grimgar_demonic_cleaver` | `weapon` (Cận chiến) | — | 2 | Grimgar |
| 20 | **Lõi Linh Hồn Bất Tử** | `weapon/immortal_lichblade` | `relic` (Di Vật) | `BELT` | 2 | The Immortal |
| 21 | **Ấn Tín Đấu Trường Sa Ngã** | `weapon/challenger_royal_greatsword` | `relic` (Di Vật) | `RING` | 2 | Fair Challenger |
| 22 | **Quyền Trượng Tam Tỷ Phù Thủy** | `weapon/witch_coven_loki_staff` | `weapon` (Phép/Gậy) | — | 2 | Tam Tỷ Phù Thủy (`Kaidaia`) |
| 23 | **Đại Khiên Hoàng Gia Tyr** | `weapon/royal_guard_tyr_shield` | `shield` (Khiên) | — | 2 | Royal Guard |
| 24 | **Đoản Kiếm Răng Vàng Mimic** | `weapon/mimic_vampiric_needle` | `weapon` (Cận chiến) | — | 1 | Mimic |

---

## B. Quy Tắc Cân Bằng Đã Chốt (Mục B1–B6)

| Mã | Chủ đề | Quyết định cuối cùng & Hệ quả | Trạng thái | Nguồn code |
|---|---|---|---|---|
| **B1** | **SOL: Carrot** | **ĐÃ BỎ cộng máu tối đa (`sol_hearts`).** Hàm `sol/apply_hearts` tự gỡ `trip_monogatari:sol_hearts` nếu còn sót; `40` món SOL (`24` Vanilla + `16` Cá) là mục tiêu sưu tầm Lifestyle thuần túy thưởng `+40 EXP` mỗi 4 món (`+200 EXP` ở `40/40`). Các dòng cũ ghi `+2 HP / +20 HP` trong spec là `SUPERSEDED`. | `IMPLEMENTED` | [`apply_hearts.mcfunction`](datapack/trip_monogatari/data/trip_monogatari/function/sol/apply_hearts.mcfunction) |
| **B2** | **Trần Curios (`/trip curios`)** | **Mở trần hoàn toàn cho `max-health: 0.0` và `attack-damage: 0.0`** (`<= 0` = không giới hạn, do đã bỏ cộng máu SOL). Vẫn giữ trần `armor: 6.0`, `movement-speed-mult: 0.20`, `luck: 4.0`, `entity-interaction-range: 0.5` và chặn đưa trinket Stellarity vào Curios. *Hệ quả cân bằng:* Nếu playtest thấy build endgame vượt DPS quá mức, chỉnh lại ngưỡng số trong `config.yml` hoặc tăng `boss-system.scaling` mà không cần sửa code. | `IMPLEMENTED` | [`config.yml`](plugin-source/TripMonogatariCore/src/main/resources/config.yml), [`CuriosGuiManager.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/curios/CuriosGuiManager.java) |
| **B3** | **Công thức Scale Boss** | **Đường cong giảm dần V1 (`high-water mark`, max `10` người):** $HP_{\text{final}} = HP_{\text{base}} \times (1 + a \times (\min(N, 10) - 1)^b)$:<br>• `MINI_BOSS`: `a=0.35, b=0.70, k_dmg=0.06` (trần `+36%`)<br>• `DUNGEON_BOSS`: `a=0.50, b=0.72, k_dmg=0.08` (trần `+48%`)<br>• `RAID_BOSS`: `a=0.55, b=0.72, k_dmg=0.08` (trần `+48%`)<br>• `WORLD_BOSS`: `a=0.65, b=0.75, k_dmg=0.08` (trần `+48%`)<br>Giữ scale sát thương nhưng giới hạn tối đa `6` người thêm để tránh 1-shot. Công thức tuyến tính cũ trong `BOSS_SYSTEM` là `SUPERSEDED`. | `IMPLEMENTED` *(chờ playtest)* | [`BossScalingCalculator.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/boss/BossScalingCalculator.java), [`BossCombatListener.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/boss/BossCombatListener.java) |
| **B4** | **Ngưỡng Phase Boss** | **Chốt theo YAML MythicMobs thực tế:** Phase 2 **`<65%`** (`Resistance IV` 2.5s + đẩy lùi) → mở khóa Ultimate **`<45%`** → Phase 3 Enrage **`<35%`** (`Speed II + Strength I` 30s). Mốc `30%` trong bản nháp `BOSS_SYSTEM` là `SUPERSEDED`. | `IMPLEMENTED` | `plugin-config/MythicMobs/Mobs/*.yml` |
| **B5** | **Telegraph & Cooldown** | **Giá trị đang chạy thực tế:** Chiêu thường `0.8s (16 tick)` / CD `7–12s`; Ultimate `1.4s (28 tick)` / CD `22–27s` *(đã kiểm tra thực tế `TremorNuclearMeltdown` bán kính `15b` đang là `delay 28 = 1.4s`, không phải `0.8s`)*. Khung `1.2–1.6s` (AoE lớn) & `1.8–2.5s` / `35–60s` (Ultimate) trong `Rework V1` / `BOSS_SYSTEM` là đề xuất mở rộng để cân chỉnh trong giai đoạn `TESTING`. | `IMPLEMENTED` *(cân chỉnh thêm khi `TESTING`)* | `plugin-config/MythicMobs/Skills/*.yml` |
| **B6** | **Điều kiện nhận Loot** | **Đã triển khai (`BossContributionTracker`):** `damage-weight: 1.0`, `heal-weight: 0.65` (cap `35%` BaseHP, chỉ tính máu thiếu thật, khóa self-damage `4000ms`), `mitigation-weight: 0.55` (cap `30%` BaseHP); ngưỡng nhận thưởng tổ đội `>= 10%` tổng điểm và `>= 25.0đ`. **`Boss Token (pity)` & `/bossmail`** vẫn ở trạng thái **`PROPOSED`** (chưa viết trong plugin). | `IMPLEMENTED` *(Token/Mail = `PROPOSED`)* | [`BossContributionTracker.java`](plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/boss/BossContributionTracker.java) |

---

## C. Trạng Thái Trung Thực & Quyết Định Mở (Mục C1–C4)

- **C1 — Tách biệt `IMPLEMENTED` vs `TESTED`:** Toàn bộ hệ thống trong `TripMonogatariCore` (Boss Scaling V1, Multi-Role Contribution, 8 Tộc × 9 Nguyên Tố V0.2, Curios mở trần HP/DMG) đã **viết đủ code & unit test** (`IMPLEMENTED`), **chưa `TESTED`** trên server Paper 26.3 thật.
- **C2 — Giải đáp toàn bộ câu hỏi mở của Race & Element V0.2 (`IMPLEMENTED`):**
  1. **Trùng lặp đã tách hoàn toàn:** `Tiên Tộc (Elf)` giữ `-20%` sát thương rơi + `+0.5` độ cao bước chân (`STEP_HEIGHT`); `Thiên Tộc (Celestial)` giữ `-15%` Wither + `-20%` Nguyền rủa (`Darkness`, `Blindness`, `Poison`); `Hải Tộc (Merfolk)` giữ độc quyền `+20%` tốc bơi + `+15%` oxy dưới nước (`345` ticks); cộng dồn phòng thủ dùng quy tắc mạnh nhất.
  2. **Cách chọn Tộc:** Chọn ngay qua `/trip character` (hoặc `/trip race`) khi vào game — không khóa sau chuỗi quest/Lifestyle.
  3. **Cách nhận Nguyên Tố:** Thức tỉnh **ngẫu nhiên đồng đều 1/9** khi bấm nút Thức Tỉnh trong `/trip character` (hoặc `/trip awaken`), lưu tức thì vào SQLite trước khi chạy animation.
  4. **Đổi Tộc / Nguyên Tố:** **Không** cho người chơi tự reroll/reset (không có item tẩy hay hồi chiêu 72h). Chỉ Admin mới ghi đè được qua `/trip admin <race|element> <player> <VAL>` (có ghi `profile_audit_log`).
  5. **PvP:** Chỉ kích hoạt khi `world.getPVP()` bật và `race-element.allow-pvp-skills: true`, nhân hệ số `0.50×` sát thương & `0.50×` thời lượng CC; kỹ năng không xuyên tường hoặc vùng an toàn.
- **C3 — Asset Audit V2 (`IMPLEMENTED`):** `9` asset P0 (`void_rift_orb`, `tremor_reactor_core`, `holy_protective_seal`, `blighted_plague_bell`, `abyssal_tide_core`, `farseer_oracle_eye`, `morbex_soul_ring`, `immortal_soul_core`, `challenger_arena_ring`) đã được thay thế; mục D1 Mega Knight đã chuyển hẳn sang **Bao Tay Thiết Kỵ (`ironclad_counter_gauntlets`)**; `Đinh Ba Aegir` chốt giữ nguyên vai trò Vũ khí T4; `README.md` đã hiển thị đúng `Cầu Dẫn Khe Nứt Void`.
- **C4 — Hai món găng tay (`Bao Tay Thiết Kỵ` vs `Găng Tay Huyết Tương Mosco`):** Không xung đột ô Curios — **Bao Tay Thiết Kỵ** là Di Vật gắn ô Curios `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí (`weapon`) cầm ở **tay chính**. Cạnh tranh có chủ ý nằm trong ô Curios `HANDS` giữa `Bao Tay Thiết Kỵ` (phản chấn), `Găng Tay Cuồng Lực` (DPS) và `Móng Vuốt Đào Hầm` (đào mỏ).

---

## D. Kiến Trúc & Công Nghệ (Mục D1–D8)

| Mã | Hạng mục | Quyết định chốt | Trạng thái |
|---|---|---|---|
| **D1** | **Tên Plugin Java** | Chỉ có **1 plugin duy nhất:** `TripMonogatariCore` (`TripBossCore` trong `BOSS_SYSTEM` là tên thiết kế cũ `SUPERSEDED`). Các bảng/lệnh `boss_arenas`, `/bossmail`, `Boss Token` chỉ là `PROPOSED`. | `IMPLEMENTED` |
| **D2** | **Vai trò `Oraxen`** | **Bỏ khỏi danh sách plugin bắt buộc.** Dự án 100% dùng **Datapack + Unified Resource Pack** (`server.properties`), không có cấu hình `plugin-config/Oraxen/`. (`oraxen-1.221.0.jar` trong `server-plugins/` chỉ là file công cụ dư từ kho cũ). | `APPROVED` |
| **D3** | **Witch Sisters Model & Skill** | Dùng **Workflow A (`BetterModel 3.8` 1:1 world voxels, texture `256×256` từng chị em)**. Tên chiêu sản xuất trong MythicMobs là `WitchSummonSisters`, `WitchHexPotion`, `WitchCovenRitual` (ánh xạ từ tên concept trong guide). Thang 100 điểm (`93–98/100`) và thang 16 điểm MC-ness (`≥ 12/16`) là 2 cổng kiểm định bổ trợ nhau. | `IMPLEMENTED` |
| **D4** | **Cổng duyệt Model Boss** | **Chốt chọn nhánh Plugin (`MythicMobs 5.14` + `BetterModel 3.8`), bỏ nhánh Datapack `Animated Java` (`REJECTED`)** để dùng trực tiếp animation mượt & hitbox chuẩn của BetterModel trên Vanilla Client 26.3 mà không tốn chi phí thực thể `Animated Java`. | `APPROVED` |
| **D5** | **Hệ thống Câu Cá (`28` loài)** | `Aquaculture 2` (10 cá Overworld + 3 cần câu) & `Nether Depths Upgrade` (6 cá Dung Nham + `lava_fishing_rod` kèm VFX bọt lửa & sóng nổ 360°) được **tái hiện bằng Datapack `trip_monogatari` zero-tick** (dùng trigger `minecraft:fishing_rod_hooked` + thực thể bobber để **không ghi đè loot table vanilla hay Stellarity**). Kết hợp **`12` loài Cá Hư Không Stellarity 6.0.1 nguyên bản** ở The End = **`28` loài cá**; trong đó **`16` cá Trip + `24` Vanilla = `40` món SOL sưu tầm EXP**. | `IMPLEMENTED` |
| **D6** | **Rồng Ender & `Tru.e Ending`** | Đã **loại bỏ `Tru.e Ending` (`REJECTED`)**. Rồng Ender sử dụng phiên bản đại tu của **`Stellarity 6.0.1`** và **không** nằm trong 20 Boss Trip Monogatari. | `IMPLEMENTED` |
| **D7** | **Boss ngoài danh sách 20** | 7 tên nhắc thêm trong `BOSS_SYSTEM` (`Void Conjurer`, `The Royal`, `Deep One`, `Umbraeus`, `Kharzûl`, `Storm Titan`, `Event Boss`) đều là **`REJECTED / FUTURE BACKLOG`**, không nằm trong bản phát hành 20 Boss hiện tại. | `REJECTED` |
| **D8** | **Phân loại Royal Guard & Shogun** | **`Royal Guard`** chốt là **Mini-Boss Tier 2** (`320 HP`). **`Master Samurai / Shogun`** là **1 mob duy nhất** (`TRIP_BOSS_MASTER_SAMURAI` — Raid Boss Tier 3, `1.150 HP`). | `IMPLEMENTED` |

---

## E. Môi Trường Chạy Thật & Vận Hành (Mục E1–E3)

- **E1 — Hạ tầng server đích:** PaperMC **26.3**, **Java 25 LTS**, khuyến nghị **6–8 GB RAM** cho `27` datapack + `22` model BetterModel (`Chunky` pre-gen `2000–3000` block Overworld). Phát hành Resource Pack qua host HTTP/HTTPS tĩnh gắn `resource-pack` + `resource-pack-sha1` trong `server.properties`.
- **E2 — Bảo mật & Giám sát:** Khuyến nghị bổ sung **`LuckPerms`** & **`spark`**. Nếu server cấu hình `online-mode=false`, **bắt buộc** cài thêm plugin xác thực đăng nhập (**`AuthMeReloaded`** hoặc **`nLogin`**).
- **E3 — Trạng thái Build `.jar` thực tế:** `GravesX-2026.4.9.3.jar` cùng 8 plugin nền khác đã có sẵn trong `server-plugins/`. Riêng `TripMonogatariCore` chưa có `.jar` đóng gói sẵn trong `dist/` vì máy phát triển hiện chỉ có JDK 17 — cần chạy `gradle test build` trong [`plugin-source/TripMonogatariCore/`](plugin-source/TripMonogatariCore/README.md) trên môi trường có **JDK 25**.
