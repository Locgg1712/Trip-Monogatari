---
id: "whq-soul-reaper"
title: "Soul Reaper"
slug: "items/weapons/whq-soul-reaper"
type: "item"
description: "Hạ quái thường (không tính Boss) tích 1 Soul Fragment (max 3, CD 5s, hết hạn 20s) → đòn kế xả toàn bộ (+1.5/tầng, ×0.5 Boss)."
summary: "Vũ khí WHQ V2 · Hell"
category:
  - "items"
  - "weapons"
tags:
  - "whq-v2"
  - "hell"
  - "weapon"
origin: "trip-monogatari"
icon: "/assets/icons/whq/soul_reaper.png"
pixelArt: true
itemId: "trip_monogatari:whq/soul_reaper"
itemCategory: "Vũ khí WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "Hạ quái thường (không tính Boss) tích 1 Soul Fragment (max 3, CD 5s, hết hạn 20s) → đòn kế xả toàn bộ (+1.5/tầng, ×0.5 Boss)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-whq-v2"
  - "block-forge-altar"
  - "whq-hell-core"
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
Hạ quái thường (không tính Boss) tích 1 Soul Fragment (max 3, CD 5s, hết hạn 20s) → đòn kế xả toàn bộ (+1.5/tầng, ×0.5 Boss).

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
