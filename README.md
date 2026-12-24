<div align="center">

# 🌿 Trip Monogatari — Paper 26.3 Vanilla-Client RPG

**Tái hiện trọn vẹn modpack sinh tồn – phiêu lưu *Trip Monogatari* trên PaperMC 26.3 cho người chơi vào bằng 100% Minecraft Vanilla Client — không cần cài Mod, không cần OptiFine, Zero-Shader!**

[![PaperMC](https://img.shields.io/badge/PaperMC-26.3%20(Java%2025)-1e88e5?style=for-the-badge)](https://papermc.io/)
[![Vanilla Client](https://img.shields.io/badge/Client-100%25%20Vanilla%20Zero--Shader-22c55e?style=for-the-badge)](#)
[![Bosses](https://img.shields.io/badge/Boss%20Encounters-20%20Boss%20V4%20%E2%80%A2%2022%20Models-a855f7?style=for-the-badge)](boss_studio/BOSS_V4.md)
[![Wiki](https://img.shields.io/badge/B%C3%A1ch%20Khoa%20Wiki-213%20B%C3%A0i%20Vi%E1%BA%BFt-f59e0b?style=for-the-badge)](https://locgg1712.github.io/Trip-Monogatari/)

**[Tiến độ cải tiến toàn dự án](TIEN_DO_CAI_TIEN.md)** · **[📊 STATUS & Số Liệu Chuẩn](STATUS.md)** · **[📖 Mở Trang Wiki](https://locgg1712.github.io/Trip-Monogatari/)** · **[🧭 Lộ Trình Người Chơi A–Z](inventory/LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md)** · **[📐 Đặc Tả (`specs/`)](specs/README.md)** · **[🐉 Boss V4](boss_studio/BOSS_V4.md)** · **[⚔️ 24 Thần Binh 3D](inventory/VU_KHI_VA_CO_VAT_STEP5.md)** · **[🚀 Cài Server 4 Bước](INSTALL_PAPER_26_3.md)**

</div>

> **Trạng thái hiện tại: `IMPLEMENTING`** — Các gói datapack, resource pack Zero-Shader, plugin tối thiểu và Wiki đã vượt qua kiểm tra tự động / Vanilla GameTest ngoại tuyến; các lượt chơi thử thực tế trên Paper 26.3 với Vanilla Client 26.3 đang chờ xác nhận trong [`tests/LUOT_CHOI.csv`](tests/LUOT_CHOI.csv) (`0/26`).

---

## 🖼️ Trưng Bày Hình Ảnh Thực Tế (Render 3D & Đấu Trường V4)

### 🐉 World Boss & Boss Đỉnh Cao 3D (100% Datapack `item_display` + `interaction` hitboxes)
<p align="center">
  <img src="wiki/public/assets/bosses/luxtructosaurus.png" width="19%" alt="Luxtructosaurus World Boss" />
  <img src="wiki/public/assets/bosses/void_worm.png" width="19%" alt="Void Worm World Boss" />
  <img src="wiki/public/assets/bosses/tremorzilla.png" width="19%" alt="Tremorzilla World Boss" />
  <img src="wiki/public/assets/bosses/hullbreaker.png" width="19%" alt="Hullbreaker World Boss" />
  <img src="wiki/public/assets/bosses/forsaken.png" width="19%" alt="The Forsaken Dungeon Boss" />
</p>

### ⚔️ 24 Phần Thưởng Boss V2 (`Sidegrade · Pháp Khí · Di Vật Curios Zero-Tick`)
<p align="center">
  <img src="wiki/public/assets/weapons/lux_sunbreak_greatsword.png" width="19%" alt="Đại Kiếm Nhật Thực Sunbreak" />
  <img src="wiki/public/assets/weapons/astral_void_blade.png" width="19%" alt="Cầu Dẫn Khe Nứt Void" />
  <img src="wiki/public/assets/weapons/forsaken_sculk_scythe.png" width="19%" alt="Lưỡi Hái Hắc Ám The Forsaken" />
  <img src="wiki/public/assets/weapons/shogun_muramasa.png" width="19%" alt="Yêu Đao Muramasa" />
  <img src="wiki/public/assets/weapons/holy_well_aegis.png" width="19%" alt="Thánh Ấn Hộ Mệnh 3D" />
</p>

### 🏛️ 20/20 Đấu Trường Boss V4 & Địa Hình 3 Chiều Không Gian
<p align="center">
  <img src="boss_studio/20-dau-truong-F2.jpg" width="98%" alt="Tổng hợp 20 đấu trường Boss V4 trong Minecraft Java 26.3" />
</p>
<p align="center">
  <img src="wiki/public/assets/media/tremorzilla_arena.jpg" width="48%" alt="Đấu Trường La Mã Cổ Đại Tremorzilla 51x23x37" />
  <img src="wiki/public/assets/media/incendium_2.jpg" width="48%" alt="Thành Cấm Địa & Bàn Tế Địa Ngục (Incendium)" />
</p>
<p align="center">
  <img src="wiki/public/assets/media/stellarity_dragon.jpg" width="48%" alt="The End Đại Tu (Stellarity 6.0.1 x Nullscape)" />
  <img src="wiki/public/assets/media/dnt_crypts.jpg" width="48%" alt="Hầm Mộ Cổ & Công Trình Khổng Lồ (Dungeons & Taverns)" />
</p>

---

## ✨ Điểm Nổi Bật Của Dự Án (Chuẩn PaperMC 26.3 — Datapack-First)

| Trụ cột nội dung | Chi tiết đã triển khai (`0 errors` trên `validate.py` / `dp_lint --target 26.3`) |
|---|---|
| **🌍 Thế giới & Công trình (`31` Datapacks)** | **`29` Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Stellarity 6.0.1 × Nullscape 2.0.1` gộp **28 biome The End**, `Dungeons & Taverns` + `9` gói Overhaul, `Towns & Towers`, `Tidal Towns`, `Hopo` ×3, `Structory` + `Towers`, `Explorify`, `Katter's Structures`, `Crop & Kettle v1.4`, `Timber` + 4 gói trang trí/gacha 26.3) + **`1` cầu nối Stellarity × Nullscape** + **`1` lõi `trip_monogatari`** *(tích hợp sẵn `Fast Leaf Decay` & **Đấu Trường La Mã Cổ Đại Tremorzilla `51×23×37`**)*! |
| **🐉 20 Boss V4 (22 Model `.bbmodel` · 100% Datapack)** | **20 trận Boss** (`22` mô hình `256×256` thuần Datapack **`375` phần `item_display` + `32` vùng va chạm `interaction` + `BossHitboxBridgeListener`**) — **đã gỡ vĩnh viễn `BetterModel`, `MythicMobs` và `Oraxen`**. Đủ **`55/55` mã chiêu** có clip Blockbench riêng, **`20/20` đấu trường** (`6` bàn tế triệu hồi + `14` sân thủ hộ), đổi mục tiêu tổ đội, cửa sổ hồi thế 3s, **5 chiêu Rồng Ender `True Ending`** gắn an toàn lên Rồng `Stellarity 6.0.1` & **`26` Phù Phép chuẩn MC 26.3**. |
| **📘 Sách Công Thức Bàn Chế Tạo (`36/36`)** | Toàn bộ **`36` công thức chế tạo 3×3** (Ba Lô, Hộp Cổ Vật, Sổ Tay, Cần Câu, Mũi Tên Đặc Biệt, 3 Bùa Hộ Mệnh, Trident, XP Tome, La Bàn Thiên Nhiên, bộ Scuba, 4 Thần Binh chế tạo, Lõi Bàn Tế, Lõi Lăng Kính, Mắt Kỳ Dị, 6 lễ vật triệu hồi) đều có `category` chuẩn và **tự động mở khóa trong nút Sách Công Thức (xanh lá)** cho mọi người chơi. Giữ nguyên khóa `minecraft:ender_eye` cho End Remastered. |
| **⚒️ Bàn Tế Rèn 3D & WHQ V2** | Hạ bất kỳ Boss nào → **Bàn Tế Rèn 3D** phát sáng mọc ngay tại chỗ *(hoặc tự dựng tại căn cứ bằng **Lõi Bàn Tế** ném lên `Smithing Table`/`Lodestone`)*. Ném Sách / **Sách Ấn Ký Trống** lên Bàn Tế để rèn **24 Phần Thưởng Boss V2** và **giữ nguyên 100% Phù Phép**. **WHQ V2:** `3` bộ giáp (`Warden`, `Hell`, `Quartz` — đồng nhất **`20 Def / 12 Tough / 40% KB`**), `11` vũ khí/công cụ, `3` Khuôn rèn (`Echo`, `Wither`, `Prismatic`) nhân bản bằng **`7` Kim Cương**. |
| **🧩 Mod Waves 1–2, Wildlife & Ribbits** | **Wave 1:** `4` mũi tên đặc biệt, chế tạo Trident, `3` Bùa Hộ Mệnh (*Cuồng Phong, Hỏa Diệm, Hư Không*), XP Tome, tiện ích sinh tồn. **Wave 2:** La Bàn Thiên Nhiên, **bộ lặn Scuba Gear** + áp suất đáy biển (`Y ≤ 45`, `22%` trục vớt kho báu khi mặc ≥2 mảnh), **`8` biến thể Creeper & Enderman**. **Wildlife:** Gấu Mèo, Quạ Đen, Mòng Biển & **Làng Ếch Đầm Lầy (`Ribbits` 5 nghề)**. |
| **👁️ 16 Mắt Ender 3D × Vòng Mắt Xoay Lơ Lửng** | Chuẩn 1:1 **End Remastered** (2D GUI, Khối Đá Mắt 3D lắp khung, Khối Cầu Mắt 3D phát sáng). Lắp bất kỳ **12/16 Mắt khác nhau** sẽ kích hoạt **nghi thức 6 giây thuần Datapack**: 12 quả cầu mắt bay lên xoáy tụ năng lượng, bùng nổ mở cổng rồi **xoay lơ lửng vĩnh viễn** quanh vòng ngoài Cổng The End (0 `armor_stand`!). |
| **🎣 Câu Cá V2 (`40` Loài) & `40` Món SOL** | **`28` loài cá Trip** (`16` loài nước ngọt/rừng/biển/dung nham Nether + `12` loài hang động/băng/đêm/bão mới), `8` hồ Biome×Độ sâu×Thời tiết×Ngày/Đêm, kích thước `18–240 cm`, `4` bậc phẩm chất, **Minigame căng dây ActionBar**, `3` Rương Kho Báu, `4` Cần Câu nâng cấp & **Sổ Tay Kỷ Lục Câu Cá**; giữ nguyên **`12` Cá Hư Không `Stellarity 6.0.1`** ở The End. **`40` món SOL** thưởng **EXP kỷ niệm** (*`+40 EXP` mỗi 4 món, `+200 EXP` ở 40/40 — **không cộng máu tối đa***). |
| **🌪️ Tứ Nguyên Tố V3.0 (`Spirit Realm`) & 5 Chức Nghiệp** | Chiều không gian **`trip_monogatari:spirit_realm`** (`5` biome, `8` Heroic Rigs gồm `4` Linh Thể + `4` Hộ Vệ, **`4×5 = 20` giai đoạn thử thách công bằng** có lưu Checkpoint & không mất đồ), **`12` kỹ năng Ngự Thuật** dùng bằng tổ hợp phím (**`Shift + F`** Ô 1 · **`S + F`** Ô 2 · **`W + F`** Ô 3 · **`F` thường giữ đổi tay phụ** · **`G` Quick Actions** đổi sang **`R`** trong Controls + dự phòng Shift kép) với **Zero-Shader Skill HUD (`45` glyph)**, **`4` Sự Kiện Thiên Văn**. **`5` Chức Nghiệp độc lập** (*Kiếm Sĩ, Pháp Sư, Cung Thủ, Hộ Vệ, Thích Khách*) với **`60` nút kỹ năng** (gồm **`15` chuyên tinh bậc 4**, tối đa `15` SP, tẩy điểm miễn phí). |
| **🎒 Sinh Tồn, Hành Trang & `92` Thành Tựu** | **Ba Lô 3D 6 bậc (`9 → 180` ô · 4 trang, chứa Shulker, `16` skin 3D)**, **Hộp Cổ Vật (`6` ô Curios)**, **Waystones trên khối `Lodestone`** (`16` điểm · hồi chiêu `45s`), **Khát Nước (`20/20`) & Nhiệt Độ (°C)**, **Bia Mộ 3D `GravesX`**, **4 Tab Thành Tựu (`92` mốc / `10` chương)** song song với thành tựu Stellarity / Incendium / DnT. |
| **📖 Wiki Bách Khoa (`213` Bài · GitHub Pages)** | Dựng bằng **Astro 5 + Pagefind**: **`213` bài viết** (`236` trang HTML), đầy đủ **36/36 công thức**, **26 phù phép**, **20 Boss V4** (kèm tín hiệu né & khắc chế), **60 nút chức nghiệp**, **12 kỹ năng nguyên tố**, **28+12 loài cá & 40 món SOL**, viết 100% cho người chơi. |

---

## 📂 Cấu Trúc Dự Án

```text
Trip Monogatari/
├── datapack/trip_monogatari/          # Datapack lõi MC 26.3 (755 JSON, 1,380 .mcfunction)
├── resourcepack/trip_monogatari/      # Resource Pack Zero-Shader 26.3 (1,718 JSON: 825 item defs, 883 models, 649 PNG)
├── models/bosses/                     # 22 file .bbmodel gốc & tài nguyên kiểm định
├── boss_studio/                       # Tài liệu, ảnh F2 và bảng tiến độ 20 đấu trường & 55 chiêu Boss V4
├── plugin-config/GravesX/config/      # Cấu hình Bia Mộ 3D GravesX (120 phút, bảo vệ chủ, 75% EXP)
├── plugin-source/
│   ├── TripMonogatariCore/            # Java Minimal Kernel Paper 26.3 (JDK 25 · 71 JUnit tests)
│   └── TripMonogatariTestSuite/       # Plugin QA độc lập (JDK 25 · 25 JUnit tests)
├── specs/                             # Đặc tả hệ thống & hướng dẫn tham chiếu
├── wiki/                              # Bách Khoa Toàn Thư Astro 5 + Pagefind (213 bài / 236 HTML — GitHub Pages)
├── tools/                             # Bộ script dựng gói, chuẩn bị bản thử V4 & đóng gói dist/
├── tests/                             # validate.py (dp_lint 26.3 + RP + RECIPE-BOOK) & bộ kiểm tra V4 / GameTest
├── STATUS.md                          # Nguồn sự thật duy nhất (số liệu, cân bằng & quyết định đã khóa)
├── TIEN_DO_CAI_TIEN.md                # Bảng theo dõi tiến độ cải tiến toàn dự án
└── INSTALL_PAPER_26_3.md              # Hướng dẫn cài đặt server Paper 26.3 trong 4 bước
```

---

## 🚀 Tự Dựng Bản Thử & Kiểm Định Ngoại Tuyến

Repository gọn nhẹ (không chứa `.jar` bản quyền hay `.zip` bên thứ 3). Yêu cầu Python 3.12, JDK 25 LTS, Gradle 9.9.3 và Node.js 22:

```bash
# 1. Dựng bản thử V4 nội bộ & kiểm tra toàn diện datapack + RP + 36/36 Recipe Book
python3 tools/build_boss_v4.py --local
python3 tests/validate.py

# 2. Chạy kiểm tra cú pháp lệnh & Vanilla 26.3 GameTests
python3 tools/prepare_boss_v4.py --local
python3 tests/check_boss_v4.py --local
python3 tests/check_v4_rituals.py --local

# 3. Kiểm thử Java Plugin (JDK 25)
(cd plugin-source/TripMonogatariCore && gradle test --no-daemon)
(cd plugin-source/TripMonogatariTestSuite && gradle test --no-daemon)

# 4. Kiểm tra & dựng Wiki Astro + Pagefind
npm --prefix wiki run typecheck
npm --prefix wiki test
npm --prefix wiki run build
```

Xem chi tiết cài đặt máy chủ tại **[INSTALL_PAPER_26_3.md](INSTALL_PAPER_26_3.md)** và hướng dẫn bản thử V4 tại **[boss_studio/BOSS_V4.md](boss_studio/BOSS_V4.md)**.

---

## 🎮 Thao Tác & Lệnh Nhanh Trong Game

| Thao tác / Lệnh | Chức năng |
|---|---|
| **Bàn Chế Tạo 3×3 → Sách xanh lá** | Xem & đặt nhanh toàn bộ **`36/36` công thức đặc sản** Trip Monogatari (tự động mở khóa ngay khi vào thế giới) |
| **Phím `L` (Advancements)** | Mở **4 Tab Thành Tựu Trip Monogatari (`92` mốc / `10` Chương)** cùng thành tựu Stellarity / Incendium / DnT |
| **`Shift+F` · `S+F` · `W+F` · `G`** *(không chiếm ô Hotbar)* | **`Shift+F`** (Ô 1) · **`S+F`** (Ô 2) · **`W+F`** (Ô 3) — thi triển 3 kỹ năng **Tứ Nguyên Tố** (**`F` thường** giữ nguyên đổi tay phụ); **`G`** (*Quick Actions*, đổi sang `R` trong Điều khiển) mở bảng chỉnh |
| **`/trigger tm_dialog`** *(hoặc Sổ Tay)* | Mở Sổ Tay Trung Tâm (`20` Boss, `16` Mắt Ender, Waystones, Chức Nghiệp, Nhiệm Vụ...) |
| **`/trigger tm_class`** · **`/trigger tm_spirit`** | Mở **Sổ Chức Nghiệp (`5` phái · `60` nút)** · mở **Nhật Ký Linh Giới (`Spirit Realm`)** |
| **`/trigger tm_fish`** · **`/trigger tm_waystone`** | Mở **Sổ Tay Kỷ Lục Câu Cá (`28+12` loài)** · mở bảng dịch chuyển **Waystones (`16` điểm)** |
| **Ném (`Q`) lên Bàn Tế** | Ném lễ vật lên **Bàn Tế Triệu Hồi** tại Đền để gọi Boss · ném Sách / **Sách Ấn Ký Trống** lên **Bàn Tế Rèn 3D** để rèn Thần Binh (giữ 100% Phù Phép) |
| **Khối Waystone (`Lodestone` vật lý)** | **Chuột Phải trực tiếp vào `Lodestone`** để đăng ký (tối đa `16` điểm) và dịch chuyển trong phạm vi `5.5` block *(CD `45s`, tự kiểm tra an toàn)* |
| **Ba Lô 3D** *(Chuột Phải / Shift+Chuột Phải)* | Mở kho **Ba Lô `9 → 180` ô (4 trang, chứa Shulker)** · nâng bậc & đổi **16 skin 3D** |
| **Hộp Cổ Vật** *(Chuột Phải)* | Mở **GUI 6 Ô Curios** kéo-thả trực tiếp (Head, Necklace, Ring, Belt, Hands, Boots) |
| **`/trip rank`** · **`/trip dummy [clear]`** | Nâng **Rank Bàn Tế I–III** bằng Trophy Boss · triệu hồi/dọn **Hình Nhân Đo DPS** |
| **`/graves`** *(hoặc `/trip grave`)* | Mở GUI **Bia Mộ 3D `GravesX`** *(bảo vệ chủ, giữ 100% đồ & 75% EXP trong 120 phút)* |

---

## 🙏 Nguồn Cộng Đồng & Credits

- **Thế giới, Công trình & Vật phẩm (Modrinth 26.3):** Stardust Labs (`Terralith`, `Incendium`, `Nullscape`), Kohara (`Stellarity 6.0.1`), NovaWostra (`Dungeons & Taverns` + 9 Overhauls), Biban_Auriu (`Towns & Towers`), Hoponopono (`Hopo` Mineshaft / Portals / Underwater Ruins), `Structory` & `Structory: Towers`, `Explorify`, Katter (`Katter's Structures v2.9`), `Tidal Towns`, Creature Comforts (`Crop & Kettle v1.4`), `Timber`.
- **Model 3D, Resource Pack & Plugins Nền:** Eftann (`Blades of Majestica`), Modrinth (`warden-pack`, `hell-pack`, `quartz-pack` chuyển native MC 26.3 Zero-OptiFine), Ranull / Legoman99573 (`GravesX`), `PacketEvents`, `InteractiveChat`. *(100% Datapack Boss Engine — đã gỡ vĩnh viễn `BetterModel`, `MythicMobs` và `Oraxen`.)*
- **Schematic Đấu Trường La Mã Tremorzilla:** [Arena - Roman style (Survival Friendly)](https://www.planetminecraft.com/project/arena-roman-style-survival-friendly/) (PlanetMinecraft).
- **Trang Wiki Live (Auto-deploy GitHub Pages):** https://locgg1712.github.io/Trip-Monogatari/
