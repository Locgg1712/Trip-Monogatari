---
id: "item-morbex-magi-scythe"
title: "Ấn Ký Gặt Hồn Morbex"
slug: "items/accessories/morbex-magi-scythe"
type: "item"
description: "Di Vật Curios Tier 3 — Rèn từ Cổ Thư Hắc Ám (Morbex) — nhường vai trò Lưỡi Hái duy nhất cho The Forsaken."
summary: "Di Vật Curios · Tier 3"
category:
  - "items"
  - "accessories"
  - "combat"
tags:
  - "boss-reward-v2"
  - "relic"
  - "tier-3"
origin: "trip-monogatari"
aliases:
  - "morbex_magi_scythe"
  - "trip_monogatari:relic/morbex_soul_ring"
icon: "/assets/weapons/morbex_magi_scythe.png"
itemId: "trip_monogatari:item/weapon/morbex_magi_scythe"
itemCategory: "Di Vật Curios"
rarity: "rare"
tier: "3"
curioSlot: "ring"
baseMaterial: "minecraft:amethyst_shard"
stackSize: 1
ability:
  name: "Thu Hoạch Mảnh Hồn (10s CD)"
  trigger: "Đeo Curios / Tay Phụ"
  description: "Đeo ở RING hoặc Tay Phụ (+1.0 DMG). Hạ gục mục tiêu (10s CD) thu Mảnh Hồn ban Speed I + Absorption I (5s)!"
flavor: "❝ Mỗi sinh mạng ngã xuống hóa thành mảnh ngọc nâng bước kẻ săn mồi. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Morbex the Feared One"
    sourceId: "boss-morbex-feared"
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
  - "boss-morbex-feared"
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
**Ấn Ký Gặt Hồn Morbex** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Ấn Ký Gặt Hồn (RING)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
