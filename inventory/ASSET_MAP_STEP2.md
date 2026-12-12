# BƯỚC 2 — DANH MỤC TÀI NGUYÊN ĐÃ TRÍCH LỌC & KHUNG DỰ ÁN (PAPER 26.3)

> **Datapack lõi:** `datapack/trip_monogatari/` (MC 26.3 format `121`, tích hợp sẵn **Fast Leaf Decay 0-lag**, Macro Damage Engine, Menu `dialog` 26.3 `/trigger tm_dialog`)  
> **Resource Pack lõi:** `resourcepack/trip_monogatari/` (MC 26.3 format `97.1`, **0 shader OpenGL cũ**, gộp sạch `font/default.json` với `Stellarity`)

## 1. Vũ khí Cận chiến 3D từ `Blades Of Majestica` (`trip_monogatari:weapon/<id>`)
- **Tổng cộng:** **119 mẫu vũ khí 3D** (201 texture PNG) — cô lập hoàn toàn trong namespace `trip_monogatari:weapon/*` (người chơi không thể dùng đe đổi tên để gian lận hình vũ khí Boss!).
- Danh sách rút gọn: `abominableblade, abominablegreatsaber, abominablescythe, aciddemon, amethyst_shuriken, ancient_royal_great_sword, aquantic_sacred_blade, aquantictrident, arcanethyst, ashura_blade, awakened_lichblade, bloodedge, bloodydeath, bramblethorn, brimstone_claymore, cariansword, chrono_blade, corruptedmythicblade, creationsplitter, crescentrose, cyberkatana, cybermantisblade, cybernetickatana, cyberneticknife` … *(tổng 119 mẫu)*.

## 2. 4 Mảng trích lọc từ kho RP tham khảo & gói tài nguyên bổ trợ *(đã loại bỏ file cũ & zero-shader)*
- **Vũ khí tầm xa / Trượng phép / Đinh ba (`trip_monogatari:ranged/*` — 11 mẫu):** `freya_bow`, `anubis_staff`, `loki_staff`, `jormungandr_staff`, `ankh_scepter`, `osiris_scepter`, `magic_staff`, `aegir_trident`, `heimdall_horn`, `cuuvi_fan`, `chimera_whip`
- **Khiên 3D có tư thế đỡ (`trip_monogatari:shield/*` — 3 mẫu):** `tyr_shield`, `medusa_shield`, `holy_well_shield`
- **Mũ RPG chọn lọc (`trip_monogatari:hat/*` — 8 mẫu):** `witch_hat`, `swimming_goggles`, `miner_hat`, `chef_hat`, `boss_helmet`, `demon_horn`, `halo`, `straw_hat`
- **Visual Enchantments & Câu cá:** **44 icon Enchantment** trong tooltip (gộp sạch `font/default.json` với Stellarity), **44 texture sách phù phép** (`enchanted_book.json`), và **13 texture cần câu** (`textures/item/rods/`) sẵn cho Bước 6.
