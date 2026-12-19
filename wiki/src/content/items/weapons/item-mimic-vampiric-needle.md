---
id: "item-mimic-vampiric-needle"
title: "Đoản Kiếm Răng Vàng Mimic"
slug: "items/weapons/mimic-vampiric-needle"
type: "item"
description: "Vũ Khí Tier 1 — Rèn từ Chiếc Răng Vàng (Mimic) — dao săn kho báu tăng Luck II, không còn hồi máu vô hạn."
summary: "Vũ Khí · Tier 1"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "weapon"
  - "tier-1"
origin: "trip-monogatari"
aliases:
  - "mimic_vampiric_needle"
  - "trip_monogatari:weapon/mimic_fang_dagger"
icon: "/assets/weapons/mimic_vampiric_needle.png"
itemId: "trip_monogatari:item/weapon/mimic_vampiric_needle"
itemCategory: "Vũ Khí"
rarity: "common"
tier: "1"
baseMaterial: "minecraft:diamond_sword"
stackSize: 1
stats:
  damage: 6.0
  attackSpeed: 2.0
ability:
  name: "Tham Lam Săn Kho Báu"
  trigger: "Đánh Dấu & Combo 4 (4s CD)"
  description: "Đánh dấu mục tiêu (Glowing 5s). Đòn 4 (4s CD): +2.5 Phép, ban Luck II (8s) & 20% rơi thưởng Hạt Vàng!"
flavor: "❝ Đánh dấu con mồi và gom vàng — đúng bản chất kẻ săn rương. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Mimic"
    sourceId: "boss-mimic"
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
  - "boss-mimic"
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
**Đoản Kiếm Răng Vàng Mimic** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Dao Săn Kho Báu (Luck II)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
