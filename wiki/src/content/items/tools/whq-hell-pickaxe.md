---
id: "whq-hell-pickaxe"
title: "Hell Pickaxe"
slug: "items/tools/whq-hell-pickaxe"
type: "item"
description: "Infernal Auto-Smelt: tự nung drop công thức Lò Nung vanilla (tính Fortune trước, ưu tiên Silk Touch, giữ nguyên XP)."
summary: "Công cụ WHQ V2 · Hell"
category:
  - "items"
  - "tools"
tags:
  - "whq-v2"
  - "hell"
  - "tool"
origin: "trip-monogatari"
icon: "/assets/icons/whq/hell_pickaxe.png"
pixelArt: true
itemId: "trip_monogatari:whq/hell_pickaxe"
itemCategory: "Công cụ WHQ V2"
rarity: "epic"
stackSize: 1
ability:
  name: "Nội tại V2"
  description: "Infernal Auto-Smelt: tự nung drop công thức Lò Nung vanilla (tính Fortune trước, ưu tiên Silk Touch, giữ nguyên XP)."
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
Infernal Auto-Smelt: tự nung drop công thức Lò Nung vanilla (tính Fortune trước, ưu tiên Silk Touch, giữ nguyên XP).

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
