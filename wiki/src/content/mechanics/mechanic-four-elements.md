---
id: "mechanic-four-elements"
title: "Tứ Nguyên Tố V3.0 & Linh Giới"
slug: "mechanics/four-elements"
type: "mechanic"
description: "Cẩm nang đầy đủ 4 Nguyên Tố (Hỏa, Thủy, Phong, Thổ), 12 kỹ năng Ngự Thuật, 20 giai đoạn thử thách tại 4 Điện Hộ Vệ và 4 Sự Kiện Thiên Văn."
category:
  - "mechanics"
  - "combat"
tags:
  - "four-elements"
  - "spirit-realm"
  - "bending"
origin: "trip-monogatari"
icon: "/assets/icons/spirit/spirit_soul_flame.png"
pixelArt: true
keyStats:
  - label: "Kỹ năng Ngự Thuật"
    value: "4 hệ × 3 chiêu = 12 kỹ năng"
  - label: "Thử thách Hộ Vệ"
    value: "4 × 5 = 20 giai đoạn"
  - label: "Sự Kiện Thiên Văn"
    value: "4 sự kiện (tăng / giảm uy lực)"
commands:
  - command: "/trigger tm_spirit"
    description: "Mở Nhật Ký Linh Giới, xem tiến độ và khôi phục Spirit Soul."
  - command: "/trigger tm_skill_cfg"
    description: "Chỉnh chế độ thi triển kỹ năng và giao diện HUD."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "biome-spirit-realm"
  - "structure-spirit-realm-sanctums"
  - "spirit-fragments"
  - "mob-spirit-eternal-flame"
  - "mob-spirit-ignis-warden"
  - "mob-spirit-nymara"
  - "mob-spirit-tideborn-warden"
  - "mob-spirit-zephyra"
  - "mob-spirit-gale-sentinel"
  - "mob-spirit-terrava"
  - "mob-spirit-rootwarden"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Cách Thi Triển Kỹ Năng (Phím Nhanh Vanilla — Không Chiếm Ô Đồ)
Sau khi hoàn thành thử thách và liên kết với **1 Linh Hồn Nguyên Tố** duy nhất tại **Điện Tâm Linh (Heart of Spirits)**, 3 kỹ năng sẽ hiển thị trực tiếp trên thanh giao diện màn hình và dùng ngay bằng phím nhanh của Minecraft:
- **`F` (đổi tay):** Thi triển **Ô 1**.
- **`Shift + F`:** Thi triển **Ô 2**.
- **`S + F`:** Thi triển **Ô 3**.
- **`G` (*Quick Actions*):** Mở nhanh bảng kỹ năng & tùy chỉnh *(có thể đổi sang phím **`R`** trong Cài đặt → Điều khiển → Quick Actions)*.
- **Tùy chọn đổi tay phụ:** Nếu muốn giữ phím **`F`** thường để đổi đồ sang tay phụ, bấm **Dùng F đổi tay phụ** trong bảng `G` (khi đó dùng `Shift + F` · `Shift + A + F` · `Shift + D + F` · `S + F`).
- Vẫn hỗ trợ dự phòng **Shift kép** (`Shift ×2`, `A + Shift ×2`, `D + Shift ×2`).
- Mở **`/trigger tm_skill_cfg`** (hoặc bấm `G`) bất kỳ lúc nào để tùy chỉnh HUD hoặc bấm dùng trực tiếp từng ô.

---

## 12 Kỹ Năng Ngự Thuật (4 Hệ × 3 Chiêu)

### Hỏa (Eternal Flame — *Spirit Soul: Flame*)
| Ô | Tên Kỹ Năng | Hồi Chiêu | Cách Dùng & Hiệu Ứng |
|---:|---|---:|---|
| 1 | **Hỏa Ấn I — Fire Blast** | **6s** | Phóng cầu lửa nhanh về hướng nhìn (không cháy lan, sát thương lên Boss ×0.50). |
| 2 | **Hỏa Ấn II — Flame Wave** | **14s** | Đứng trên mặt đất: quét quạt lửa tầm **6 block** (1 hit mỗi mục tiêu, bị tường chặn). |
| 3 | **Hỏa Ấn III — Dragon's Breath** | **22s** | Ngồi + đứng yên tụ lực **1 giây**, phun tia lửa rồng tầm **10 block** (di chuyển sẽ hủy tụ lực). |

### Thủy (Nymara — *Spirit Soul: Tide*)
| Ô | Tên Kỹ Năng | Hồi Chiêu | Cách Dùng & Hiệu Ứng |
|---:|---|---:|---|
| 1 | **Thủy Ấn I — Water Whip** | **10s** | Đứng gần nguồn nước (**6 block**): quất roi nước **8 block** làm chậm kẻ địch (đứng chỗ khô không mất hồi chiêu). |
| 2 | **Thủy Ấn II — Water Shield** | **20s** | Tạo vòng nước phòng thủ trong **5s** giảm sát thương và chặn đạn (giữ Shift tăng khả năng thủ; luôn dùng được ngay cả khi Nguyệt Thực). |
| 3 | **Thủy Ấn III — Tidal Push** | **18s** | Đứng gần nguồn nước (**6 block**): đẩy sóng thủy triều hất lùi kẻ địch (Boss kháng đẩy lùi). |

### Phong (Zephyra — *Spirit Soul: Gale*)
| Ô | Tên Kỹ Năng | Hồi Chiêu | Cách Dùng & Hiệu Ứng |
|---:|---|---:|---|
| 1 | **Phong Ấn I — Air Shield** | **18s** | Ngồi + đứng yên tạo màn gió phòng thủ tại chỗ trong **4s** (rời vị trí sẽ tắt ngay). |
| 2 | **Phong Ấn II — Gale Dash** | **12s** | Lướt gió nhanh tối đa **7 block** về hướng nhìn (tự dừng an toàn trước tường đặc). |
| 3 | **Phong Ấn III — Repelling Gust** | **14s** | Đẩy luồng gió hất lùi mục tiêu gần trong **6 block** (giảm đẩy lùi lên Boss/người chơi). |

### Thổ (Terrava — *Spirit Soul: Stone*)
| Ô | Tên Kỹ Năng | Hồi Chiêu | Cách Dùng & Hiệu Ứng |
|---:|---|---:|---|
| 1 | **Thổ Ấn I — Stone Wall** | **20s** | Đứng trên nền đất: dựng tường đá chắn tạm trong **5s** (chỉ đặt ở ô trống an toàn và tự khôi phục 100%). |
| 2 | **Thổ Ấn II — Seismic Stomp** | **16s** | Ngồi trên nền đất: dậm đất dựng **4 gai đá tuần tự** (tự khôi phục mặt đất 100%). |
| 3 | **Thổ Ấn III — Boulder Shot** | **10s** | Đứng trên nền đất: phóng khối đá tầm **18 block** (không phá hủy block thế giới). |

---

## 20 Giai Đoạn Thử Thách Tại 4 Điện Hộ Vệ
Mỗi Thử Thách có **5 giai đoạn công bằng**, **không mất đồ**, **không yêu cầu Elytra hay đào phá block** và **tự động lưu Checkpoint sau từng giai đoạn**:

| Hệ | Linh Thể & Hộ Vệ | 5 Giai Đoạn Thử Thách |
|---|---|---|
| **Hỏa** | Eternal Flame · *Ignis Warden* | 1. Walk Through Ash → 2. The Fading Flame → 3. The Three Hearths → 4. Controlled Inferno → 5. The Final Ember |
| **Thủy** | Nymara · *Tideborn Warden* | 1. Changing Currents → 2. The Four Reflections → 3. The Sinking Archive → 4. The Balanced Flow → 5. Still Water |
| **Phong** | Zephyra · *Gale Sentinel* | 1. Listen to the Wind → 2. The Unseen Path → 3. The Three Horizons → 4. Choose Your Route → 5. The Open Sky |
| **Thổ** | Terrava · *Rootwarden* | 1. Read the Foundation → 2. Restore the Roots → 3. Weight of the Stone → 4. The Living Foundation → 5. What You Leave Behind |

*(Hoàn thành xong 5 giai đoạn ở Hộ Vệ, quay lại gặp **Linh Thể** tương ứng để nhận **Spirit Soul**, rồi mang đến **Heart of Spirits** làm lễ liên kết!)*

---

## 4 Sự Kiện Thiên Văn
| Sự Kiện | Thời Lượng | Tác Động Lên Nguyên Tố |
|---|---:|---|
| **Nhật Thực** (*Solar Eclipse*) | **3 phút** | **Hỏa Thuật** tạm thời bị phong ấn toàn bộ. |
| **Trăng Tròn** (*Full Moon*) | **5 phút** | Tự kích hoạt vào đêm trăng tròn tự nhiên — **Thủy Thuật** được tăng tầm và uy lực. |
| **Nguyệt Thực** (*Lunar Eclipse*) | **3 phút** | **Thủy Thuật** suy yếu và tạm khóa *Tidal Push* (vẫn giữ *Water Shield* để phòng thủ). |
| **Sao Chổi Sozin** (*Sozin's Comet*) | **4 phút** | **Hỏa Thuật** được cường hóa mạnh mẽ về cả tầm đánh lẫn sát thương. |

## Bảo Vệ Spirit Soul
- **Spirit Soul** được bảo vệ an toàn khi tử vong (tương thích bia mộ GravesX), không thể vứt bỏ nhầm, không cháy trong dung nham và không trao đổi với dân làng.
- Nếu lỡ thất lạc trước khi liên kết, dùng nút **Khôi Phục Spirit Soul Bị Mất** trong `/trigger tm_spirit`.
