---
id: "item-royal-guard-tyr-shield"
title: "Đại Khiên Hoàng Gia Tyr"
slug: "items/weapons/royal-guard-tyr-shield"
type: "item"
description: "Khiên Tier 2 — Rèn từ Mảnh Khiên Cận Vệ (Royal Guard) — +2.5 Giáp & +20% Kháng đẩy lùi."
summary: "Khiên · Tier 2"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "shield"
  - "tier-2"
origin: "trip-monogatari"
aliases:
  - "royal_guard_tyr_shield"
  - "trip_monogatari:shield/tyr_shield"
icon: "/assets/weapons/royal_guard_tyr_shield.png"
itemId: "trip_monogatari:item/weapon/royal_guard_tyr_shield"
itemCategory: "Khiên"
rarity: "uncommon"
tier: "2"
baseMaterial: "minecraft:shield"
stackSize: 1
stats:
  armor: 2.5
  knockbackResistance: 0.2
ability:
  name: "Phản Xung Phalanx"
  trigger: "Đỡ Đòn Khiên (3s CD)"
  description: "Đỡ đòn (3s CD) phóng xung chấn 3.5b gây 3.0 Phép + Slowness I (2.5s) & ban Kháng Thương I (2s)."
flavor: "❝ Phòng tuyến vững chãi bảo vệ tuyến sau mà không làm hỏng cân bằng hồi máu. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Royal Guard"
    sourceId: "boss-royal-guard"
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
  - "boss-royal-guard"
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
**Đại Khiên Hoàng Gia Tyr** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Khiên Phòng Thủ Phalanx (3s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
