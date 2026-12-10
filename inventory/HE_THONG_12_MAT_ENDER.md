# BƯỚC 3 — HỆ THỐNG 16 MẮT ENDER 3D × NGHI THỨC CỔNG STELLARITY (MC 26.3)

> **Chuẩn End Remastered 1:1:** Tổng cộng **16 Mắt Ender 3D độc quyền** — người chơi chỉ cần sưu tầm & lắp **bất kỳ 12 Mắt khác nhau** vào 12 khung `end_portal_frame` để khai mở Cổng The End (không bao giờ bị kẹt cứng vì thiếu 1 công trình hiếm!).  
> **Xem trước 16 Mắt 2D/3D:** [preview_12_ender_eyes.png](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/preview_12_ender_eyes.png)

## 1. Trọn Bộ 3 Dạng Hiển Thị cho Mỗi Mắt (48 Model 2D + 3D)
1. **Trong Túi Đồ (GUI):** Icon pixel-art 16×16 (`models/item/eye/<id>.json`).
2. **Cầm Trên Tay & Bay Xoay Quanh Cổng Stellarity:** **Khối Cầu Mắt 3D phát sáng** (`models/item/eye_orb/<id>.json`).
3. **Khi Lắp Vào Khung `end_portal_frame`:** **Khối Đá Mắt 3D vuông (`10×3.5×10`)** (`models/item/eye_block/<id>.json`).

## 2. Quy Trình Mở Cổng Kết Hợp `Stellarity 6.0.1`
1. Chuột phải lắp từng Mắt 3D vào 12 khung trống *(tự xóa mắt vanilla sinh sẵn, chống lắp trùng, khóa công thức `minecraft:ender_eye`; plugin `TripMonogatariCore` / `EndPortalGuardListener` cũng chặn gắn mắt vanilla thường trực tiếp lên khung cổng)*.
2. Ngay khi lắp đủ **12 Mắt khác nhau** (bất kỳ 12 trong 16 Mắt), hệ thống tự động gọi hoạt ảnh mở cổng 170 tick của `Stellarity 6.0.1` (`stellarity.end_portal_animation`) và **đổi đúng 12 Mắt 3D bạn vừa chọn lắp** thành 12 Khối Cầu Mắt 3D bay xoay quanh cổng vĩnh viễn!
3. Đủ **6/16 Mắt** tự tặng **Bản Đồ Dẫn Đường Stronghold**.
4. Lệnh Test nhanh cho Admin: `/loot give @s loot trip_monogatari:item/eye/all_16_bundle`

## 3. Danh sách Đầy Đủ 16 Mắt Ender 3D & Nguồn Sưu Tầm

| # | ID (`trip_monogatari:item/eye/*`) | Tên | Nguồn Công trình 26.3, Hành động & Boss | Tỉ lệ |
|---|---|---|---|---|
| 1 | `old_eye` | **Mắt Cổ Đại** (*Old Eye*) | Rương Kim Tự Tháp Sa Mạc (DnT Desert Temple) & Di tích cát | `70%` |
| 2 | `rogue_eye` | **Mắt Rừng Rậm** (*Rogue Eye*) | Rương Đền Rừng Rậm (DnT Jungle Temple) & Mini-Boss Mimic | `75%` |
| 3 | `cold_eye` | **Mắt Băng Giá** (*Cold Eye*) | Rương Lều Tuyết / Làng Tuyết & Mini-Boss Fair Challenger | `70%` |
| 4 | `lost_eye` | **Mắt Mỏ Cổ** (*Lost Eye*) | Rương Hầm Mỏ Bỏ Hoang (Hopo Mineshaft) & Mini-Boss Magnetron | `55%` |
| 5 | `black_eye` | **Mắt Hải Tặc** (*Black Eye*) | Kho Báu Chôn, Tàu Đắm & Di Tích Dưới Nước (Hopo Underwater Ruins) | `65%` |
| 6 | `guardian_eye` | **Mắt Biển Sâu** (*Guardian Eye*) | Hạ Elder Guardian / Đền Đại Dương (DnT) hoặc World Boss Hullbreaker | `100%` |
| 7 | `magical_eye` | **Mắt Huyền Thuật** (*Magical Eye*) | Hạ Evoker / Dinh Thự Rừng (DnT Mansion) hoặc Raid Boss Shogun | `100%` |
| 8 | `witch_eye` | **Mắt Phù Thủy** (*Witch Eye*) | Túp Lều Đầm Lầy (DnT Swamp Hut) hoặc Mini-Boss Witch Sisters | `45%` |
| 9 | `undead_eye` | **Mắt Bất Tử** (*Undead Eye*) | Hầm Ngục Quái Vật (Simple Dungeon) & Boss The Immortal / Blighted Marrow | `60%` |
| 10 | `nether_eye` | **Mắt Địa Ngục** (*Nether Eye*) | Pháo Đài Nether (DnT / Incendium) & Dungeon Boss Blazing Devil | `70%` |
| 11 | `cursed_eye` | **Mắt Nguyền Rủa** (*Cursed Eye*) | Kho Báu Bastion (Nether / Incendium) & Boss Warped Mosco | `75%` |
| 12 | `wither_eye` | **Mắt Hắc Ám** (*Wither Eye*) | Hạ Wither, Thành Cổ (DnT Ancient City) hoặc Dungeon Boss The Forsaken | `100%` |
| 13 | `corrupted_eye` | **Mắt Tha Hóa** (*Corrupted Eye*) | Tháp Cướp Bóc (DnT Pillager Outpost) & Raid Boss Mega Knight / Redstone Golem | `75%` |
| 14 | `cryptic_eye` | **Mắt Cổ Ngữ** (*Cryptic Eye*) | Tỉ lệ nhận khi Phù phép trên Bàn Enchant (Enchanting Table) & Mini-Boss Farseer | `15%` |
| 15 | `evil_eye` | **Mắt Tham Lam** (*Evil Eye*) | Tỉ lệ nhận khi Giao dịch với Dân Làng (Villager Trade) & Dungeon Boss Grimgar | `12%` |
| 16 | `exotic_eye` | **Mắt Kỳ Dị** (*Exotic Eye*) | Chế tạo bằng Trái Tim Đại Dương + 4 Mảnh Prismarine + 4 Vỏ Ốc (Crafting Table) hoặc Boss Tremorzilla | `100%` |
