---
id: "mechanic-curios-6-slots"
title: "Hệ Thống Curios 6 Ô Kéo-Thả"
slug: "mechanics/curios-6-slots"
type: "mechanic"
description: "6 ô phụ kiện (Head, Necklace, Ring, Belt, Hands, Boots) mở bằng Hộp Cổ Vật (curios_pouch) với trần chỉ số cân bằng B2."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "plugin-kernel"
origin: "trip-monogatari"
icon: "/assets/icons/curios_pouch.png"
pixelArt: true
systemOwner: "plugin-kernel"
keyStats:
  - label: "Armor cap"
    value: "6.0"
  - label: "Speed cap"
    value: "+20%"
  - label: "HP / DMG cap"
    value: "Mở trần (0.0)"
commands:
  - command: "Hộp Cổ Vật (Chuột Phải)"
    description: "Mở giao diện kéo-thả 6 ô phụ kiện."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "item-curios-pouch"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Giới Hạn Chỉ Số Cân Bằng
- **Máu tối đa & Sát thương:** giữ **mở không giới hạn** để không cản trở thành tựu `+10 Máu tối đa` của nhánh Stellarity.
- **Giáp:** tối đa `+6.0` · **Tốc độ chạy:** tối đa `+20%` · **May mắn (Luck):** tối đa `+4.0` · **Tầm tương tác:** tối đa `+0.5 block`.
- Không thể lắp phụ kiện của Stellarity vào khoang Curios (tránh cộng dồn sai quy tắc).
