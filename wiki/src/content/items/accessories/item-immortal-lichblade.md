---
id: "item-immortal-lichblade"
title: "Lõi Linh Hồn Bất Tử"
slug: "items/accessories/immortal-lichblade"
type: "item"
description: "Di Vật Curios Tier 2 — Rèn từ Trái Tim Mộ Cổ (The Immortal) — giữ sinh mạng trước ngưỡng tử thần có hồi chiêu."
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
  - "immortal_lichblade"
  - "trip_monogatari:relic/immortal_soul_core"
icon: "/assets/weapons/immortal_lichblade.png"
itemId: "trip_monogatari:item/weapon/immortal_lichblade"
itemCategory: "Di Vật Curios"
rarity: "uncommon"
tier: "2"
curioSlot: "belt"
baseMaterial: "minecraft:echo_shard"
stackSize: 1
ability:
  name: "Khiên Hộ Mệnh Tối Đa 1 Lần / 45s"
  trigger: "Đeo Curios / Tay Phụ"
  description: "Đeo ở BELT hoặc Tay Phụ (+2.0 HP, +1.0 Giáp). Cầm Tay Phụ khi tụt <= 3 Tim (45s CD) lập tức ban Absorption II (6s) + Resistance II (3s)!"
flavor: "❝ Một lần quay lưng với cái chết — đủ để lật kèo trận đánh. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ The Immortal"
    sourceId: "boss-the-immortal"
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
  - "boss-the-immortal"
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
**Lõi Linh Hồn Bất Tử** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Lõi Cứu Nguy (BELT · 45s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
