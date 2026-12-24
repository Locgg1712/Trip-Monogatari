---
id: "technical-bang-lenh"
title: "Bảng Lệnh & Tương Tác Tham Chiếu"
slug: "technical/bang-lenh-tham-chieu"
type: "guide"
description: "Toàn bộ lệnh ngắn, trigger và tương tác vật lý trên máy chủ Trip Monogatari 26.3."
category:
  - "technical"
  - "getting-started"
tags:
  - "commands"
  - "reference"
origin: "trip-monogatari"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "guide-lo-trinh-tan-thu"
  - "mechanic-four-elements"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Lệnh Người Chơi & Tương Tác Vật Lý
| Lệnh / Tương tác | Chức năng |
|---|---|
| `/menu` (`/trip`, `/tm`) | Mở Sổ Tay Hub 26.3 & Bảng Điều Khiển RPG |
| `/trigger tm_dialog` | Mở nhanh menu chọn tộc, cây nghề & HUD bằng chat (tiện cho nhân vật cũ) |
| `/char` (`/nhanvat`) | Mở Hồ Sơ **5 Chức Nghiệp Độc Lập** & Linh Giới |
| `/quest` (`/nhiemvu`) | Mở Sổ Nhiệm Vụ & tiến trình Thành Tựu (hoặc phím `L`) |
| `/trigger tm_spirit` | Mở Nhật Ký Linh Giới (Spirit Realm) |
| `/trigger tm_skill_cfg` | Bảng Chỉnh Kỹ Năng (3 chế độ Cast + 3 kiểu Skill HUD) |
| `Shift kép` *(hoặc + `A` / `D`)* | Thi triển nhanh kỹ năng nguyên tố ô 1 / 2 / 3 (không cần ấn hotbar) |
| `/trigger tm_titles` | Bật/tắt tên vùng đất Traveler's Titles |
| `/graves` (`/trip grave`) | Mở GUI Bia Mộ 3D GravesX |
| `Lodestone` (Chuột Phải) | Đăng ký & dịch chuyển Waystone (tối đa 16 điểm, CD 45s) |
| `Ba Lô` (Chuột Phải / Shift+CP) | Mở kho `9 → 180 ô` / nâng bậc & đổi skin 3D |
| `Hộp Cổ Vật` (Chuột Phải) | Mở GUI kéo-thả 6 ô Curios |
| `[item]` / `[inv]` | Khoe đồ trong khung chat (InteractiveChat) |

## Lệnh QA / Admin
| Lệnh | Chức năng |
|---|---|
| `/tmtest` | Dịch tới Đền thật, spawn nhanh, xem VFX & dọn dẹp 20 Boss |
| `/trip admin spirit <player> <VAL>` | Quản trị đặt lại / điều chỉnh Linh Hồn Nguyên Tố (có lưu nhật ký) |
