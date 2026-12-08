# BƯỚC 4 — HỆ THỐNG 20 BOSS 3D (`MythicMobs 5.14` + `BetterModel 3.8` + Bàn Tế Triệu Hồi)

> **Kiến trúc:** 20 file `.bbmodel` chuẩn hóa trong `plugin-config/BetterModel/models/trip_*.bbmodel` + **22 cấu hình Mob** (20 Boss + 2 chị em Witch Coven) + **56 Skills có Telegraph/3 Phase** + **20 DropTables** liên kết thẳng 16 Mắt Ender (Bước 3) & 20 Chiến Lợi Phẩm (Bước 5) + **6 Nghi Thức Triệu Hồi 3 giây** qua `/trigger tm_dialog`.

## Bảng Tổng Hợp 20 Boss 3D

| # | MythicMobs ID | BetterModel | Cấp / Tier | HP / DMG / Armor | Rơi Mắt Bước 3 | Cách gặp / Triệu hồi |
|---|---|---|---|---|---|---|
| 1 | `TRIP_BOSS_REDSTONE_GOLEM` | `trip_redstone_golem` | RAID_BOSS (Tier 2) | `900` / `14` / `10` | `corrupted_eye` (100%) | Đợt cuối Raid Làng / Pháo đài Illager |
| 2 | `TRIP_BOSS_MEGA_KNIGHT` | `trip_mega_knight` | RAID_BOSS (Tier 2) | `680` / `13` / `12` | `corrupted_eye` (100%) | Raid Làng / Pillager Outpost Overhaul |
| 3 | `TRIP_BOSS_SHOGUN` | `trip_master_samurai` | RAID_BOSS (Tier 3) | `1150` / `16` / `12` | `magical_eye` (100%) | Đợt cuối Raid / Woodland Mansion Overhaul |
| 4 | `TRIP_BOSS_ROYAL_GUARD` | `trip_royal_guard` | MINI_BOSS (Tier 2) | `320` / `10` / `10` | Chiến lợi phẩm | Hộ vệ trong Pháo đài & Dinh thự Illager |
| 5 | `TRIP_BOSS_THE_IMMORTAL` | `trip_the_immortal` | DUNGEON_BOSS (Tier 2) | `620` / `12` / `8` | `undead_eye` (100%) | Hầm mộ Undead & Dungeons & Taverns |
| 6 | `TRIP_BOSS_VOID_WORM` | `trip_void_worm` | WORLD_BOSS (Tier 4) | `2600` / `20` / `14` | Chiến lợi phẩm | Triệu hồi tại The End bằng Trùng Hư Vô Bí Ẩn |
| 7 | `TRIP_BOSS_WARPED_MOSCO` | `trip_warped_mosco` | WORLD_BOSS (Tier 3) | `1450` / `16` / `11` | `cursed_eye` (100%) | Triệu hồi tại Nether bằng Bọc Huyết Tương Biến Dị |
| 8 | `TRIP_BOSS_THE_FORSAKEN` | `trip_forsaken` | DUNGEON_BOSS (Tier 4) | `1350` / `19` / `14` | `wither_eye` (100%) | Ancient City Overhaul / Hang Bóng Tối |
| 9 | `TRIP_BOSS_TREMORZILLA` | `trip_tremorzilla` | WORLD_BOSS (Tier 4) | `2500` / `22` / `16` | `exotic_eye` (100%) | Triệu hồi bằng Thanh Nhiên Liệu Uranium |
| 10 | `TRIP_BOSS_HULLBREAKER` | `trip_hullbreaker` | WORLD_BOSS (Tier 4) | `2200` / `18` / `14` | `guardian_eye` (100%) | Triệu hồi tại Đại Dương Sâu bằng Chuông Vực Thẳm |
| 11 | `TRIP_BOSS_LUXTRUCTOSAURUS` | `trip_luxtructosaurus` | WORLD_BOSS (Tier 5) | `3200` / `24` / `18` | `nether_eye` (100%) | Triệu hồi bằng Hổ Phách Cổ Đại |
| 12 | `TRIP_BOSS_BLAZING_DEVIL` | `trip_blazing_devil` | DUNGEON_BOSS (Tier 3) | `920` / `15` / `12` | `nether_eye` (100%) | Pháo đài Nether (DnT / Incendium) |
| 13 | `TRIP_BOSS_GRIMGAR` | `trip_grimgar_bugbear` | DUNGEON_BOSS (Tier 2) | `680` / `14` / `10` | `evil_eye` (100%) | Hầm ngục Rừng & Dungeons & Taverns |
| 14 | `TRIP_BOSS_BLIGHTED_MARROW` | `trip_blighted_marrow` | DUNGEON_BOSS (Tier 3) | `860` / `14` / `12` | `undead_eye` (100%) | Hầm mộ Cổ & Stronghold |
| 15 | `TRIP_BOSS_MORBEX` | `trip_morbex_feared` | DUNGEON_BOSS (Tier 3) | `820` / `15` / `10` | `undead_eye` (100%) | Tháp Phù Thủy / Structory Towers / Dungeon |
| 16 | `TRIP_BOSS_FAIR_CHALLENGER` | `trip_fair_challenger` | MINI_BOSS (Tier 2) | `360` / `11` / `10` | `cold_eye` (100%) | Tàn tích Hoàng gia / Tháp Tuyết |
| 17 | `TRIP_BOSS_MAGNETRON` | `trip_magnetron` | MINI_BOSS (Tier 3) | `460` / `13` / `14` | `lost_eye` (100%) | Hầm mỏ sâu (Hopo Mineshaft) & Hang Từ |
| 18 | `TRIP_BOSS_FARSEER` | `trip_farseer` | MINI_BOSS (Tier 3) | `420` / `12` / `8` | `cryptic_eye` (100%) | Vùng biên giới & The End / Tháp Cổ |
| 19 | `TRIP_BOSS_MIMIC` | `trip_mimic` | MINI_BOSS (Tier 1) | `220` / `10` / `8` | `rogue_eye` (100%) | Hầm ngục, Đền Rừng & Hầm Mỏ (rơi Cổ Vật Bước 5) |
| 20 | `TRIP_BOSS_WITCH_KAIDAIA` | `trip_witch_sister` | MINI_BOSS (Tier 2) | `320` / `10` / `6` | `witch_eye` (100%) | Túp Lều Đầm Lầy (DnT) hoặc Triệu hồi bằng Chén Độc Tam Tỷ (tự gọi đủ 3 chị em!) |

## Lệnh Triệu Hồi & Kiểm Thử Nhanh cho Admin
- Test từng Boss: `/mm mobs spawn TRIP_BOSS_VOID_WORM` *(hoặc bất kỳ ID nào trong bảng trên)*
- Test lấy vật phẩm triệu hồi: `/loot give @s loot trip_monogatari:item/summon/mysterious_worm`
- Chép toàn bộ `plugin-config/BetterModel/models/*.bbmodel` vào `plugins/BetterModel/models/` và `plugin-config/MythicMobs/*` vào `plugins/MythicMobs/` → chạy `/bm reload` & `/mm reload`.
