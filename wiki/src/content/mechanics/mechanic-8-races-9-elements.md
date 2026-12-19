---
id: "mechanic-8-races-9-elements"
title: "8 Tộc & 9 Nguyên Tố (72 Kết Hợp)"
slug: "mechanics/8-races-9-elements"
type: "mechanic"
description: "Chọn 1 trong 8 Chủng Tộc ngay từ đầu qua /trip character và thức tỉnh 1 trong 9 Nguyên Tố (rút 3 chọn 1 khóa vĩnh viễn)."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "hybrid"
origin: "trip-monogatari"
icon: "/assets/mc/amethyst_shard.png"
pixelArt: true
systemOwner: "hybrid"
keyStats:
  - label: "Tổ hợp"
    value: "8 × 9 = 72"
  - label: "Boss multiplier"
    value: "×0.50 DMG & CC"
  - label: "Đổi Tộc/Hệ"
    value: "Chỉ Admin"
commands:
  - command: "/trip character (hoặc /char)"
    description: "Mở Hồ Sơ Nhân Vật để chọn Tộc và rút ứng viên Nguyên Tố."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-four-elements"
  - "mechanic-5-classes"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## 8 Chủng Tộc (Đã Tách Trùng Lặp)
| Tộc | Nội tại chính | Tiện ích |
|---|---|---|
| **Tiên Tộc (Elf)** | -20% sát thương rơi | +0.5 `STEP_HEIGHT` |
| **Người Lùn (Dwarf)** | -15% sát thương nổ | +10% tốc đào |
| **Nhân Tộc (Human)** | -15% hồi chiêu kỹ năng (sàn 8s) | +15% EXP nhiệm vụ Trip |
| **Ác Quỷ (Demon)** | -25% thời gian cháy | Kháng kiệt sức nhiệt Nether |
| **Thiên Tộc (Celestial)** | -15% Wither | -20% Darkness/Blindness/Poison |
| **Hải Tộc (Merfolk)** | +20% tốc bơi | +15% oxy dưới nước (345 ticks) |
| **Long Duệ (Dragonkin)** | -15% sát thương lửa | -10% sát thương dung nham |
| **Thú Nhân (Beastkin)** | +12% sát thương mở màn (>80% HP quái thường) | +10% tốc chạy khi không mặc giáp Vanilla |

## Lưu Ý Quan Trọng
- Thức tỉnh rút **3 ứng viên ngẫu nhiên → chọn 1** (lưu bền vững trong `element_candidates`, thoát ra vào lại không bị reroll).
- Không cho tự reroll — chỉ Admin mới đổi được qua `/trip admin <race|element> <player> <VAL>`.
