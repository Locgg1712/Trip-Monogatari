---
id: "artifact-scarab-amulet"
title: "Bùa Bọ Hung Sa Mạc"
slug: "items/accessories/artifact-scarab-amulet"
type: "item"
description: "Cổ Vật Curios (ô RING): Tay phụ / Ô Phụ Kiện: +0.45 tầm đánh cận chiến & +6% tốc chạy."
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
  - "scarab_amulet"
icon: "/assets/artifacts/scarab_amulet.png"
pixelArt: true
itemId: "trip_monogatari:artifact/scarab_amulet"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "RING"
baseMaterial: "minecraft:gold_ingot"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios RING"
  description: "Tay phụ / Ô Phụ Kiện: +0.45 tầm đánh cận chiến & +6% tốc chạy."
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
2. Kéo **Bùa Bọ Hung Sa Mạc** vào ô **`RING`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
