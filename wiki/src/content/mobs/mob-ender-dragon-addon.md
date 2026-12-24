---
id: "mob-ender-dragon-addon"
title: "Rồng Ender (Stellarity + True Ending)"
slug: "mobs/ender-dragon-addon"
type: "mob"
description: "Trận chiến Rồng Ender kết hợp nội dung gốc Stellarity (giữ nguyên máu, phần thưởng và Dragonblade) cùng 5 chiêu thức True Ending kịch tính."
category:
  - "entities"
  - "mobs"
tags:
  - "mob"
  - "hostile"
  - "the-end"
origin: "stellarity"
icon: "/assets/media/stellarity_dragon.jpg"
image: "/assets/media/stellarity_dragon.jpg"
pixelArt: false
entityId: "minecraft:ender_dragon"
hostility: "hostile"
spawnLocations:
  - "The End (Stellarity)"
abilities:
  - "Tia Hư Không (Ender Laser Sweep): báo trước 1.5s bằng đường tím → bắn tia dài 40 block gây 8 sát thương phép (hồi chiêu 15s)."
  - "Loạt Cầu Lửa Hư Không (Chainfire Volley): bắn 3 cầu lửa nối tiếp nhau nhắm vào người chơi (hồi chiêu 14s)."
  - "Sóng Xung Kích Hư Không (End Shockwave): vòng sóng lan rộng 14 block gây 7 sát thương phép (hồi chiêu 15s)."
  - "Liên Hoàn Sóng Cánh (Dive Swoop Burst): 3 đợt sóng bổ nhào liên tiếp trừng phạt người đứng yên bắn cung (6 ST mỗi đợt, hồi chiêu 16s)."
  - "Bóng Ma Hộ Vệ Pha Lê (Guard Phantoms): triệu hồi 2 Bóng Ma 24 HP bảo vệ các Trụ End khi trụ còn tồn tại (tối đa 4 con, hồi chiêu 13s)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "biome-stellarity-end"
  - "block-end-portal-frame"
  - "mechanic-16-ender-eyes"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Diễn Biến Trận Đánh (5 Chiêu True Ending)
Rồng Ender giữ nguyên **toàn bộ lượng máu, bảng phần thưởng, thanh kiếm Dragonblade và thành tựu của Stellarity**, đồng thời luân phiên tung thêm **5 chiêu đặc biệt** (hồi chiêu chung **12–16 giây**):

| Chiêu Thức | Tín Hiệu & Tác Động | Cách Né & Khắc Chế |
|---|---|---|
| **Tia Hư Không** | Thanh báo **1.5s** kèm đường tím thẳng → bắn tia **40 block** gây **8 sát thương phép** (không phá block). | Bước vuông góc rời khỏi đường ngắm tím ngay khi thấy thông báo. |
| **Loạt Cầu Lửa (×3)** | Tiếng gầm báo hiệu → phóng **3 cầu lửa rồng** nối tiếp nhắm vào người chơi gần nhất. | Chạy vòng liên tục thay vì đứng yên; tránh đứng gần vùng tím sau va chạm. |
| **Sóng Xung Kích** | Vòng sóng tím–trắng lan từ bán kính **8 → 14 block**, gây **7 sát thương phép** kèm rung chấn nhẹ. | Lùi nhanh ra ngoài bán kính **14 block** ngay khi cảnh báo xuất hiện. |
| **Liên Hoàn Sóng Cánh (×3)** | **3 đợt bổ nhào** cách nhau **0.7s**, gây **6 sát thương hơi thở rồng** trong tầm **4.2 block**. | Không đứng cố định bắn cung — di chuyển ngang sau mỗi đợt! |
| **Bóng Ma Hộ Vệ Pha Lê** | Triệu hồi **2 Bóng Ma (24 HP)** bảo vệ trụ nếu trên sân vẫn còn Trụ End (tối đa **4 con** cùng lúc). | Phá hết các **Trụ End** sớm để tắt chiêu triệu hồi Bóng Ma (khi hết trụ rồng tự chuyển sang chiêu khác). |

## Chuẩn Bị Khuyên Dùng
- **Giáp cuối game** (WHQ V2 / Netherite), **Thuốc Rơi Chậm**, **Táo Vàng**, [Bùa Hộ Mệnh Hư Không](/wiki/recipes/totem-of-void/).
- **Cung / Nỏ** có phù phép **Xạ Thủ Chuẩn Xác** hoặc **Tiễn Vọng Âm** để hạ trụ End và Bóng Ma nhanh chóng.
