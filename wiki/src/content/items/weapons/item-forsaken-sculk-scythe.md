---
id: "item-forsaken-sculk-scythe"
title: "Lưỡi Hái Hắc Ám The Forsaken"
slug: "items/weapons/forsaken-sculk-scythe"
type: "item"
description: "Vũ Khí Tier 4 — Rèn từ Tinh Chất Hắc Ám (The Forsaken) — Scythe duy nhất của Trip Monogatari."
summary: "Vũ Khí · Tier 4"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "weapon"
  - "tier-4"
origin: "trip-monogatari"
aliases:
  - "forsaken_sculk_scythe"
  - "trip_monogatari:weapon/sculkscythe"
icon: "/assets/weapons/forsaken_sculk_scythe.png"
itemId: "trip_monogatari:item/weapon/forsaken_sculk_scythe"
itemCategory: "Vũ Khí"
rarity: "epic"
tier: "4"
baseMaterial: "minecraft:netherite_sword"
stackSize: 1
stats:
  damage: 9.0
  attackSpeed: 1.1
  reach: 0.3
ability:
  name: "Tiếng Thét Sóng Âm"
  trigger: "Hành Quyết Quái / Stagger Boss (5s CD)"
  description: "Sidegrade Starless Scythe (+0.3 tầm đánh, 5s CD): Hành Quyết quái thường (<=60 MaxHP & <=14 HP) +6.5 Xuyên Giáp + Hấp Thụ; gặp Boss gây Stagger (+3.0 Phép + Slow I)!"
flavor: "❝ Kẻ yếu bị nuốt bởi sóng âm; Trùm lớn sẽ chao đảo trước tiếng gầm Sculk. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ The Forsaken"
    sourceId: "boss-forsaken"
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
  - "boss-forsaken"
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
**Lưỡi Hái Hắc Ám The Forsaken** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Lưỡi Hái Chủ Lực). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
