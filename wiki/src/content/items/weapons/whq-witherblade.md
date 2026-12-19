---
id: "whq-witherblade"
title: "Witherblade"
slug: "items/weapons/whq-witherblade"
type: "item"
description: "15% gây +1.0 sát thương kỹ năng & Weakness 3s (Boss +0.5 / 1s, không ghi đè Weakness sẵn), CD 8s."
summary: "Vũ khí WHQ V2 · Hell"
category:
  - "items"
  - "weapons"
tags:
  - "whq-v2"
  - "hell"
  - "weapon"
origin: "trip-monogatari"
icon: "/assets/icons/whq/witherblade.png"
pixelArt: true
itemId: "trip_monogatari:whq/witherblade"
itemCategory: "Vũ khí WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "15% gây +1.0 sát thương kỹ năng & Weakness 3s (Boss +0.5 / 1s, không ghi đè Weakness sẵn), CD 8s."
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
15% gây +1.0 sát thương kỹ năng & Weakness 3s (Boss +0.5 / 1s, không ghi đè Weakness sẵn), CD 8s.

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
