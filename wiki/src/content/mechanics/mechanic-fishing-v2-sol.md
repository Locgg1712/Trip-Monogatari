---
id: "mechanic-fishing-v2-sol"
title: "Câu Cá Tương Tác V2 (40 Loài) & Ẩm Thực 40 Món"
slug: "mechanics/fishing-v2-sol"
type: "mechanic"
description: "Cẩm nang đầy đủ 28 loài Cá Trip (nước ngọt, rừng, biển, hang ngầm, băng, đêm, bão, dung nham), 12 Cá Hư Không The End, Minigame căng dây, 4 cần câu và 40 món ẩm thực."
category:
  - "mechanics"
tags:
  - "fishing"
  - "sol"
  - "food"
  - "lifestyle"
origin: "trip-monogatari"
icon: "/assets/icons/rods/neptunium_fishing_rod.png"
pixelArt: true
keyStats:
  - label: "Tổng loài cá"
    value: "40 loài (28 Trip + 12 The End)"
  - label: "Phẩm chất & Kích cỡ"
    value: "4 bậc · 18–240 cm"
  - label: "Sưu tầm ẩm thực"
    value: "40 món (+EXP kỷ niệm, 0 cộng HP)"
commands:
  - command: "/trigger tm_fish"
    description: "Mở Sổ Tay Kỷ Lục Câu Cá (tổng cá, kỷ lục cm, rương kho báu)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "item-rod-iron-fishing-rod"
  - "item-rod-diamond-fishing-rod"
  - "item-rod-neptunium-fishing-rod"
  - "item-rod-lava-fishing-rod"
  - "recipe-fishing-journal"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## 1. Cách Chơi Câu Cá Tương Tác V2
Hệ thống câu cá chia theo **Vùng × Độ sâu × Thời tiết × Ngày/Đêm**, giữ nguyên hoàn toàn **12 loài Cá Hư Không** ở The End:
- **Minigame Thanh Căng Dây:** Khi cá cắn câu, một thanh căng dây hiện trên màn hình. Canh đúng **tâm ★** khi giật cần để nhận **+1 bậc Phẩm chất** và **+25% chiều dài cá**!
- **4 bậc Phẩm chất:** **Thường (60%)** · **Hiếm (26%)** · **Sử Thi (11%)** · **Huyền Thoại (3%)** (chiều dài **18–240 cm**).
- **3 bậc Rương Kho Báu:** Câu trúng Rương **Thường**, **Hiếm**, hoặc **Vực Thẳm** rồi sử dụng để mở phần thưởng.
- **Sổ Tay Kỷ Lục Câu Cá:** Chế tạo từ [Bàn Chế Tạo 3×3](/wiki/recipes/fishing-journal/) (tự động mở khóa trong Sách Công Thức) để xem kỷ lục cá nhân.

## 2. 4 Cần Câu Nâng Cấp
| Cần Câu | May Mắn | Độ Bền | Công Thức | Ghi Chú |
|---|---:|---:|---|---|
| **Cần Câu Sắt** | +1 | 160 | [Xem công thức](/wiki/recipes/iron-fishing-rod/) | Khởi đầu săn cá đặc sản |
| **Cần Câu Kim Cương** | +2 | 420 | [Xem công thức](/wiki/recipes/diamond-fishing-rod/) | Tăng cơ hội cá hiếm & rương |
| **Cần Câu Dung Nham Nether** | +2 | 500 | [Xem công thức](/wiki/recipes/lava-fishing-rod/) | Thả phao thẳng xuống hồ Lava Nether |
| **Cần Câu Hải Thần Neptunium** | +4 | 1,200 | [Xem công thức](/wiki/recipes/neptunium-fishing-rod/) | Cần câu tối thượng, tỉ lệ cá/rương cực cao |

---

## 3. Danh Sách Đầy Đủ 28 Loài Cá Trip Monogatari

### Sông & Rừng (Nước Ngọt) — 4 Loài
- **Cá Hồi Nâu** (*Brown Trout*) — No 6 · Hiệu ứng: không
- **Cá Hồi Cầu Vồng** (*Rainbow Trout*) — No 7 · **Tốc Độ** (15s)
- **Cá Vược Miệng Nhỏ** (*Smallmouth Bass*) — No 6 · Hiệu ứng: không
- **Cá Trê Khổng Lồ** (*Catfish*) — No 8 · **Bão Hòa** (2s)

### Rừng Rậm & Đầm Lầy — 3 Loài
- **Cá Hải Tượng Long** (*Arapaima*) — No 9 · **Sức Mạnh** (20s)
- **Cá Hổ Piranha** (*Piranha*) — No 5 · **Đào Nhanh / Haste** (20s)
- **Cá Sấu Hỏa Tiễn** (*Gar*) — No 7 · Hiệu ứng: không

### Đại Dương & Biển Lạnh — 3 Loài
- **Cá Ngừ Đại Dương** (*Tuna*) — No 9 · **Vây Cá Heo** (20s)
- **Cá Bơn Đại Tây Dương** (*Atlantic Halibut*) — No 8 · **Thở Dưới Nước** (30s)
- **Cá Hồi Hồng Băng Giá** (*Pink Salmon*) — No 7 · **Hồi Máu** (8s)

### Biển Dung Nham Nether *(Cần Câu Dung Nham)* — 6 Loài
- **Cá Lửa Blaze** (*Blazefish*) — No 8 · **Kháng Lửa** (45s)
- **Cá Tuyết Nung Chảy** (*Searing Cod*) — No 7 · **Kháng Lửa** (20s)
- **Cá Phát Sáng Glowdine** (*Glowdine*) — No 7 · **Nhìn Đêm** (45s)
- **Cá Dung Nham Magma** (*Magmacubefish*) — No 8 · **Sức Mạnh** (30s)
- **Cá Hắc Diện Thạch** (*Obsidianfish*) — No 9 · **Kháng Cự / Resistance** (30s)
- **Cá Hút Linh Hồn** (*Soulsucker*) — No 8 · **Tốc Độ II** (30s)

### Hang Ngầm (Độ Sâu Y ≤ 48) — 3 Loài
- **Cá Mù Hang Sâu** (*Cave Blindfish*) — No 6 · **Nhìn Đêm** (20s)
- **Cá Chép Thạch Anh Tím** (*Amethyst Carp*) — No 7 · **May Mắn** (30s)
- **Lươn Sculk Thầm Lặng** (*Sculk Eel*) — No 8 · **Tốc Độ** (20s)

### Vùng Băng Giá — 3 Loài
- **Cá Tuyết Băng Giá** (*Frost Cod*) — No 7 · **Kháng Cự** (15s)
- **Cá Măng Sông Băng** (*Glacier Pike*) — No 8 · **Haste** (20s)
- **Cá Hồi Cực Quang** (*Aurora Char*) — No 8 · **Hồi Máu** (10s)

### Đêm Khuya Huyền Bí — 3 Loài
- **Cá Koi Ánh Trăng** (*Lunar Koi*) — No 7 · **Nhìn Đêm** (30s)
- **Cá Đuối Tinh Quang** (*Starlight Manta*) — No 8 · **Rơi Chậm** (20s)
- **Cá Đèn Lồng Nửa Đêm** (*Midnight Lanternfish*) — No 7 · **Thở Dưới Nước** (30s)

### Bão Sấm Sét & Vực Thẳm — 3 Loài
- **Cá Nhồng Sấm Sét** (*Thunder Barracuda*) — No 8 · **Tốc Độ II** (15s)
- **Cá Cờ Cuồng Phong** (*Tempest Marlin*) — No 9 · **Sức Mạnh** (20s)
- **Cá Quỷ Vực Thẳm** (*Abyssal Angler*) — No 9 · **Sức Mạnh Ống Dẫn Biển (Conduit Power)** (20s)

*(Ngoài ra tại **The End**, bạn vẫn câu được nguyên vẹn **12 loài Cá Hư Không Stellarity**.)*

---

## 4. Bộ Sưu Tập Ẩm Thực 40 Món (SOL: Carrot)
Hệ thống ẩm thực giờ là mục tiêu thư giãn **thuần túy thưởng EXP kỷ niệm** (**không còn cộng máu tối đa**): cứ mỗi **4 món mới** ăn được sẽ thưởng **+40 EXP**, hoàn thành **40/40 món** thưởng thêm **+200 EXP**.

- **24 Món Vanilla:** Táo, Khoai Tây Nướng, Súp Củ Dền, Bánh Mì, Cà Rốt, Quả Chorus, Thịt Bò Nướng, Thịt Gà Nướng, Cá Tuyết Nướng, Thịt Cừu Nướng, Thịt Heo Nướng, Thịt Thỏ Nướng, Cá Hồi Nướng, Bánh Quy, Tảo Bẹ Khô, Quả Mọng Phát Sáng, Táo Vàng, Cà Rốt Vàng, Chai Mật Ong, Lát Dưa Hấu, Súp Nấm, Bánh Bí Ngô, Súp Thỏ, Quả Mọng Ngọt.
- **16 Loài Cá Đặc Sản Đầu Tiên:** 4 cá nước ngọt + 3 cá rừng rậm/đầm lầy + 3 cá đại dương + 6 cá dung nham Nether (liệt kê ở mục 3 phía trên).
