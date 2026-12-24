---
id: "block-waystone"
title: "Waystone (Khối Lodestone Dịch Chuyển)"
slug: "blocks/waystone"
type: "block"
description: "Đặt khối Lodestone và Chuột Phải để lưu tới 16 điểm dịch chuyển nhanh khắp thế giới. Hồi chiêu 45s và tự động kiểm tra an toàn điểm đích."
category:
  - "blocks"
tags:
  - "block"
  - "station"
  - "waystone"
origin: "trip-monogatari"
icon: "/assets/icons/waystone_lodestone.png"
pixelArt: true
blockId: "minecraft:lodestone"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-survival-waystones"
  - "guide-lo-trinh-tan-thu"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Cách Tạo & Sử Dụng Waystone
1. **Đặt khối:** Đặt một khối **Lodestone** tại căn cứ, làng hoặc bên ngoài cửa đấu trường Boss.
2. **Đăng ký điểm:** **Chuột Phải trực tiếp vào khối Lodestone** để tự động lưu tọa độ vào danh sách cá nhân (tối đa **16 điểm**).
3. **Dịch chuyển:** Đứng cách một Waystone đang hoạt động trong phạm vi **5.5 block**, Chuột Phải (hoặc gõ `/trigger tm_waystone`) và chọn điểm đến.

## Cơ Chế An Toàn
- **Hồi chiêu:** **45 giây**, chỉ bắt đầu tính khi bạn đã dịch chuyển thành công.
- **Bảo vệ chống kẹt:** Nếu khối Lodestone đích đã bị phá hủy, điểm đó sẽ tự động bị xóa khỏi danh sách và **không mất hồi chiêu**.
- Khi đạt đủ 16 điểm, bạn có thể dùng nút **Xóa Điểm Waystone Cuối** ngay trong bảng để thay bằng vị trí mới.
