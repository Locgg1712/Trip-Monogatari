---
id: "whq-prism-pickaxe"
title: "Prism Pickaxe"
slug: "items/tools/whq-prism-pickaxe"
type: "item"
description: "15% nhận thêm 1 Amethyst Shard trên 5 loại khối Amethyst (CD 10s, không Silk Touch, không nhân Fortune)."
summary: "Công cụ WHQ V2 · Quartz"
category:
  - "items"
  - "tools"
tags:
  - "whq-v2"
  - "quartz"
  - "tool"
origin: "trip-monogatari"
icon: "/assets/icons/whq/prism_pickaxe.png"
pixelArt: true
itemId: "trip_monogatari:whq/prism_pickaxe"
itemCategory: "Công cụ WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "15% nhận thêm 1 Amethyst Shard trên 5 loại khối Amethyst (CD 10s, không Silk Touch, không nhân Fortune)."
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
15% nhận thêm 1 Amethyst Shard trên 5 loại khối Amethyst (CD 10s, không Silk Touch, không nhân Fortune).

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
