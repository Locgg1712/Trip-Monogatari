# BƯỚC 5 — 24 VŨ KHÍ BOSS 3D, BÀN TẾ RÈN & 16 CỔ VẬT (ZERO-TICK • PAPER 26.3)

> **Kiến trúc:** 100% Data Component & Zero-Tick `_technical` Enchantments (`post_attack` — **0 tick polling**), sử dụng bộ model 3D `Blades of Majestica` + Khiên/Cung/Đinh Ba/Mũ RPG 3D đã trích lọc ở Bước 2.

## 1. 24 Vũ Khí & Khiên 3D Boss (Cân bằng theo Tier 1 → Tier 5)

| # | ID (`trip_monogatari:item/weapon/*`) | Tên | Boss nguồn | Tier | DMG / SPD | Nội tại Zero-Tick |
|---|---|---|---|---|---|---|
| 1 | `astral_void_blade` | **Lưỡi Kiếm Vết Nứt Hư Vô** | `void_worm` | T4 | `11.5 / -2.2` | Hư Vô Phá Giáp |
| 2 | `hemolymph_bloodedge` | **Huyết Kiếm Warped Mosco** | `warped_mosco` | T3 | `9.8 / -2.3` | Huyết Tương Hấp Huyết |
| 3 | `forsaken_sculk_scythe` | **Lưỡi Hái Hắc Ám The Forsaken** | `forsaken` | T4 | `11.2 / -2.4` | Cộng Hưởng Sóng Âm |
| 4 | `tremor_creation_splitter` | **Đại Đao Phản Ứng Hạt Nhân** | `tremorzilla` | T4 | `12.2 / -2.8` | Phóng Xạ Hạt Nhân |
| 5 | `hullbreaker_abyssal_blade` | **Thánh Kiếm Vực Thẳm Hullbreaker** | `hullbreaker` | T4 | `11.0 / -2.2` | Triều Cường Vực Sâu |
| 6 | `lux_sunbreak_greatsword` | **Đại Kiếm Nhật Thực Sunbreak** | `luxtructosaurus` | T5 | `13.0 / -2.5` | Hỏa Ngục Dung Nham |
| 7 | `redstone_fuse_hammer` | **Chiến Búa Lõi Redstone** | `redstone_golem` | T2 | `9.2 / -2.8` | Lôi Điện Nam Châm |
| 8 | `megaknight_fuse_blade` | **Trọng Kiếm Hắc Kỵ Sĩ** | `mega_knight` | T2 | `8.6 / -2.5` | Chấn Động Chiến Tướng |
| 9 | `shogun_muramasa` | **Yêu Đao Muramasa Của Shogun** | `master_samurai` | T3 | `10.0 / -1.9` | Cư Hợp Huyết Kiếm |
| 10 | `royal_guard_tyr_shield` | **Đại Khiên Hoàng Gia Tyr** | `royal_guard` | T2 | `Khiên / Cung` | Chỉ số Giáp/Tầm xa |
| 11 | `immortal_lichblade` | **Lichblade Bất Tử Thức Tỉnh** | `the_immortal` | T2 | `8.8 / -2.3` | Dịch Bệnh Héo Úa |
| 12 | `blazing_demon_greataxe` | **Đại Rìu Ác Quỷ Địa Ngục** | `blazing_devil` | T3 | `10.6 / -2.8` | Hỏa Ngục Dung Nham |
| 13 | `grimgar_demonic_cleaver` | **Chiến Phủ Cuồng Nộ Grimgar** | `grimgar_bugbear` | T2 | `9.4 / -2.7` | Chấn Động Chiến Tướng |
| 14 | `marrow_plague_longsword` | **Trường Kiếm Dịch Bệnh Blighted** | `blighted_marrow` | T3 | `9.8 / -2.3` | Dịch Bệnh Héo Úa |
| 15 | `morbex_magi_scythe` | **Lưỡi Hái Tử Linh Morbex** | `morbex_feared` | T3 | `9.6 / -2.2` | Thu Hoạch Linh Hồn |
| 16 | `challenger_royal_greatsword` | **Đại Kiếm Vương Quyền Sa Ngã** | `fair_challenger` | T2 | `8.6 / -2.4` | Băng Giá Hoàng Gia |
| 17 | `magnetron_mjolnir` | **Lôi Búa Từ Trường Mjolnir** | `magnetron` | T3 | `10.4 / -2.6` | Lôi Điện Nam Châm |
| 18 | `farseer_watcher_claymore` | **Trọng Kiếm Tiên Tri Farseer** | `farseer` | T3 | `9.6 / -2.3` | Thu Hoạch Linh Hồn |
| 19 | `mimic_vampiric_needle` | **Đoản Kiếm Răng Vàng Mimic** | `mimic` | T1 | `7.4 / -1.6` | Huyết Tương Hấp Huyết |
| 20 | `witch_coven_loki_staff` | **Quyền Trượng Tam Tỷ Phù Thủy** | `witch_sister` | T2 | `8.2 / -2.1` | Dịch Bệnh Héo Úa |
| 21 | `freya_celestial_bow` | **Thần Cung Freya (3D)** | `Kho báu / Boss hiếm` | T3 | `Khiên / Cung` | Chỉ số Giáp/Tầm xa |
| 22 | `aegir_ocean_trident` | **Đinh Ba Hải Thần Aegir (3D)** | `Kho báu / Boss hiếm` | T4 | `10.5 / -2.5` | Triều Cường Vực Sâu |
| 23 | `medusa_aegis_shield` | **Khiên Hắc Xà Medusa (3D)** | `Kho báu / Boss hiếm` | T3 | `Khiên / Cung` | Chỉ số Giáp/Tầm xa |
| 24 | `holy_well_aegis` | **Thánh Khiên Ánh Sáng (3D)** | `Kho báu / Boss hiếm` | T4 | `Khiên / Cung` | Chỉ số Giáp/Tầm xa |

## 2. 16 Cổ Vật & Phụ Kiện (`trip_monogatari:item/artifact/*`)

| # | ID | Tên | Ô Trang Bị | Hiệu ứng |
|---|---|---|---|---|
| 1 | `scuba_goggles` | **Kính Lặn Biển Sâu (Scuba Gear)** | `head` | Đội đầu: Tăng gấp 3 thời gian thở & bơi nhanh dưới nước! |
| 2 | `witch_coven_hat` | **Mũ Phù Thủy Tam Tỷ** | `head` | Đội đầu: +2 May Mắn & +1 Tim tối đa. |
| 3 | `miner_lantern_hat` | **Mũ Thợ Mỏ Dạ Quang** | `head` | Đội đầu: +30% tốc độ đào & +1 tầm với đặt/phá khối! |
| 4 | `royal_boss_helm` | **Chiến Khôi Đại Đế** | `head` | Đội đầu: +4 Giáp & +2 Tim tối đa. |
| 5 | `demon_horn_crown` | **Vương Miện Sừng Ác Quỷ** | `head` | Đội đầu: +1.5 Sát thương & giảm 60% thời gian cháy! |
| 6 | `seraph_halo` | **Hào Quang Thiên Sứ** | `head` | Đội đầu: Nhẹ bước trên không & tăng +6 block rơi an toàn! |
| 7 | `running_shoes` | **Giày Lướt Gió Hermes** | `boots` | Tay phụ / Ô Phụ Kiện: +16% Tốc chạy & bước lên bậc cao hơn! |
| 8 | `power_glove` | **Găng Tay Cuồng Lực** | `hands` | Tay phụ / Ô Phụ Kiện: +2.0 Sát thương & +10% Tốc đánh. |
| 9 | `crystal_heart` | **Trái Tim Pha Lê** | `necklace` | Tay phụ / Ô Phụ Kiện: +4 Máu tối đa (+2 Tim). |
| 10 | `cloud_in_a_bottle` | **Đám Mây Trong Chai** | `belt` | Tay phụ / Ô Phụ Kiện: +25% Độ cao nhảy & +4 block rơi an toàn. |
| 11 | `obsidian_skull` | **Đầu Lâu Hắc Diện Thạch** | `necklace` | Tay phụ / Ô Phụ Kiện: +3 Độ cứng giáp & giảm 75% cháy. |
| 12 | `vampiric_ring` | **Nhẫn Huyết Tộc** | `ring` | Tay phụ / Ô Phụ Kiện: +1.2 Sát thương & +1 Tim tối đa. |
| 13 | `lucky_scarf` | **Khăn Choàng May Mắn** | `necklace` | Tay phụ / Ô Phụ Kiện: +3 May Mắn khi mở rương & câu cá! |
| 14 | `steadfast_spikes` | **Đinh Giày Vững Chãi** | `boots` | Tay phụ / Ô Phụ Kiện: +50% Kháng đẩy lùi & +2 Giáp. |
| 15 | `digging_claws` | **Móng Vuốt Đào Hầm** | `hands` | Tay phụ / Ô Phụ Kiện: +40% Tốc độ đào khối. |
| 16 | `scarab_amulet` | **Bùa Bọ Hung Sa Mạc** | `ring` | Tay phụ / Ô Phụ Kiện: +0.65 tầm đánh cận chiến & +8% tốc chạy! |

## 3. Cách Rèn & Test Nhanh
- **Bàn Tế Rèn Vũ Khí 3D:** Cầm Vũ khí/Khiên nền (Kim Cương cho Tier 1–2, Netherite cho Tier 3–5) ở **Tay Chính** + **Chiến Lợi Phẩm Boss** ở **Tay Phụ** → `/trigger tm_dialog` → **`⚒ Bàn Tế Rèn Vũ Khí Boss 3D`**.
- **Test nhanh:** `/loot give @s loot trip_monogatari:item/weapon/astral_void_blade` · `/loot give @s loot trip_monogatari:item/artifact/random_artifact`
