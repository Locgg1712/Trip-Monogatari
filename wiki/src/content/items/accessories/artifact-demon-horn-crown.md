---
id: "artifact-demon-horn-crown"
title: "Vương Miện Sừng Ác Quỷ"
slug: "items/accessories/artifact-demon-horn-crown"
type: "item"
description: "Cổ Vật Curios (ô HEAD): Đội đầu: +1.0 Sát thương & giảm 50% thời gian cháy."
summary: "Cổ Vật Curios · Ô HEAD"
category:
  - "items"
  - "accessories"
tags:
  - "artifact"
  - "curios"
  - "head"
origin: "trip-monogatari"
aliases:
  - "demon_horn_crown"
icon: "/assets/artifacts/demon_horn_crown.png"
pixelArt: false
itemId: "trip_monogatari:artifact/demon_horn_crown"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "HEAD"
baseMaterial: "minecraft:netherite_helmet"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios HEAD"
  description: "Đội đầu: +1.0 Sát thương & giảm 50% thời gian cháy."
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
2. Kéo **Vương Miện Sừng Ác Quỷ** vào ô **`HEAD`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
