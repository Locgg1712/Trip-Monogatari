---
id: "whq-sonic-hammer"
title: "Sonic Hammer"
slug: "items/weapons/whq-sonic-hammer"
type: "item"
description: "20% gây Slowness II + Weakness (Boss giảm còn I / 1s), CD 6s."
summary: "Vũ khí WHQ V2 · Warden"
category:
  - "items"
  - "weapons"
tags:
  - "whq-v2"
  - "warden"
  - "weapon"
origin: "trip-monogatari"
icon: "/assets/icons/whq/sonic_hammer.png"
pixelArt: true
itemId: "trip_monogatari:whq/sonic_hammer"
itemCategory: "Vũ khí WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "20% gây Slowness II + Weakness (Boss giảm còn I / 1s), CD 6s."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-whq-v2"
  - "block-forge-altar"
  - "whq-warden-core"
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
20% gây Slowness II + Weakness (Boss giảm còn I / 1s), CD 6s.

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
