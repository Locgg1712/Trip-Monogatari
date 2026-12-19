---
id: "artifact-miner-lantern-hat"
title: "Mũ Thợ Mỏ Dạ Quang"
slug: "items/accessories/artifact-miner-lantern-hat"
type: "item"
description: "Cổ Vật Curios (ô HEAD): Đội đầu: +25% tốc độ đào & +1 tầm với đặt/phá khối."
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
  - "miner_lantern_hat"
icon: "/assets/artifacts/miner_lantern_hat.png"
pixelArt: false
itemId: "trip_monogatari:artifact/miner_lantern_hat"
itemCategory: "Cổ Vật Curios"
rarity: "rare"
curioSlot: "HEAD"
baseMaterial: "minecraft:iron_helmet"
stackSize: 1
ability:
  name: "Hiệu ứng khi đeo"
  trigger: "Ô Curios HEAD"
  description: "Đội đầu: +25% tốc độ đào & +1 tầm với đặt/phá khối."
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
2. Kéo **Mũ Thợ Mỏ Dạ Quang** vào ô **`HEAD`**.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
