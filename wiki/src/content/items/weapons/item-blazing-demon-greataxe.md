---
id: "item-blazing-demon-greataxe"
title: "Đại Rìu Ác Quỷ Địa Ngục"
slug: "items/weapons/blazing-demon-greataxe"
type: "item"
description: "Vũ Khí Tier 3 — Rèn từ Sừng Ác Quỷ (Blazing Devil) — trừng phạt đơn mục tiêu đang bốc cháy."
summary: "Vũ Khí · Tier 3"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "weapon"
  - "tier-3"
origin: "trip-monogatari"
aliases:
  - "blazing_demon_greataxe"
  - "trip_monogatari:weapon/demonlordsgreataxe"
icon: "/assets/weapons/blazing_demon_greataxe.png"
itemId: "trip_monogatari:item/weapon/blazing_demon_greataxe"
itemCategory: "Vũ Khí"
rarity: "rare"
tier: "3"
baseMaterial: "minecraft:netherite_axe"
stackSize: 1
stats:
  damage: 10.0
  attackSpeed: 0.95
ability:
  name: "Trừng Phạt Lưu Huỳnh"
  trigger: "Thiêu Đốt & Trừng Phạt (3.5s CD)"
  description: "Thiêu cháy đơn mục tiêu (4s). Chém trúng kẻ đang bốc cháy (3.5s CD): kích nổ tia lửa đơn mục tiêu +2.5 Phép!"
flavor: "❝ Chém thẳng vào ngọn lửa — không lan AoE bừa bãi. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Blazing Devil"
    sourceId: "boss-blazing-devil"
    chance: "25%"
  - method: "Bàn Tế Rèn 3D"
    description: "Rèn đảm bảo 100% (giữ nguyên Phù Phép)."
    chance: "100%"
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
  - "boss-blazing-devil"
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
**Đại Rìu Ác Quỷ Địa Ngục** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Đại Rìu Thiêu Đốt Đơn Mục Tiêu). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
