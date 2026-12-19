---
id: "whq-sculk-pickaxe"
title: "Sculk Pickaxe"
slug: "items/tools/whq-sculk-pickaxe"
type: "item"
description: "Echo Resonance: phá 10 khối trong 6 loại Sculk hợp lệ → +1 Echo Shard (CD 30s, hỗ trợ Silk Touch, không nhân Fortune)."
summary: "Công cụ WHQ V2 · Warden"
category:
  - "items"
  - "tools"
tags:
  - "whq-v2"
  - "warden"
  - "tool"
origin: "trip-monogatari"
icon: "/assets/icons/whq/sculk_pickaxe.png"
pixelArt: true
itemId: "trip_monogatari:whq/sculk_pickaxe"
itemCategory: "Công cụ WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "Echo Resonance: phá 10 khối trong 6 loại Sculk hợp lệ → +1 Echo Shard (CD 30s, hỗ trợ Silk Touch, không nhân Fortune)."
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
Echo Resonance: phá 10 khối trong 6 loại Sculk hợp lệ → +1 Echo Shard (CD 30s, hỗ trợ Silk Touch, không nhân Fortune).

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
