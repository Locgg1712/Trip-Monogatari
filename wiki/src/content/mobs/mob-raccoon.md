---
id: "mob-raccoon"
title: "Gấu Mèo (Raccoon)"
slug: "mobs/raccoon"
type: "mob"
description: "Chôm tối đa 1 đồ ăn vanilla thường từ rương (CD 60s, bỏ qua đồ custom/đổi tên/đồ quý)."
category:
  - "entities"
  - "mobs"
tags:
  - "mob"
  - "neutral"
  - "vanilla-client"
origin: "trip-monogatari"
icon: "/assets/wildlife/raccoon.png"
image: "/assets/wildlife/raccoon.png"
pixelArt: false
entityId: "trip_monogatari:raccoon"
hostility: "neutral"
spawnLocations:
  - "Forest / Plains / Taiga / Meadow"
taming: "Trứng / Quả Mọng / Thịt Gà (35%)"
rigInfo: "Rig 5 khớp động (Base Fox, ngủ đông >28b)"
abilities:
  - "Chôm tối đa 1 đồ ăn vanilla thường từ rương (CD 60s, bỏ qua đồ custom/đổi tên/đồ quý)."
  - "Rửa đồ ăn cạnh nước với animation chà tay."
  - "Khi thuần hóa, cầm Mũ Da + Đuôi Gấu Mèo để dệt Mũ Lông Gấu Mèo."
drops:
  - itemId: "item-raccoon-tail"
    label: "Đuôi Gấu Mèo"
    chance: "65%"
    icon: "/assets/icons/wildlife/raccoon_tail.png"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "item-raccoon-tail"
  - "item-frontier-cap"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
Sinh vật xuất hiện tại **Forest / Plains / Taiga / Meadow** với rig tối ưu cho server 6 GB RAM / 2–5 người chơi (ngủ đông animation ngoài 28 block, không dùng BetterModel/MythicMobs).
