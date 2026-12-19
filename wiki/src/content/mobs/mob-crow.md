---
id: "mob-crow"
title: "Quạ Đen (Crow)"
slug: "mobs/crow"
type: "mob"
description: "Hoang dã nhặt đồ sáng; thuần hóa gom đồ rơi an toàn cho chủ."
category:
  - "entities"
  - "mobs"
tags:
  - "mob"
  - "neutral"
  - "vanilla-client"
origin: "trip-monogatari"
icon: "/assets/wildlife/crow.png"
image: "/assets/wildlife/crow.png"
pixelArt: false
entityId: "trip_monogatari:crow"
hostility: "neutral"
spawnLocations:
  - "Forest / Swamp / Taiga / Dark Forest"
taming: "Hạt Bí Ngô (35%)"
rigInfo: "Rig 4 khớp động (2 cánh vỗ khi bay)"
abilities:
  - "Hoang dã nhặt đồ sáng; thuần hóa gom đồ rơi an toàn cho chủ."
  - "Tặng Lông Quạ Đen nhận Night Vision + Speed I (60s)."
drops:
  - itemId: "item-crow-feather"
    label: "Lông Quạ Đen"
    chance: "65%"
    icon: "/assets/icons/wildlife/crow_feather.png"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "item-crow-feather"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
Sinh vật xuất hiện tại **Forest / Swamp / Taiga / Dark Forest** với rig tối ưu cho server 6 GB RAM / 2–5 người chơi (ngủ đông animation ngoài 28 block, không dùng BetterModel/MythicMobs).
