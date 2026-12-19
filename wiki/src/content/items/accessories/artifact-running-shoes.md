---
id: "artifact-running-shoes"
title: "Giày Lướt Gió Hermes"
slug: "items/accessories/artifact-running-shoes"
type: "item"
description: "Cổ Vật Curios (ô BOOTS): Tay phụ / Ô Phụ Kiện: +12% Tốc chạy & bước lên bậc cao hơn."
summary: "Cổ Vật Curios · Ô BOOTS"
category:
  - "items"
  - "accessories"
tags:
  - "artifact"
  - "curios"
  - "boots"
origin: "trip-monogatari"
aliases:
  - "running_shoes"
icon: "/assets/artifacts/running_shoes.png"
pixelArt: true
itemId: "trip_monogatari:artifact/running_shoes"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "BOOTS"
baseMaterial: "minecraft:feather"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios BOOTS"
  description: "Tay phụ / Ô Phụ Kiện: +12% Tốc chạy & bước lên bậc cao hơn."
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
2. Kéo **Giày Lướt Gió Hermes** vào ô **`BOOTS`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
