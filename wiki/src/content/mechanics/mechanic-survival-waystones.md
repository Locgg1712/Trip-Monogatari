---
id: "mechanic-survival-waystones"
title: "Sinh Tồn, Waystones & Hành Trình 92 Thành Tựu"
slug: "mechanics/survival-waystones"
type: "mechanic"
description: "Cơ chế Khát Nước, Nhiệt Độ môi trường, mạng lưới 16 điểm dịch chuyển Waystones trên khối Lodestone, Chủng Tộc, Mộ Phần và 10 Chương Thành Tựu."
category:
  - "mechanics"
  - "getting-started"
tags:
  - "survival"
  - "thirst"
  - "temperature"
  - "waystones"
  - "advancements"
origin: "trip-monogatari"
icon: "/assets/icons/waystone_lodestone.png"
pixelArt: true
keyStats:
  - label: "Thanh Khát Nước"
    value: "20 / 20 (uống +8 · trái cây +2)"
  - label: "Mạng Lưới Waystones"
    value: "Tối đa 16 điểm · Hồi chiêu 45s"
  - label: "Hệ Thống Thành Tựu"
    value: "92 mốc · 10 Chương · 4 Nhánh"
  - label: "Bảo Vệ Đồ Khi Chết"
    value: "Tự động tạo Mộ Phần (GravesX)"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "block-waystone"
  - "guide-lo-trinh-tan-thu"
  - "mechanic-fishing-v2-sol"
  - "mechanic-5-classes"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## 1. Khát Nước & Nhiệt Độ Cơ Thể
Trip Monogatari tích hợp cơ chế sinh tồn nhẹ nhàng để chuyến thám hiểm các quần xã Terralith và Incendium sống động hơn mà không gây ức chế:

### Thanh Khát Nước (Thirst)
- **Tối đa:** **20 / 20** (tự động hồi đầy khi vừa vào thế giới hoặc hồi sinh sau khi tử vong).
- **Cách hồi nước:**
  - Uống **Chai Nước / Thuốc**: **+8** điểm khát.
  - Ăn **trái cây mọng nước**: **+2** điểm khát.
- **Tốc độ tiêu hao:** Giảm **1 điểm mỗi ~44 giây** trong điều kiện thường; **tăng gấp đôi (2 điểm mỗi ~44 giây)** khi môi trường nóng từ **38°C trở lên**.
- **Hình phạt khi cạn:** Nếu Khát giảm xuống **≤ 3**, nhân vật bị hiệu ứng **Chậm Chạp (Slowness)**.

### Nhiệt Độ Môi Trường (°C)
| Khu Vực / Điều Kiện | Nhiệt Độ Cơ Bản |
|---|---:|
| Overworld ôn hòa | **22°C** |
| Quần xã ấm | **30°C** |
| Quần xã nóng (Sa mạc, vùng lửa) | **40°C** |
| Quần xã mát | **10°C** |
| Quần xã lạnh (Băng tuyết, núi cao) | **-10°C** |
| Nether | **48°C** |
| The End | **2°C** |
| Ngâm mình dưới nước | **-8°C** |
| Đứng dưới trời mưa | **-4°C** |

- **Lưu ý vùng băng giá:** Nếu nhiệt độ cơ thể xuống **≤ -8°C**, bạn sẽ bị **Chậm Chạp** và nhận **1 sát thương lạnh mỗi 4 giây**. Hãy mang nguồn sưởi, tránh ngâm nước lâu ở vùng tuyết và chuẩn bị nước uống khi đi sa mạc hoặc Nether!

---

## 2. Waystones — Mạng Lưới 16 Điểm Dịch Chuyển Nhanh
Waystones trong Trip Monogatari gắn trực tiếp vào khối **Lodestone** đặt trong thế giới thực — không cần vật phẩm dịch chuyển cầm tay từ xa:
1. **Tạo Waystone:** Đặt một khối **Lodestone** tại căn cứ hoặc cửa đấu trường Boss.
2. **Đăng ký điểm đến:** **Chuột phải trực tiếp vào khối Lodestone** — hệ thống tự động lưu vị trí đó vào danh sách (tối đa **16 điểm** cá nhân, tự lọc trùng).
3. **Dịch chuyển:** Đứng gần một Lodestone đang hoạt động (trong phạm vi **5.5 block**), mở bảng Waystones (chuột phải Lodestone hoặc gõ `/trigger tm_waystone`) và chọn điểm đến.
4. **Quy tắc an toàn:**
   - **Hồi chiêu:** **45 giây** (chỉ tính khi bạn đáp xuống thành công).
   - **Tự kiểm tra đích:** Nếu khối Lodestone ở đích đã bị phá hủy, điểm đó tự động hủy và **không mất hồi chiêu**.
   - Có nút **Xóa Điểm Waystone Cuối** ngay trong menu khi bạn đã đủ 16 điểm và muốn thay vị trí mới.

---

## 3. Chủng Tộc, NPC & Tiện Ích Sinh Tồn
- **Chủng Tộc & Nguyên Tố Độc Lập:** Bạn có thể xem hồ sơ nhân vật qua `/trigger tm_dialog` hoặc Sổ Tay để phối hợp tự do giữa **Chức Nghiệp (5 phái)**, **Nguyên Tố Linh Giới (4 hệ)** và **Trang Bị Curios (6 ô)** — không khóa chéo nhau.
- **Chặt Cây & Rụng Lá Nhanh:** Khi dùng **Rìu** chặt cây, lá cây xung quanh tự động rụng nhanh để tiết kiệm thời gian dọn rừng.
- **Mộ Phần Khi Tử Vong (GravesX):** Khi ngã xuống trước Boss hoặc tai nạn thám hiểm, toàn bộ vật phẩm được cất giữ an toàn tại **bia mộ ngay nơi bạn chết** — quay lại nhặt đồ thay vì lo bị rơi mất sau 5 phút.
- **36 Công Thức Tự Động Mở Khóa:** Mọi người chơi khi vào thế giới đều được mở khóa sẵn toàn bộ 36 công thức chế tạo của Trip Monogatari trong nút **Sách Công Thức (màu xanh lá)** ở Bàn Chế Tạo 3×3.

---

## 4. Hành Trình 92 Thành Tựu & 4 Nhánh Trải Nghiệm
Hệ thống tiến trình gồm **92 mốc thành tựu chia theo 10 chương**, đi theo **4 nhánh song song không ép buộc lẫn nhau**:
- **Chiến Đấu (Combat):** 20 Boss 3D, Thần Binh V2, trang bị WHQ V2 và hệ thống Chức Nghiệp.
- **Thư Giãn (Lifestyle):** Câu cá V2 (28 loài đặc sản + 12 cá Hư Không The End), sưu tầm ẩm thực **40 món** và giao dịch Làng Ếch Ribbits.
- **Thám Hiểm (Exploration):** Quần xã Terralith, Incendium, 16 Mắt Ender mở Cổng The End và khám phá **Linh Giới (Spirit Realm)**.
- **Thử Thách & Sưu Tập:** Hoàn thành 20 giai đoạn thử thách tại 4 Điện Hộ Vệ và thu thập đủ 16 Cổ Vật + 6 Di Vật Curios.
