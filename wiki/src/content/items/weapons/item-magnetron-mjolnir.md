---
id: "item-magnetron-mjolnir"
title: "Lôi Búa Từ Trường Mjolnir"
slug: "items/weapons/magnetron-mjolnir"
type: "item"
description: "Vũ Khí Tier 3 — Rèn từ Lõi Nam Châm (Magnetron) — hút gọn đội hình rồi giáng sét có kiểm soát (5s CD)."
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
  - "magnetron_mjolnir"
  - "trip_monogatari:weapon/mjolnir"
icon: "/assets/weapons/magnetron_mjolnir.png"
itemId: "trip_monogatari:item/weapon/magnetron_mjolnir"
itemCategory: "Vũ Khí"
rarity: "rare"
tier: "3"
baseMaterial: "minecraft:netherite_axe"
stackSize: 1
stats:
  damage: 9.2
  attackSpeed: 1.0
ability:
  name: "Từ Trường Lôi Đình"
  trigger: "Hút Từ & Sét Combo 3 (5s CD)"
  description: "Đánh dấu Glowing (4s). Đòn 3 (5s CD): hút quái trong 4.0b về tâm rồi giáng 1 tia Sét chuẩn xác (+4.0 Phép AoE 3.5b)!"
flavor: "❝ Khác biệt với Fluffy Hammer: Mjolnir gom từ trường và gọi lôi đình theo nhịp. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Magnetron"
    sourceId: "boss-magnetron"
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
  - "boss-magnetron"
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
**Lôi Búa Từ Trường Mjolnir** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Búa Lôi Từ (Hút & Sét)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
