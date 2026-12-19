---
id: "item-medusa-aegis-shield"
title: "Khiên Hắc Xà Medusa (3D)"
slug: "items/weapons/medusa-aegis-shield"
type: "item"
description: "Khiên Tier 3 — Chế tạo 3×3 hoặc rơi 20% từ Blighted Marrow & The Immortal (+3 Giáp, +25% KB Res)."
summary: "Khiên · Tier 3"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "shield"
  - "tier-3"
origin: "trip-monogatari"
aliases:
  - "medusa_aegis_shield"
  - "trip_monogatari:shield/medusa_shield"
icon: "/assets/weapons/medusa_aegis_shield.png"
itemId: "trip_monogatari:item/weapon/medusa_aegis_shield"
itemCategory: "Khiên"
rarity: "rare"
tier: "3"
baseMaterial: "minecraft:shield"
stackSize: 1
stats:
  armor: 3.0
  knockbackResistance: 0.25
ability:
  name: "Ánh Nhìn Hóa Đá"
  trigger: "Đỡ Đòn Hóa Đá (6s CD)"
  description: "Khiên khống chế (6s CD): đỡ đòn thành công hóa đá quái trong 4.0b bằng Slowness III (2.5s) & +2.5 Phép."
flavor: "❝ Hóa đá một nhịp đủ để đồng đội lật ngược thế trận. ❞"
obtaining:
  - method: "Bàn Chế Tạo 3×3"
    description: "Chế tạo trực tiếp theo công thức bên trên."
    chance: "100%"
craftGrid:
  - id: "minecraft:obsidian"
    name: "Hắc Diện Thạch"
    icon: "/assets/mc/obsidian.png"
    color: "#818cf8"
    short: "HD"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:obsidian"
    name: "Hắc Diện Thạch"
    icon: "/assets/mc/obsidian.png"
    color: "#818cf8"
    short: "HD"
  - id: "minecraft:fermented_spider_eye"
    name: "Mắt Nhện Lên Men"
    icon: "/assets/mc/fermented_spider_eye.png"
    color: "#a855f7"
    short: "MN"
  - id: "minecraft:shield"
    name: "Khiên"
    icon: "/assets/mc/shield.png"
    color: "#cbd5e1"
    short: "K"
  - id: "minecraft:fermented_spider_eye"
    name: "Mắt Nhện Lên Men"
    icon: "/assets/mc/fermented_spider_eye.png"
    color: "#a855f7"
    short: "MN"
  - id: "minecraft:obsidian"
    name: "Hắc Diện Thạch"
    icon: "/assets/mc/obsidian.png"
    color: "#818cf8"
    short: "HD"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:obsidian"
    name: "Hắc Diện Thạch"
    icon: "/assets/mc/obsidian.png"
    color: "#818cf8"
    short: "HD"
craftNote: "Có thể chế tạo trực tiếp hoặc rơi 20% từ Boss tương ứng."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-boss-v3"
  - "block-forge-altar"
  - "guide-boss-combat-tier"
sources:
  - title: "tools/build_step5_weapons_artifacts.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**Khiên Hắc Xà Medusa (3D)** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Khiên Khống Chế (6s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
