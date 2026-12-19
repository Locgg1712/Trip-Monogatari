---
id: "item-astral-void-blade"
title: "Cầu Dẫn Khe Nứt Void"
slug: "items/weapons/astral-void-blade"
type: "item"
description: "Pháp Khí Chuột Phải Tier 4 — Rèn từ Hàm Răng Cự Xà Hư Vô (Void Worm) trên nền Warped Fungus Stick."
summary: "Pháp Khí Chuột Phải · Tier 4"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "focus"
  - "tier-4"
origin: "trip-monogatari"
aliases:
  - "astral_void_blade"
  - "trip_monogatari:focus/void_rift_orb"
icon: "/assets/weapons/astral_void_blade.png"
itemId: "trip_monogatari:item/weapon/astral_void_blade"
itemCategory: "Pháp Khí Chuột Phải"
rarity: "epic"
tier: "4"
baseMaterial: "minecraft:warped_fungus_on_a_stick"
stackSize: 1
cooldown: 10.0
ability:
  name: "Mở Khe Nứt Thực Tại (10s CD)"
  trigger: "Chuột Phải"
  description: "Chuột Phải (10s CD): mở khe nứt tím 7b phía trước hút nhẹ quái thường (4.5b) & dịch chuyển lướt 5b theo hướng nhìn!"
flavor: "❝ Không chém xuyên giáp bừa bãi — nó mở ra con đường bước xuyên không gian. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Void Worm"
    sourceId: "boss-void-worm"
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
  - "boss-void-worm"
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
**Cầu Dẫn Khe Nứt Void** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Pháp Khí Dịch Chuyển (10s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
