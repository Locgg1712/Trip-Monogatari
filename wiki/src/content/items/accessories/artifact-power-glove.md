---
id: "artifact-power-glove"
title: "Găng Tay Cuồng Lực"
slug: "items/accessories/artifact-power-glove"
type: "item"
description: "Cổ Vật Curios (ô HANDS): Tay phụ / Ô Phụ Kiện: +1.2 Sát thương & +8% Tốc đánh."
summary: "Cổ Vật Curios · Ô HANDS"
category:
  - "items"
  - "accessories"
tags:
  - "artifact"
  - "curios"
  - "hands"
origin: "trip-monogatari"
aliases:
  - "power_glove"
icon: "/assets/artifacts/power_glove.png"
pixelArt: true
itemId: "trip_monogatari:artifact/power_glove"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "HANDS"
baseMaterial: "minecraft:blaze_powder"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios HANDS"
  description: "Tay phụ / Ô Phụ Kiện: +1.2 Sát thương & +8% Tốc đánh."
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
2. Kéo **Găng Tay Cuồng Lực** vào ô **`HANDS`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
