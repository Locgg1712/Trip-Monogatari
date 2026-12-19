---
id: "item-marrow-plague-longsword"
title: "Chuông Ôn Dịch Blighted"
slug: "items/weapons/marrow-plague-longsword"
type: "item"
description: "Pháp Khí Chuột Phải Tier 3 — Rèn từ Tủy Xương Ôn Dịch (Blighted Marrow) trên nền Warped Fungus Stick."
summary: "Pháp Khí Chuột Phải · Tier 3"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "focus"
  - "tier-3"
origin: "trip-monogatari"
aliases:
  - "marrow_plague_longsword"
  - "trip_monogatari:focus/blighted_plague_bell"
icon: "/assets/weapons/marrow_plague_longsword.png"
itemId: "trip_monogatari:item/weapon/marrow_plague_longsword"
itemCategory: "Pháp Khí Chuột Phải"
rarity: "rare"
tier: "3"
baseMaterial: "minecraft:warped_fungus_on_a_stick"
stackSize: 1
cooldown: 12.0
ability:
  name: "Hồi Chuông Vùng Dịch 1.0s (12s CD)"
  trigger: "Chuột Phải"
  description: "Chuột Phải (12s CD): rung chuông đặt Vùng Dịch cảnh báo 1.0s (4.5b) trước mặt → nổ Độc I (4s) + 5.0 Phép tổng cộng (không phá khối)!"
flavor: "❝ Tiếng chuông vang lên trước khi làn khói xanh nuốt trọn khu vực. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ The Blighted Marrow"
    sourceId: "boss-blighted-marrow"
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
  - "boss-blighted-marrow"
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
**Chuông Ôn Dịch Blighted** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Chuông Vùng Dịch (12s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
