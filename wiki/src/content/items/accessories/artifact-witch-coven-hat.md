---
id: "artifact-witch-coven-hat"
title: "Mũ Phù Thủy Tam Tỷ"
slug: "items/accessories/artifact-witch-coven-hat"
type: "item"
description: "Cổ Vật Curios (ô HEAD): Đội đầu: +1.5 May Mắn & +1 Tim tối đa."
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
  - "witch_coven_hat"
icon: "/assets/artifacts/witch_coven_hat.png"
pixelArt: false
itemId: "trip_monogatari:artifact/witch_coven_hat"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "HEAD"
baseMaterial: "minecraft:leather_helmet"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios HEAD"
  description: "Đội đầu: +1.5 May Mắn & +1 Tim tối đa."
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
2. Kéo **Mũ Phù Thủy Tam Tỷ** vào ô **`HEAD`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
