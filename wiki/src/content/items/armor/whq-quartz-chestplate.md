---
id: "whq-quartz-chestplate"
title: "Quartz Giáp Ngực"
slug: "items/armor/whq-quartz-chestplate"
type: "item"
description: "Mảnh giáp thuộc bộ Quartz V2 (nâng từ Netherite trên Bàn Tế Rèn 3D). Full bộ: 20 Armor / 12 Toughness / 40% KB."
summary: "Giáp WHQ V2 · Nhánh Quartz"
category:
  - "items"
  - "armor"
tags:
  - "whq-v2"
  - "quartz"
  - "armor"
  - "native-equipment"
origin: "trip-monogatari"
icon: "/assets/icons/whq/quartz_chestplate.png"
pixelArt: true
itemId: "trip_monogatari:whq/quartz_chestplate"
itemCategory: "Giáp Quartz V2"
rarity: "epic"
stackSize: 1
stats:
  armor: 8
  toughness: 3
  knockbackResistance: 0.1
ability:
  name: "Set Bonus Quartz (2/4 & 4/4)"
  trigger: "Mặc đủ 2 hoặc 4 mảnh"
  description: "2/4: Crystal Charge (tối đa 2 tầng, ICD 1s). 4/4: Crystal Charge (3 tầng) + Prismatic Pulse (3.5b/12s)."
obtaining:
  - method: "Bàn Tế Rèn 3D"
    description: "Nâng cấp từ giáp Netherite tương ứng + Prismatic Core + Prismatic Smithing Template (giữ 100% Phù Phép)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-whq-v2"
  - "block-forge-altar"
  - "whq-quartz-core"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "tools/build_whq_equipment.py"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Ngoại Hình Zero-Shader
Sử dụng cơ chế native MC 26.3 `equipment/quartz.json` — không cần OptiFine, không cần shader.

## Quy Tắc An Toàn
- Toàn bộ 3 nhánh có chỉ số giáp đồng nhất **20 Armor / 12 Toughness / 40% KB Resistance**.
- Khóa không cho nâng cấp chéo lên nhánh trang bị Stellarity.
