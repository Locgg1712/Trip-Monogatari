---
id: "item-hemolymph-bloodedge"
title: "Găng Tay Huyết Tương Mosco"
slug: "items/weapons/hemolymph-bloodedge"
type: "item"
description: "Vũ Khí Tier 3 — Rèn từ Túi Huyết Thanh Biến Dị (Warped Mosco) — đánh gần (-0.25 tầm) đổi lấy hồi 4 HP mỗi 6s."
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
  - "hemolymph_bloodedge"
  - "trip_monogatari:weapon/hemolymph_claws"
icon: "/assets/weapons/hemolymph_bloodedge.png"
itemId: "trip_monogatari:item/weapon/hemolymph_bloodedge"
itemCategory: "Vũ Khí"
rarity: "rare"
tier: "3"
baseMaterial: "minecraft:netherite_sword"
stackSize: 1
stats:
  damage: 6.8
  attackSpeed: 1.8
  reach: -0.25
ability:
  name: "Hút Huyết Có Giới Hạn"
  trigger: "Găng Hấp Huyết (6s CD)"
  description: "Găng tay tốc độ cao (-0.25 tầm đánh): Đòn 3 (6s CD) hút sinh lực (+2.0 Phép & hồi đúng 4 HP — KHÔNG Regen vô hạn!)."
flavor: "❝ Áp sát lấy máu đổi máu, nhưng không thể bất tử nhờ tốc đánh. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Warped Mosco"
    sourceId: "boss-warped-mosco"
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
  - "boss-warped-mosco"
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
**Găng Tay Huyết Tương Mosco** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Găng Hấp Huyết Giới Hạn). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
