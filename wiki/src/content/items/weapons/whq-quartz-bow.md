---
id: "whq-quartz-bow"
title: "Quartz Bow"
slug: "items/weapons/whq-quartz-bow"
type: "item"
description: "Mũi tên gắn Crystal Mark (max 3, hết hạn 6s) → đủ 3 nổ Crystal Burst +2.5 sát thương kỹ năng (CD 8s/mục tiêu, ×0.5 Boss)."
summary: "Vũ khí WHQ V2 · Quartz"
category:
  - "items"
  - "weapons"
tags:
  - "whq-v2"
  - "quartz"
  - "weapon"
origin: "trip-monogatari"
icon: "/assets/icons/whq/quartz_bow.png"
pixelArt: true
itemId: "trip_monogatari:whq/quartz_bow"
itemCategory: "Vũ khí WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "Mũi tên gắn Crystal Mark (max 3, hết hạn 6s) → đủ 3 nổ Crystal Burst +2.5 sát thương kỹ năng (CD 8s/mục tiêu, ×0.5 Boss)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-whq-v2"
  - "block-forge-altar"
  - "whq-quartz-core"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "tools/build_whq_equipment.py"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Cơ Chế Chi Tiết
Mũi tên gắn Crystal Mark (max 3, hết hạn 6s) → đủ 3 nổ Crystal Burst +2.5 sát thương kỹ năng (CD 8s/mục tiêu, ×0.5 Boss).

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
