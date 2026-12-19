---
id: "item-redstone-fuse-hammer"
title: "Chiến Búa Lõi Redstone"
slug: "items/weapons/redstone-fuse-hammer"
type: "item"
description: "Vũ Khí Tier 2 — Rèn từ Lõi Lò Redstone (Redstone Golem) — kiểm soát khu vực bằng mìn hẹn giờ 1.0s."
summary: "Vũ Khí · Tier 2"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "weapon"
  - "tier-2"
origin: "trip-monogatari"
aliases:
  - "redstone_fuse_hammer"
  - "trip_monogatari:weapon/powerfusehammer"
icon: "/assets/weapons/redstone_fuse_hammer.png"
itemId: "trip_monogatari:item/weapon/redstone_fuse_hammer"
itemCategory: "Vũ Khí"
rarity: "uncommon"
tier: "2"
baseMaterial: "minecraft:diamond_axe"
stackSize: 1
stats:
  damage: 9.5
  attackSpeed: 0.85
ability:
  name: "Mìn Lõi Redstone"
  trigger: "Đặt Mìn Hẹn Giờ 1s (5s CD)"
  description: "Nặng nhưng chắc chắn: Đòn 3 (5s CD) gài Mìn Redstone tại chân mục tiêu — nháy vòng cảnh báo 1.0s rồi nổ 3.5b (+4.0 Phép & Slowness II 2.5s)!"
flavor: "❝ Chậm rãi gài mìn, khống chế địa bàn thay vì vung búa mù quáng. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Redstone Golem"
    sourceId: "boss-redstone-golem"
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
  - "boss-redstone-golem"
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
**Chiến Búa Lõi Redstone** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Búa Đặt Mìn (5s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
