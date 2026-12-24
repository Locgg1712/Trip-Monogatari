---
id: "mechanic-four-elements"
title: "Tứ Nguyên Tố V3.0 & Linh Giới"
slug: "mechanics/four-elements"
type: "mechanic"
description: "Hệ thống 4 Nguyên Tố (Hỏa, Thủy, Phong, Thổ) với 8 heroic multi-part rigs, 20 giai đoạn thử thách (A–E), 32 dialog phân nhánh và Zero-Shader Skill HUD."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "datapack"
origin: "trip-monogatari"
icon: "/assets/icons/spirit/spirit_soul_flame.png"
pixelArt: true
systemOwner: "datapack"
keyStats:
  - label: "Thử thách"
    value: "4×5 = 20 giai đoạn (A–E)"
  - label: "Dialogs"
    value: "32 phân nhánh"
  - label: "Skill HUD"
    value: "45 glyph bitmap Zero-Shader"
commands:
  - command: "/trigger tm_spirit"
    description: "Mở Nhật Ký Linh Giới (Spirit Realm)."
  - command: "/trigger tm_skill_cfg"
    description: "Mở Bảng Chỉnh Kỹ Năng (3 chế độ Cast + 3 kiểu HUD)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "biome-spirit-realm"
  - "mob-spirit-eternal-flame"
  - "mob-spirit-ignis-warden"
  - "mob-spirit-nymara"
  - "mob-spirit-tideborn-warden"
  - "mob-spirit-zephyra"
  - "mob-spirit-gale-sentinel"
  - "mob-spirit-terrava"
  - "mob-spirit-rootwarden"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Cách Sử Dụng Kỹ Năng Nguyên Tố (HUD Không Cần Ấn Hotbar)
Sau khi liên kết với Linh Hồn Nguyên Tố tại **Trái Tim Tinh Linh (Heart of Spirits)**, 3 kỹ năng sẽ hiển thị trực tiếp trên thanh HUD màn hình mà **không chiếm ô đồ**:
- **Nhấn đúp `Shift`** (trong 0.5 giây): thi triển **Ô 1**.
- **Giữ `A` + nhấn đúp `Shift`** *(hoặc `Shift + F + A`)*: thi triển **Ô 2**.
- **Giữ `D` + nhấn đúp `Shift`** *(hoặc `Shift + F + D`)*: thi triển **Ô 3**.
- Giữ phím nhấn cuối đối với các chiêu cần vận sức.
- Mở **`/trigger tm_skill_cfg`** để bấm dùng từng ô, bật/tắt Shift kép hoặc đổi kiểu hiển thị HUD.

## 4 Cặp Linh Thể & Hộ Vệ
Mỗi thánh địa tại **Linh Giới** đều có **sân hộ vệ cố định** nối cầu trực tiếp với đền (đi và về hai chiều qua nút hội thoại).

| Nguyên Tố | Linh Thể (0 combat) | Hộ Vệ (Trial) | Thánh Địa | Linh Hồn |
|---|---|---|---|---|
| **Hỏa (Fire)** | Eternal Flame | Ignis Warden | Verdant Ember Sanctum | Spirit Soul: Flame |
| **Thủy (Water)** | Nymara | Tideborn Warden | Moonwell Sanctuary | Spirit Soul: Tide |
| **Phong (Air)** | Zephyra | Gale Sentinel | Skyborne Monastery | Spirit Soul: Gale |
| **Thổ (Earth)** | Terrava | Rootwarden | Rootbound Citadel | Spirit Soul: Stone |

## 4 Sự Kiện Thiên Văn
- `Solar Eclipse` · `Full Moon` · `Lunar Eclipse` · `Sozin's Comet`

## Bảo Vệ Linh Hồn Nguyên Tố
Linh Hồn Nguyên Tố (**Spirit Soul**) được bảo vệ an toàn trước khi chết (tương thích bia mộ `GravesX`), không thể vô tình vứt ra ngoài, bị cháy hay đem trao đổi với dân làng. Quá trình liên kết chỉ tiêu hao Linh Hồn sau khi hồ sơ của bạn đã được cập nhật thành công.
