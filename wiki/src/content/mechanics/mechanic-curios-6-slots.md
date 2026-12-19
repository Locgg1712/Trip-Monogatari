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

## Trần Chỉ Số (STATUS.md B2)
- `max-health: 0.0` và `attack-damage: 0.0` (giữ mở trần để không chặn thành tựu `+10 Max Health` của Stellarity).
- Vẫn giữ trần `armor: 6.0`, `movement-speed-mult: 0.20`, `luck: 4.0`, `entity-interaction-range: 0.5`.
- Chặn đưa trinket của Stellarity vào ô Curios.
