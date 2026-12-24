---
id: "mechanic-5-classes"
title: "5 Chức Nghiệp Độc Lập & 60 Nút Kỹ Năng"
slug: "mechanics/5-classes"
type: "mechanic"
description: "Cẩm nang chi tiết 5 Chức Nghiệp (Kiếm Sĩ, Pháp Sư, Cung Thủ, Hộ Vệ, Thích Khách) với trọn bộ 60 nút kỹ năng qua 4 bậc và 15 chuyên tinh."
category:
  - "mechanics"
  - "combat"
tags:
  - "classes"
  - "skill-tree"
  - "combat"
origin: "trip-monogatari"
icon: "/assets/icons/class_codex.png"
pixelArt: true
keyStats:
  - label: "Số Chức Nghiệp"
    value: "5 phái (độc lập với Nguyên Tố)"
  - label: "Tổng Số Nút"
    value: "60 nút (15 chuyên tinh Bậc 4)"
  - label: "Điểm Kỹ Năng (SP)"
    value: "Tối đa 15 điểm (tẩy điểm miễn phí)"
commands:
  - command: "/trigger tm_class"
    description: "Mở Sổ Chức Nghiệp & cây kỹ năng của phái hiện tại."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-four-elements"
  - "mechanic-26-enchants"
  - "recipe-class-codex"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Quy Tắc Hoạt Động
- Chế tạo [Sổ Chức Nghiệp](/wiki/recipes/class-codex/) hoặc gõ `/trigger tm_class` để chọn **1 trong 5 Chức Nghiệp** (hoàn toàn **độc lập** với Nguyên Tố Linh Giới và Trang Bị Curios).
- Hạ Boss và đạt các mốc tiến trình lớn để nhận **Điểm Kỹ Năng (SP)** — tối đa **15 điểm**.
- Mỗi phái có **3 nhánh**, mỗi nhánh gồm **4 bậc**: T1 (**1đ**) → T2 (**2đ**) → T3 (**3đ**) → Chuyên Tinh T4 (**3đ**).
- Bạn chỉ chọn được **1 Chuyên Tinh T4** cùng lúc (tiêu 9đ vào 1 nhánh, còn lại **6đ** tự do phối nhánh phụ!).
- Có nút **Tẩy Điểm & Đổi Chức Nghiệp** ngay trong sổ để hoàn lại toàn bộ SP bất kỳ lúc nào.

---

## 1. ⚔ Kiếm Sĩ (*Warrior*)
Bậc thầy cận chiến: tăng nhịp chém, sức bền Bất Khuất và phá giáp dứt điểm.

| Nhánh | T1 (1đ) | T2 (2đ) | T3 (3đ) | Chuyên Tinh T4 (3đ) |
|---|---|---|---|---|
| **Kiếm Đạo** | **Nhịp Kiếm Khởi Đầu**: +4% Tốc đánh | **Quét Kiếm Lưu Chuyển**: +5% Tốc đánh & +12% ST quét kiếm | **Kiếm Tâm Tối Thượng**: +5% ST cận chiến & +0.35 tầm đánh | **Lưỡi Cung Trăng**: +10% hệ số ST quét |
| **Bất Khuất** | **Thể Phách Chiến Binh**: +2 Máu tối đa | **Ý Chí Thép**: +1.5 Giáp & +10% Kháng đẩy lùi | **Bất Khuất Phản Sinh**: +2 Máu; máu thấp nhận Hồi Máu I (3s, CD 12s) | **Trụ Vững**: +8% Kháng đẩy lùi |
| **Phá Giáp** | **Lưỡi Kiếm Sắc Bén**: +4% Sát thương | **Xung Kích Phá Thế**: +5% Tốc chạy & +10% Kháng đẩy lùi | **Nhát Chém Kết Liễu**: +6% ST & +12% ST quét | **Đột Kích**: +3% Tốc chạy |

## 2. ✦ Pháp Sư (*Mage*)
Tinh thông Cộng Hưởng giảm hồi chiêu, Kết Giới Hộ Mệnh và tia phép Tinh Tú.

| Nhánh | T1 (1đ) | T2 (2đ) | T3 (3đ) | Chuyên Tinh T4 (3đ) |
|---|---|---|---|---|
| **Cộng Hưởng** | **Mạch Năng Lượng**: +0.30 Tầm tương tác | **Dòng Chảy Tập Trung**: +5% Tốc chạy & +1.0 May mắn | **Cộng Hưởng Tinh Thuần**: +6% Tốc đánh & hồi chiêu Nguyên Tố nhanh hơn | **Mạch Năng Lượng (T4)**: +2 Máu |
| **Hộ Mệnh** | **Áo Choàng Ma Pháp**: +1.5 Giáp | **Kháng Chấn Khí Quyển**: +1.5 Độ cứng giáp & +15% Kháng nổ | **Kết Giới Hộ Mệnh**: +2 Máu; mỗi 20s tạo Khiên Hấp Thụ I (6s) | **Khiên Tinh Tú**: +8% Kháng đẩy lùi |
| **Tinh Tú** | **Tia Sáng Tinh Tú**: +4% Sát thương | **Vùng Cộng Hưởng Rộng**: +0.20 Tầm tương tác & +1.0 May mắn | **Tinh Cầu Phá Hủy**: +6% ST; đòn đánh nổ tia sao 2 ST phép (CD 4s) | **Tinh Vân**: +3% Tốc chạy |

## 3. 🏹 Cung Thủ (*Ranger*)
Chuẩn xác Bách Phát, cơ động Du Kích thả diều và trực giác Thợ Săn kho báu.

| Nhánh | T1 (1đ) | T2 (2đ) | T3 (3đ) | Chuyên Tinh T4 (3đ) |
|---|---|---|---|---|
| **Bách Phát** | **Tầm Nhìn Ưng Nhãn**: +4% Sát thương | **Dây Cung Căng Nhanh**: +5% Tốc đánh & +0.25 Tầm tương tác | **Mũi Tên Xuyên Tâm**: +6% ST & +1.0 May mắn | **Giữ Tầm**: +3% Tốc chạy |
| **Du Kích** | **Bước Chân Rừng Xanh**: +4% Tốc chạy | **Nhảy Vượt Địa Hình**: +0.5 Bước cao & +2.0 rơi an toàn | **Thân Pháp Du Kích**: +6% Tốc chạy & +15% hiệu suất địa hình | **Lách Rừng**: +8% Tốc chạy khi ngồi |
| **Thợ Săn** | **Khứu Giác Kho Báu**: +1.0 May mắn | **Bản Năng Sinh Tồn**: +2 Máu & +15% tốc khi ngồi | **Chúa Tể Săn Bắn**: +2.0 May mắn & +4% Sát thương | **Băng Đèo**: +1 khối rơi an toàn |

## 4. 🛡 Hộ Vệ (*Paladin*)
Bức tường Thánh Thuẫn, hào quang Hộ Vệ giải hiệu ứng cho tổ đội và phản chấn Trừng Phạt.

| Nhánh | T1 (1đ) | T2 (2đ) | T3 (3đ) | Chuyên Tinh T4 (3đ) |
|---|---|---|---|---|
| **Thánh Thuẫn** | **Giáp Thánh Khởi Nguyên**: +1.5 Giáp | **Bức Tường Không Lùi**: +1.5 Độ cứng giáp & +15% Kháng đẩy lùi | **Thánh Thuẫn Bất Hoại**: +2.5 Giáp & +2 Máu tối đa | **Tường Thành**: +10% Kháng đẩy lùi do nổ |
| **Hộ Vệ** | **Trái Tim Hộ Vệ**: +2 Máu tối đa | **Hào Quang Cổ Vũ**: Mỗi 6s ban Hồi Máu I (3s) cho đồng đội trong 8b | **Thánh Quang Thanh Tẩy**: +1.5 Độ cứng giáp; mỗi 8s xóa Độc/Suy Yếu/Chậm quanh 8b | **Dẫn Quân**: +3% Tốc chạy |
| **Trừng Phạt** | **Chùy Thánh Trừng Phạt**: +4% Sát thương | **Thân Xác Chống Nổ**: +10% Kháng đẩy lùi & +20% Kháng hất nổ | **Phán Quyết Phản Chấn**: +2 Máu; bị đánh phát xung 2 ST phép 4b (CD 5s) | **Phản Kích**: +4% Tốc đánh |

## 5. 🗡 Thích Khách (*Assassin*)
Tốc độ Ẩn Ảnh, nhát chém khai cuộc Chí Mạng và thân pháp Độc Ảnh né tránh linh hoạt.

| Nhánh | T1 (1đ) | T2 (2đ) | T3 (3đ) | Chuyên Tinh T4 (3đ) |
|---|---|---|---|---|
| **Ẩn Ảnh** | **Bộ Pháp Ẩn Thân**: +4% Tốc chạy & +15% tốc khi ngồi | **Rơi Như Bóng Đêm**: +2.5 rơi an toàn & -15% ST rơi | **Hòa Vào Bóng Tối**: +6% Tốc chạy & +10% tốc khi ngồi | **Vượt Mái**: +0.25 khối bước cao |
| **Chí Mạng** | **Đòn Rạch Chớp Nhoáng**: +5% Tốc đánh | **Mũi Dao Chí Tử**: +5% ST & +5% Tốc đánh | **Ám Sát Khai Cuộc**: +6% ST; ra đòn nhận Tốc Độ I (2s) & +2 ST phụ (CD 4s) | **Áp Sát**: +3% Tốc chạy |
| **Độc Ảnh** | **Phản Xạ Nhạy Bén**: +1.0 Giáp & +0.25 tầm đánh | **Độc Dược Linh Hoạt**: +1.5 May mắn; đòn đánh gây Độc I (3s, CD 6s) | **Thân Ảnh Khó Lường**: +2 Máu, +4% Tốc đánh & +0.5 bước cao | **Thoát Hiểm**: +1 khối rơi an toàn |
