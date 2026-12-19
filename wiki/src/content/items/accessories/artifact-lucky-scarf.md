---
id: "artifact-lucky-scarf"
title: "Khăn Choàng May Mắn"
slug: "items/accessories/artifact-lucky-scarf"
type: "item"
description: "Cổ Vật Curios (ô NECKLACE): Tay phụ / Ô Phụ Kiện: +2 May Mắn khi mở rương & câu cá."
summary: "Cổ Vật Curios · Ô NECKLACE"
category:
  - "items"
  - "accessories"
tags:
  - "artifact"
  - "curios"
  - "necklace"
origin: "trip-monogatari"
aliases:
  - "lucky_scarf"
icon: "/assets/artifacts/lucky_scarf.png"
pixelArt: true
itemId: "trip_monogatari:artifact/lucky_scarf"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "NECKLACE"
baseMaterial: "minecraft:emerald"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios NECKLACE"
  description: "Tay phụ / Ô Phụ Kiện: +2 May Mắn khi mở rương & câu cá."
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
2. Kéo **Khăn Choàng May Mắn** vào ô **`NECKLACE`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
