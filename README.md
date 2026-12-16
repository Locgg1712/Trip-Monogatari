<div align="center">

# 🌿 Trip Monogatari — Paper 26.3 Vanilla-Client RPG

**Tái hiện trọn vẹn modpack sinh tồn – phiêu lưu *Trip Monogatari* trên PaperMC 26.3 cho người chơi vào bằng 100% Minecraft Vanilla Client — không cần cài Mod, không cần OptiFine, Zero-Shader, 0 dòng lệnh bắt buộc!**

[![PaperMC](https://img.shields.io/badge/PaperMC-26.3%20(Java%2025)-1e88e5?style=for-the-badge)](https://papermc.io/)
[![Vanilla Client](https://img.shields.io/badge/Client-100%25%20Vanilla%20Zero--Shader-22c55e?style=for-the-badge)](#)
[![Bosses](https://img.shields.io/badge/Boss%20Encounters-20%20Boss%20%E2%80%A2%2022%20Models-a855f7?style=for-the-badge)](inventory/HE_THONG_20_BOSS_STEP4.md)
[![Wiki](https://img.shields.io/badge/B%C3%A1ch%20Khoa%20Wiki-GitHub%20Pages-f59e0b?style=for-the-badge)](https://locgg1712.github.io/Trip-Monogatari/)

**[📊 STATUS & Số Liệu Chuẩn](STATUS.md)** · **[📖 Mở Trang Wiki](https://locgg1712.github.io/Trip-Monogatari/)** · **[🧭 Lộ Trình Người Chơi A–Z](inventory/LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md)** · **[📐 Đặc Tả (`specs/`)](specs/README.md)** · **[🐉 20 Boss 3D](inventory/HE_THONG_20_BOSS_STEP4.md)** · **[⚔️ 24 Thần Binh 3D](inventory/VU_KHI_VA_CO_VAT_STEP5.md)** · **[🚀 Cài Server 4 Bước](INSTALL_PAPER_26_3.md)**

</div>

---

## 🖼️ Trưng Bày Hình Ảnh Thực Tế (Render 3D & Cảnh Quan Thế Giới)

### 🐉 World Boss & Boss Đỉnh Cao 3D (`BetterModel 3.8` + `MythicMobs 5.14`)
<p align="center">
  <img src="wiki/assets/bosses/luxtructosaurus.png" width="19%" alt="Luxtructosaurus Tier 5" />
  <img src="wiki/assets/bosses/void_worm.png" width="19%" alt="Void Worm Tier 4" />
  <img src="wiki/assets/bosses/tremorzilla.png" width="19%" alt="Tremorzilla Tier 4" />
  <img src="wiki/assets/bosses/hullbreaker.png" width="19%" alt="Hullbreaker Tier 4" />
  <img src="wiki/assets/bosses/forsaken.png" width="19%" alt="The Forsaken Tier 4" />
</p>

### ⚔️ 24 Phần Thưởng Boss V2 (`Sidegrade · Pháp Khí · Di Vật Curios Zero-Tick`)
<p align="center">
  <img src="wiki/assets/weapons/lux_sunbreak_greatsword.png" width="19%" alt="Đại Kiếm Nhật Thực Sunbreak" />
  <img src="wiki/assets/weapons/astral_void_blade.png" width="19%" alt="Cầu Dẫn Khe Nứt Void" />
  <img src="wiki/assets/weapons/forsaken_sculk_scythe.png" width="19%" alt="Lưỡi Hái Hắc Ám The Forsaken" />
  <img src="wiki/assets/weapons/shogun_muramasa.png" width="19%" alt="Yêu Đao Muramasa" />
  <img src="wiki/assets/weapons/holy_well_aegis.png" width="19%" alt="Thánh Ấn Hộ Mệnh 3D" />
</p>

### 🏛️ Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37) & Địa Hình 3 Chiều Không Gian
<p align="center">
  <img src="wiki/assets/media/tremorzilla_arena.jpg" width="48%" alt="Đấu Trường La Mã Cổ Đại Tremorzilla 51x23x37 (Jigsaw 2 mảnh West+East)" />
  <img src="wiki/assets/media/incendium_2.jpg" width="48%" alt="Thành Cấm Địa & Bàn Tế Địa Ngục (Incendium)" />
</p>
<p align="center">
  <img src="wiki/assets/media/stellarity_dragon.jpg" width="48%" alt="The End Đại Tu (Stellarity 6.0.1 x Nullscape)" />
  <img src="wiki/assets/media/dnt_crypts.jpg" width="48%" alt="Hầm Mộ Cổ & Công Trình Khổng Lồ (Dungeons & Taverns)" />
</p>

---

## ✨ Điểm Nổi Bật Của Dự Án (Chuẩn PaperMC 26.3 — 20 TPS)

| Trụ cột nội dung | Chi tiết đã hoàn thiện (0 lỗi `dp_lint --target 26.3`) |
|---|---|
| **🌍 Thế giới & Công trình (`31` Datapacks)** | **`29` Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Stellarity 6.0.1 × Nullscape 2.0.1` gộp **28 biome The End**, `Dungeons & Taverns` + **`9` gói Overhaul**, `Towns & Towers`, `Tidal Towns`, `Hopo` ×3, `Structory` + `Towers`, `Explorify`, `Katter's Structures`, `Crop & Kettle v1.4`, `Timber` + 4 gói trang trí/gacha 26.3: `Banner Bedsheets`, `Banner Flags`, `Gardener's Dream`, `Mine Treasure`) + **`1` cầu nối Stellarity × Nullscape** + **`1` lõi `trip_monogatari`** *(tích hợp sẵn `Fast Leaf Decay` & **Đấu Trường La Mã Cổ Đại Tremorzilla `51×23×37`**)*! |
| **🐉 20 Boss (22 Model 3D Datapack + Hitbox Đa Vùng)** | **20 Boss Encounter** (`22` Model `256×256`, `2,198` cubes) đã chuyển sang **100% Datapack (`345` khớp `item_display` + `32` hitbox `interaction` đa vùng + `BossHitboxBridgeListener`)** kèm nhánh rollback `MythicMobs 5.14` + `BetterModel 3.8` (`#boss_backend`), **14 Thủ Hộ Công Trình** + **6 Bàn Tế Triệu Hồi** + **5 chiêu Rồng `True Ending`** gắn an toàn lên Rồng `Stellarity 6.0.1` + **`26` Phù Phép chuẩn MC 26.3**. |
| **⚒️ Bàn Tế Rèn 3D & Thần Binh Cổ Thư** | Chuẩn **Stellarity 6.0.1**: hạ bất kỳ Boss nào → **Bàn Tế Rèn 3D** phát sáng mọc ngay tại chỗ + rơi **Sách Ấn Ký Trống** (hoặc dựng cố định ở nhà bằng **Lõi Bàn Tế**). Ném Sách lên Bàn Tế → nhận **Thần Binh Cổ Thư** (đủ 24 công thức). Ném **Vũ Khí Nền + Chiến Lợi Phẩm Boss** lên bệ → rèn 3D & **giữ nguyên 100% Phù Phép (Enchantments)**! |
| **⚔️ 24 Phần Thưởng Boss V2, 3 Nhánh Giáp Smithing (Warden · Hell · Quartz) & Ba Lô 6 Bậc (`9 → 180` Ô)** | **24 Phần Thưởng Boss V2** tái cân bằng cùng **Stellarity 6.0.1 & Incendium 5.5.4** + **3 Nhánh Trang Bị Smithing Table** (**Warden · Hell · Quartz**: `12` mảnh giáp `20 Def / 12 Tough / 40% KB` native `equipment/` Zero-OptiFine, `11` vũ khí/công cụ, `3` Smithing Template **chỉ nhặt & nhân bản 7 Kim Cương**) + **16 Cổ Vật** + **1 Ba Lô Cầm Tay 3D 6 Bậc (`9 → 180` Ô · 4 Trang, để được Shulker)** (`465/465` PNG chuẩn). |
| **👁️ 16 Mắt Ender 3D × Cổng Stellarity** | Chuẩn 1:1 **End Remastered** (2D GUI, Khối Đá Mắt 3D lắp khung, Khối Cầu Mắt 3D bay xoay). Lắp bất kỳ **12/16 Mắt khác nhau** kích hoạt hoạt ảnh mở cổng 170-tick của `Stellarity` với đúng 12 Mắt 3D bạn lắp! |
| **🎣 Câu Cá Tương Tác V2 (`Tide`-style · 40 Loài) & 40 Món SOL** | **Câu Cá V2 26.3:** `28` loài cá Trip (`16` loài cũ + `12` loài hang động/bão/đêm/băng/vực thẳm mới), `8` hồ Biome×Độ sâu×Thời tiết×Ngày/Đêm, kích thước `18..240 cm` + `4` Độ Hiếm, **Minigame kéo dây ActionBar**, `3` Rương Kho Báu & **Sổ Tay Kỷ Lục Câu Cá (`fishing_journal`)**, kết hợp giữ nguyên **`12` Cá Hư Không `Stellarity 6.0.1`** ở The End (`40` loài tổng) + **40 món `SOL: Carrot`** thưởng EXP. |
| **🌪️ Tứ Nguyên Tố (`Spirit Realm`) & 5 Chức Nghiệp Mở Rộng** | Dimension **`trip_monogatari:spirit_realm`** (`5` biome riêng + `6` công trình Jigsaw + `4` Linh Thể 3D voxel + `4` Thử Thách 3 giai đoạn → `Spirit Soul` liên kết nguyên tử SQLite v5), **`12` chiêu Bending** dùng trực tiếp qua **3 Ấn Hotbar** (`use_cooldown`), **`4` Sự kiện Thiên Văn chuẩn Avatar** (`Solar Eclipse`, `Full Moon`, `Lunar Eclipse`, `Sozin's Comet`), cùng **5 Chức Nghiệp độc lập** với **Cây Kỹ Năng mở rộng data-driven** (`45` node khởi điểm, `class_codex`). |
| **🏆 4 Tab Thành Tựu Chuẩn MC 26.3 (`Phím L`)** | **4 Tab riêng (92 mốc thuộc 10 Chương):** *Hành Trình & Phiêu Lưu*, *Săn 20 Boss 3D*, *Thần Binh & Cổ Vật*, *16 Mắt Ender 3D* — cùng hơn **158 thành tựu** từ `Stellarity`, `Incendium`, `Dungeons & Taverns`! |
| **⚙️ Java Plugin `TripMonogatariCore` & `GravesX`** | **Diminishing-Return Boss Scaling V1 + Solo Factor World Boss (`×0.75 HP / ×0.85 DMG`)**, **Phase Gate, Recovery/Parry/Interrupt & Cơ chế chữ ký V3 trọn bộ `20/20` Boss** (`Mimic`, `Royal Guard`, `Witch Coven`, `Fair Challenger`, `Farseer`, `Magnetron`, `Mega Knight`, `Redstone Golem`, `Shogun`, `The Immortal`, `Grimgar`, `Morbex`, `Blighted Marrow`, `Blazing Devil`, `The Forsaken`, `Warped Mosco`, `Hullbreaker`, `Tremorzilla` donut `r=5–7b`, `Void Worm`, `Luxtructosaurus`), **Boss Fatigue 24h & Rank Bàn Tế I–III** (`/trip rank`), **Hình Nhân Đo DPS `/trip dummy`**, **8 Tộc × 9 Nguyên Tố V0.2–V3** (rút **3 ứng viên → chọn 1**, `×0.50` DMG/CC Boss), GUI 6 Ô `/trip curios` (**mở trần không giới hạn Máu & Sát thương** để giữ trọn `+10 HP` Stellarity), Waystones, **Bia Mộ 3D `GravesX`**, Nhiệt Độ & Khát Nước. *(Build tự động bằng JDK 25 qua GitHub Actions `build-plugin.yml`.)* |
| **🧭 4 Nhánh Gameplay V2.1** | `Combat · Lifestyle · Exploration · Collection` hoạt động song song, **KHÔNG khóa chéo lẫn nhau** — giữ nguyên `Crop & Kettle v1.4`, `SOL 40 món` & `28 Loài Cá` tùy chọn (`IMPLEMENTED`, chờ playtest cân bằng số liệu trên Paper 26.3). |

---

## 📂 Cấu Trúc Dự Án

```text
Trip Monogatari/
├── datapack/trip_monogatari/          # Datapack lõi chuẩn MC 26.3 (618 JSON, 1,092 .mcfunction, 8 cấu trúc .nbt)
├── resourcepack/trip_monogatari/      # Resource Pack lõi 26.3 Zero-Shader (1,446 JSON: 691 item defs, 749 models, 559 PNGs chuẩn, 8 SFX .ogg)
├── models/bosses/                     # 22 file .bbmodel gốc & tài nguyên kiểm định
├── plugin-config/
│   ├── BetterModel/models/            # 22 file trip_*.bbmodel (rollback #boss_backend=0)
│   ├── GravesX/config/                # Cấu hình Bia Mộ 3D GravesX (120 phút, bảo vệ chủ, 75% EXP)
│   └── MythicMobs/                    # 32 Mob, 147 Skills V3, 20 DropTables (rollback #boss_backend=0)
├── plugin-source/
│   ├── TripMonogatariCore/            # Java Minimal Kernel Paper 26.3 (JDK 25 / 61 JUnit tests / Curios Pouch + Hitbox Bridge + Spirit SQLite v5)
│   └── TripMonogatariTestSuite/       # Plugin QA độc lập (JDK 25 / 25 JUnit tests / dò & TP tới Đền thật 20 Boss + dual-backend switcher)
├── specs/                             # 4 đặc tả hoạt động (Combat V3, Four Elements & Spirit Awakening V1, Tộc Hệ V0.2, Chi tiết chiêu Boss) + README.md
├── STATUS.md                          # Nguồn sự thật duy nhất (số liệu, quy tắc cân bằng, quyết định & trạng thái)
├── wiki/                              # Trang Bách Khoa Toàn Thư tương tác (12 trang — GitHub Pages)
├── tools/                             # Bộ script dựng dự án, kiểm định & đóng gói dist/
├── tests/validate.py                  # Kiểm thử tự động 3 lớp (dp_lint 26.3 + RP + BetterModel + MythicMobs)
├── inventory/                         # Bách khoa tài liệu người chơi & kiểm kê từng bước
└── INSTALL_PAPER_26_3.md              # Hướng dẫn cài đặt server Paper 26.3 trong 4 bước
```

---

## 🚀 Tự Tái Tạo & Đóng Gói Bản Phát Hành (`dist/`)

Repository gọn nhẹ (không chứa `.jar` bản quyền hay `.zip` bên thứ 3). Chạy các lệnh sau để tải đủ gói Modrinth 26.3, dựng lại toàn bộ hệ thống & kiểm định **`0 errors`**:

```powershell
# 1. Tải toàn bộ Datapack 26.3 + RP chính chủ Modrinth & Blades of Majestica
python tools/download_modrinth_26_3.py
python tools/download_blades_of_majestica.py

# 2. Dựng cầu nối Stellarity x Nullscape, 6 Đền & Đấu Trường Tremorzilla, 24 Thần Binh & đóng gói dist/
python tools/build_step1_compat.py
python tools/build_step4b_structures_and_altars.py
python tools/build_step5_weapons_artifacts.py
python tools/build_step8_quests_and_release.py

# 3. Kiểm định toàn dự án (409 JSON + 374 mcfunction + 612 RP JSON + 465 PNG chuẩn + 22 Models + 32 Mobs + 147 Skills)
python tests/validate.py
```

Xem chi tiết cài đặt máy chủ tại **[INSTALL_PAPER_26_3.md](INSTALL_PAPER_26_3.md)**.

---

## 🎮 Thao Tác & Lệnh Nhanh Trong Game

| Thao tác / Lệnh | Chức năng |
|---|---|
| **Phím `L` (Advancements)** | Mở **4 Tab Thành Tựu Trip Monogatari (92 mốc / 10 Chương)** cùng Thành Tựu Stellarity / Incendium / Dungeons & Taverns |
| **📖 `Biên Niên Sử 20 Boss`** | Tự tặng khi vào server lần đầu *(chế lại: `1 Sách + 1 La Bàn`)* — gợi ý nhận diện 20 Boss & 6 Đền Triệu Hồi |
| **Ném (`Q`) lên Bàn Tế** | Ném Di Vật lên **Bàn Tế Triệu Hồi tại Đền** để gọi Boss · Ném Sách / Vũ Khí + Trophy lên **Bàn Tế Rèn 3D** để lấy Cổ Thư & rèn (giữ 100% Phù Phép!) |
| **Khối Waystone (`Lodestone` vật lý)** | Đi tới `Lodestone` & **Chuột Phải trực tiếp** để đăng ký (tối đa 16 điểm) và mở **GUI Dialog 26.3** dịch chuyển *(CD 45s, kiểm tra phá hủy & đáp an toàn — bỏ hoàn toàn `/ws`)* |
| **Ba Lô Cầm Tay** *(Chuột Phải / Shift+Chuột Phải)* | Mở kho **Ba Lô 3D 6 Bậc (`9 → 180` ô · 4 Trang, chứa được Shulker)** & nâng cấp / chọn **11 giao diện Bậc VI** *(thuần vật phẩm cầm tay — bỏ hoàn toàn `/bp`)* |
| **Hộp Cổ Vật** *(Chuột Phải — chế `4 Da + 1 Thạch Anh Tím`)* | Mở thẳng **GUI 6 Ô Kéo-Thả Cổ Vật Curios** (Head, Necklace, Ring, Belt, Hands, Boots — không cần cầm cổ vật tay chính, không cần lệnh chat) |
| `/menu` *(hoặc `/trip`, `/tm`)* · `/char` · `/quest` | Mở Sổ Tay Hub 26.3 · Hồ Sơ Nhân Vật · Sổ Nhiệm Vụ (hoặc nhấn phím `L`) · `[item]`/`[inv]` khoe đồ trong chat (`InteractiveChat`) |
| `/trip skill` *(hoặc `Shift + F`)* | Thi triển **1 Kỹ Năng Nguyên Tố duy nhất** *(hệ số Boss `×0.50` DMG/CC)* |
| `/trip rank` · `/trip dummy [clear]` | Nâng **Rank Bàn Tế I–III** bằng Trophy Boss tay phụ · Triệu hồi/dọn **Hình Nhân Đo DPS `TRIP_DUMMY`** |
| `/tmtest` *(hoặc `/tmtest tp <boss>`, `/tmtest vfx <boss>`)* | **Plugin QA Độc Lập:** Chuột trái dịch tới đúng Đền/Công trình thật + phát Vật Triệu Hồi · Chuột phải spawn nhanh · Shift+Click xem VFX |
| `/graves` *(hoặc `/trip grave`)* | Mở GUI **Bia Mộ 3D `GravesX`** *(Hologram, bảo vệ chủ mộ & La bàn chỉ đường; lấy 100% đồ & 75% EXP trong 120 phút)* |

---

## 🙏 Nguồn Cộng Đồng & Credits

- **Thế giới, Công trình & Vật phẩm (Modrinth 26.3):** Stardust Labs (`Terralith`, `Incendium`, `Nullscape`), Kohara (`Stellarity 6.0.1`), NovaWostra (`Dungeons & Taverns` + 9 Overhauls), Biban_Auriu (`Towns & Towers`), Hoponopono (`Hopo` Mineshaft / Portals / Underwater Ruins), `Structory` & `Structory: Towers`, `Explorify`, Katter (`Katter's Structures v2.9`), `Tidal Towns`, Creature Comforts (`Crop & Kettle v1.4`), `Timber`.
- **Model 3D, Resource Pack & Plugins Nền:** Eftann (`Blades of Majestica`), Modrinth (`warden-pack`, `hell-pack`, `quartz-pack` chuyển native MC 26.3 Zero-OptiFine), toxicity188 (`BetterModel 3.8` MIT), Lumine (`MythicMobs 5.14`), Ranull / Legoman99573 (`GravesX` Modrinth). *(Zero-Shader RP — không dùng Oraxen hay OptiFine).*
- **Schematic Đấu Trường La Mã Tremorzilla:** [Arena - Roman style (Survival Friendly)](https://www.planetminecraft.com/project/arena-roman-style-survival-friendly/) (PlanetMinecraft).
- **Trang Wiki Live (Auto-deploy GitHub Pages):** https://locgg1712.github.io/Trip-Monogatari/
