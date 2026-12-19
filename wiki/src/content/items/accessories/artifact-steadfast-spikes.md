---
id: "artifact-steadfast-spikes"
title: "Đinh Giày Vững Chãi"
slug: "items/accessories/artifact-steadfast-spikes"
type: "item"
description: "Cổ Vật Curios (ô BOOTS): Tay phụ / Ô Phụ Kiện: +35% Kháng đẩy lùi & +2 Giáp."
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
  - "steadfast_spikes"
icon: "/assets/artifacts/steadfast_spikes.png"
pixelArt: true
itemId: "trip_monogatari:artifact/steadfast_spikes"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "BOOTS"
baseMaterial: "minecraft:iron_nugget"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios BOOTS"
  description: "Tay phụ / Ô Phụ Kiện: +35% Kháng đẩy lùi & +2 Giáp."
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
2. Kéo **Đinh Giày Vững Chãi** vào ô **`BOOTS`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
