---
id: "whq-echo-greatsword"
title: "Echo Greatsword"
slug: "items/weapons/whq-echo-greatsword"
type: "item"
description: "Đòn thứ 4 nổ Sonic Boom +2.5 sát thương kỹ năng (Warden 4/4 rút còn 3 đòn, CD 7s; hệ số Boss)."
summary: "Vũ khí WHQ V2 · Warden"
category:
  - "items"
  - "weapons"
tags:
  - "whq-v2"
  - "warden"
  - "weapon"
origin: "trip-monogatari"
icon: "/assets/icons/whq/echo_greatsword.png"
pixelArt: true
itemId: "trip_monogatari:whq/echo_greatsword"
itemCategory: "Vũ khí WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "Đòn thứ 4 nổ Sonic Boom +2.5 sát thương kỹ năng (Warden 4/4 rút còn 3 đòn, CD 7s; hệ số Boss)."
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
Đòn thứ 4 nổ Sonic Boom +2.5 sát thương kỹ năng (Warden 4/4 rút còn 3 đòn, CD 7s; hệ số Boss).

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
