---
id: "item-challenger-royal-greatsword"
title: "Ấn Tín Đấu Trường Sa Ngã"
slug: "items/accessories/challenger-royal-greatsword"
type: "item"
description: "Di Vật Curios Tier 2 — Rèn từ Vương Miện Vị Vua Sa Ngã (Fair Challenger) — thưởng riêng cho lối chơi solo kỹ năng."
summary: "Di Vật Curios · Tier 2"
category:
  - "items"
  - "accessories"
  - "combat"
tags:
  - "boss-reward-v2"
  - "relic"
  - "tier-2"
origin: "trip-monogatari"
aliases:
  - "challenger_royal_greatsword"
  - "trip_monogatari:relic/challenger_arena_ring"
icon: "/assets/weapons/challenger_royal_greatsword.png"
itemId: "trip_monogatari:item/weapon/challenger_royal_greatsword"
itemCategory: "Di Vật Curios"
rarity: "uncommon"
tier: "2"
curioSlot: "ring"
baseMaterial: "minecraft:gold_ingot"
stackSize: 1
ability:
  name: "Danh Dự Đấu Sĩ Solo (8s CD)"
  trigger: "Đeo Curios / Tay Phụ"
  description: "Đeo ở RING hoặc Tay Phụ (+1.0 DMG, +1.0 Giáp). Cầm Tay Phụ khi chiến đấu đơn độc (không đồng đội 16b) tự nhận Resistance I (2s)!"
flavor: "❝ Vinh quang thuộc về người dám đứng một mình trước vương quyền. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Fair Challenger"
    sourceId: "boss-fair-challenger"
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
  - "boss-fair-challenger"
  - "mechanic-curios-6-slots"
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
**Ấn Tín Đấu Trường Sa Ngã** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Ấn Đấu Tay Đôi (RING)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
