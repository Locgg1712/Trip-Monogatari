# DANH MỤC HÌNH ẢNH BOSS, VŨ KHÍ 3D, CẢNH QUAN & TÀI NGUYÊN — TRIP MONOGATARI

> Toàn bộ tài nguyên trưng bày cá nhân trên Wiki nằm tại [wiki/assets/](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/wiki/assets/) và ảnh lưu trữ kiểm định nằm tại [models/previews/](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/).

## 1. Hệ Thống 22 Model Boss 3D (QA 93–98/100 · `BetterModel 3.8`)
Tất cả 20 Boss đều dùng texture **256×256**, animation mượt (`idle / walk / attack / hit / death` và `fly` với boss bay), đồng bộ giữa bản nguồn [models/bosses/](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/bosses/) và bản production [plugin-config/BetterModel/models/](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/plugin-config/BetterModel/models/):
- **19 Boss đơn thể:** `void_worm`, `warped_mosco`, `forsaken`, `tremorzilla`, `hullbreaker`, `luxtructosaurus`, `blazing_devil`, `grimgar_bugbear`, `blighted_marrow`, `morbex_feared`, `redstone_golem`, `mega_knight`, `master_samurai`, `royal_guard`, `the_immortal`, `fair_challenger`, `magnetron`, `farseer`, `mimic`.
- **3 Chị Em Phù Thủy tách model riêng biệt (`Tam Tỷ Phù Thủy`):** `witch_kaidaia`, `witch_malificaia`, `witch_sylvanaia` (tất cả đạt cổng kiểm định 360° QA 93–98/100; render từng con trên Wiki tại [wiki/assets/bosses/](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/wiki/assets/bosses/)).
- Thư mục nháp `out/` và các model cũ trùng lặp đã được dọn sạch; trong `models/` chỉ giữ `bosses/` (22 `.bbmodel`), `weapons/imported3d/`, và `previews/`.

## 2. Đấu Trường La Mã Cổ Đại Tremorzilla & Bàn Triệu Hồi 3D
- **Ảnh chụp in-game Đấu Trường La Mã Tremorzilla (`51×23×37`, Jigsaw 2 mảnh West + East):** [tremorzilla_arena.jpg](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/wiki/assets/media/tremorzilla_arena.jpg)
  - Nguồn schematic gốc: **[Arena - Roman style (Survival Friendly)](https://www.planetminecraft.com/project/arena-roman-style-survival-friendly/)** (PlanetMinecraft).
- **6 Bàn Tế Triệu Hồi Cố Định & Bàn Tế Rèn Thần Binh 3D:** xem mô tả & render trong [wiki/assets/media/](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/wiki/assets/media/) và phần Bàn Tế trên Wiki.

## 3. Resource Pack Lõi (`resourcepack/trip_monogatari/`) & Render Riêng Từng Món
- **Tổng kiểm kê hiện tại:** `503` file JSON (**`223` item definitions**, **`278` models**), **`406` file PNG**, `0` legacy OpenGL shader.
- **24 Phần Thưởng Boss V2 + 16 Cổ Vật (6 Mũ 3D + 10 Phụ Kiện Curios):** Mỗi món có ảnh render/icon riêng trên Wiki (`wiki/assets/weapons/`, `wiki/assets/artifacts/`), dựa trên nền vũ khí 3D của **Blades of Majestica** (*Eftann*, Modrinth) + trích xuất chuẩn hóa.
- **16 Mắt Ender 3D (48 Model: 2D GUI + Khối Cầu Bay + Khối Đá Lắp Khung):** icon riêng tại `wiki/assets/icons/eyes/` & bảng gộp [preview_12_ender_eyes.png](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/preview_12_ender_eyes.png).
- **16 Loài Cá Đặc Sản + 4 Cần Câu Nâng Cấp:** icon riêng tại `wiki/assets/icons/fish/`, `wiki/assets/icons/rods/` & [preview_step6_fishing.png](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/preview_step6_fishing.png).

## 4. Nguồn Cộng Đồng & Tín Nhiệm Dự Án
- **Vũ khí 3D (90+ mẫu AAA, Vanilla 26.3):** [Blades of Majestica](https://modrinth.com/resourcepack/blades-of-majestica) (*Realm of Majestica*).
- **Worldgen & End Endgame:** `Terralith`, `Incendium`, `Nullscape`, [Stellarity 6.0.1](https://modrinth.com/datapack/stellarity), `Dungeons & Taverns` + 9 gói Overhaul, `Towns & Towers`, `Tidal Towns`, `Structory`, `Explorify`, `Katter's Structures`, `Hopo`, `Crop & Kettle v1.4`, `Timber`.
- **Model Engine & Plugin Sinh Tồn:** [BetterModel 3.8.0](https://modrinth.com/plugin/bettermodel) (MIT), `MythicMobs 5.14`, [GravesX 2026.4.9.3](https://modrinth.com/plugin/gravesx).
- **Schematic Đấu Trường La Mã:** [Arena - Roman style (Survival Friendly)](https://www.planetminecraft.com/project/arena-roman-style-survival-friendly/) (PlanetMinecraft).
