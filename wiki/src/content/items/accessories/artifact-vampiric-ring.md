---
id: "artifact-vampiric-ring"
title: "Nhẫn Huyết Tộc"
slug: "items/accessories/artifact-vampiric-ring"
type: "item"
description: "Cổ Vật Curios (ô RING): Tay phụ / Ô Phụ Kiện: +0.8 Sát thương & +1 Tim tối đa."
summary: "Cổ Vật Curios · Ô RING"
category:
  - "items"
  - "accessories"
tags:
  - "artifact"
  - "curios"
  - "ring"
origin: "trip-monogatari"
aliases:
  - "vampiric_ring"
icon: "/assets/artifacts/vampiric_ring.png"
pixelArt: true
itemId: "trip_monogatari:artifact/vampiric_ring"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "RING"
baseMaterial: "minecraft:redstone"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios RING"
  description: "Tay phụ / Ô Phụ Kiện: +0.8 Sát thương & +1 Tim tối đa."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-curios-6-slots"
  - "item-curios-pouch"
sources:
  - title: "tools/build_step5_weapons_artifacts.py"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Cách Trang Bị
1. Mở **Hộp Cổ Vật** (`curios_pouch`) bằng Chuột Phải.
2. Kéo **Nhẫn Huyết Tộc** vào ô **`RING`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
