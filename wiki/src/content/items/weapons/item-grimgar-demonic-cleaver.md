---
id: "item-grimgar-demonic-cleaver"
title: "Chiến Phủ Cuồng Nộ Grimgar"
slug: "items/weapons/grimgar-demonic-cleaver"
type: "item"
description: "Vũ Khí Tier 2 — Rèn từ Nanh Chiến Tướng (Grimgar) — càng ít máu càng mạnh, đánh đổi an toàn lấy burst!"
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
  - "grimgar_demonic_cleaver"
  - "trip_monogatari:weapon/grimgar_battleaxe"
icon: "/assets/weapons/grimgar_demonic_cleaver.png"
itemId: "trip_monogatari:item/weapon/grimgar_demonic_cleaver"
itemCategory: "Vũ Khí"
rarity: "uncommon"
tier: "2"
baseMaterial: "minecraft:diamond_axe"
stackSize: 1
stats:
  damage: 8.5
  attackSpeed: 1.05
ability:
  name: "Cuồng Chiến Đổi Máu"
  trigger: "Cuồng Chiến (<=7 Tim · 4s CD)"
  description: "Gây Mining Fatigue I (2.5s). Khi HP người cầm <= 14 (<=7 Tim · 4s CD): bùng Cuồng Nộ +3.0 Phép & ban Strength I (3s)!"
flavor: "❝ Chỉ khi đứng bên bờ vực ngã xuống, lưỡi rìu mới gầm thét thực sự. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Grimgar"
    sourceId: "boss-grimgar-bugbear"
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
  - "boss-grimgar-bugbear"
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
**Chiến Phủ Cuồng Nộ Grimgar** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Rìu Berserker (<7 Tim)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
