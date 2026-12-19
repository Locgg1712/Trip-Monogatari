---
id: "artifact-digging-claws"
title: "Móng Vuốt Đào Hầm"
slug: "items/accessories/artifact-digging-claws"
type: "item"
description: "Cổ Vật Curios (ô HANDS): Tay phụ / Ô Phụ Kiện: +35% Tốc độ đào khối."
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
  - "digging_claws"
icon: "/assets/artifacts/digging_claws.png"
pixelArt: true
itemId: "trip_monogatari:artifact/digging_claws"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "HANDS"
baseMaterial: "minecraft:flint"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios HANDS"
  description: "Tay phụ / Ô Phụ Kiện: +35% Tốc độ đào khối."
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
2. Kéo **Móng Vuốt Đào Hầm** vào ô **`HANDS`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
