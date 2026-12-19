---
id: "mob-spirits-and-sentinels"
title: "4 Linh Thể & 4 Hộ Vệ Tứ Nguyên Tố"
slug: "mobs/spirits-and-sentinels"
type: "mob"
description: "Linh Thể (0 combat): Eternal Flame, Nymara, Zephyra, Terrava — chỉ ban Spirit Soul."
category:
  - "entities"
  - "mobs"
tags:
  - "mob"
  - "passive"
  - "vanilla-client"
origin: "trip-monogatari"
icon: "/assets/icons/spirit/spirit_soul_flame.png"
pixelArt: true
entityId: "trip_monogatari:spirit_entities"
hostility: "passive"
spawnLocations:
  - "Spirit Realm (5 biome)"
rigInfo: "8 Heroic Multi-Part Rigs (87 khớp item_display + glow_ 15/15)"
abilities:
  - "Linh Thể (0 combat): Eternal Flame, Nymara, Zephyra, Terrava — chỉ ban Spirit Soul."
  - "Hộ Vệ (không chết): Ignis Warden, Tideborn Warden, Gale Sentinel, Rootwarden — xác nhận Trial."
drops:
  - itemId: "spirit-soul"
    label: "Spirit Soul (Flame/Tide/Gale/Stone)"
    condition: "Hoàn thành 5 giai đoạn A–E"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-four-elements"
  - "biome-spirit-realm"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
Sinh vật xuất hiện tại **Spirit Realm (5 biome)** với rig tối ưu cho server 6 GB RAM / 2–5 người chơi (ngủ đông animation ngoài 28 block, không dùng BetterModel/MythicMobs).
