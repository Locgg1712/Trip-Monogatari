---
id: "item-tremor-creation-splitter"
title: "Lõi Phản Ứng Sơ Khai Tremor"
slug: "items/weapons/tremor-creation-splitter"
type: "item"
description: "Pháp Khí Chuột Phải Tier 4 — Rèn từ Lõi Phản Ứng Hạt Nhân (Tremorzilla) trên nền Warped Fungus Stick."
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
  - "tremor_creation_splitter"
  - "trip_monogatari:focus/tremor_reactor_core"
icon: "/assets/weapons/tremor_creation_splitter.png"
itemId: "trip_monogatari:item/weapon/tremor_creation_splitter"
itemCategory: "Pháp Khí Chuột Phải"
rarity: "epic"
tier: "4"
baseMaterial: "minecraft:warped_fungus_on_a_stick"
stackSize: 1
cooldown: 14.0
ability:
  name: "Xả Lò Hạt Nhân 1.0s (14s CD)"
  trigger: "Chuột Phải"
  description: "Chuột Phải (14s CD): tụ áp suất 1.0s rồi nổ Sóng Nguyên Tử 5b (+8.0 Phép + Weakness I 4s) — đánh đổi tự dính Quá Nhiệt (Wither I + Slow I 2s)!"
flavor: "❝ Năng lượng hủy diệt luôn đòi cái giá từ chính người khai hỏa. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Tremorzilla"
    sourceId: "boss-tremorzilla"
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
  - "boss-tremorzilla"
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
**Lõi Phản Ứng Sơ Khai Tremor** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Lõi Phóng Xạ (14s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
