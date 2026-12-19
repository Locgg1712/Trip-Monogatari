---
id: "artifact-cloud-in-a-bottle"
title: "Đám Mây Trong Chai"
slug: "items/accessories/artifact-cloud-in-a-bottle"
type: "item"
description: "Cổ Vật Curios (ô BELT): Tay phụ / Ô Phụ Kiện: +22% Độ cao nhảy & +4 block rơi an toàn."
summary: "Cổ Vật Curios · Ô BELT"
category:
  - "items"
  - "accessories"
tags:
  - "artifact"
  - "curios"
  - "belt"
origin: "trip-monogatari"
aliases:
  - "cloud_in_a_bottle"
icon: "/assets/artifacts/cloud_in_a_bottle.png"
pixelArt: true
itemId: "trip_monogatari:artifact/cloud_in_a_bottle"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "BELT"
baseMaterial: "minecraft:glass_bottle"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios BELT"
  description: "Tay phụ / Ô Phụ Kiện: +22% Độ cao nhảy & +4 block rơi an toàn."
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
2. Kéo **Đám Mây Trong Chai** vào ô **`BELT`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
