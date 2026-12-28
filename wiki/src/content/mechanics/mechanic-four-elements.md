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
updatedAt: "2026-12-28"
---

## Dùng chiêu đầu tiên

Sau khi qua 5 chặng của một hệ, hãy liên kết Linh Hồn Nguyên Tố tại **Điện Tâm Linh**. Ba ô kỹ năng của hệ đó hiện trên thanh phía trên thanh vật phẩm. Bạn có thể giữ vũ khí trên tay.

| Muốn làm gì? | Phím mặc định |
|---|---|
| Chọn một trong ba ô | Giữ `Shift` và cuộn chuột |
| Dùng ô đang chọn | Vẫn giữ `Shift`, nhấn `F` |
| Đổi đồ giữa hai tay | Thả `Shift`, nhấn `F` |

**Thử với Phong.** Cuộn đến ô 2 khi đang giữ Shift, rồi nhấn F. Khi chiêu kích hoạt, ô 2 bắt đầu đếm ngược. Bạn vẫn cầm vật phẩm ban đầu.

## Vì sao chiêu chưa hoạt động?

- **Chưa thấy ba ô?** Xem tiến độ và liên kết bằng `/trigger tm_spirit`. Nếu đã liên kết, mở `/trigger tm_skill_cfg` và kiểm tra chế độ hiển thị.
- **Vừa bấm đã đổi tay?** Giữ Shift trước khi bấm F. Khi đi tới hoặc lùi, F vẫn đổi tay nếu bạn đứng thẳng.
- **Ô đã sẵn sàng mà vẫn không tung chiêu?** Đứng trên nền đặc khi dùng Hỏa 2 hoặc các chiêu Thổ. Với Thủy 1 và 3, thử đứng cạnh nguồn nước.
- **Vừa qua cổng?** Chờ thế giới tải xong rồi thử lại.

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
- Linh hồn được bảo vệ khi chết. Cách nhận lại các vật phẩm khác phụ thuộc vào cấu hình bia mộ của máy chủ.
- Nếu lỡ thất lạc trước khi liên kết, dùng nút **Khôi Phục Spirit Soul Bị Mất** trong `/trigger tm_spirit`.
