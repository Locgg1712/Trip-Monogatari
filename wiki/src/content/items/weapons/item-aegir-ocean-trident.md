---
id: "item-aegir-ocean-trident"
title: "Đinh Ba Hải Thần Aegir (3D)"
slug: "items/weapons/aegir-ocean-trident"
type: "item"
description: "Vũ Khí Tier 4 — Chế tạo 3×3 hoặc rơi 20% từ Hullbreaker — mạnh nhất khi giao chiến dưới nước/mưa!"
summary: "Vũ Khí · Tier 4"
category:
  - "items"
  - "weapons"
  - "combat"
tags:
  - "boss-reward-v2"
  - "weapon"
  - "tier-4"
origin: "trip-monogatari"
aliases:
  - "aegir_ocean_trident"
  - "trip_monogatari:ranged/aegir_trident"
icon: "/assets/weapons/aegir_ocean_trident.png"
itemId: "trip_monogatari:item/weapon/aegir_ocean_trident"
itemCategory: "Vũ Khí"
rarity: "epic"
tier: "4"
baseMaterial: "minecraft:trident"
stackSize: 1
stats:
  damage: 8.5
  attackSpeed: 1.1
ability:
  name: "Áp Suất Hải Thần"
  trigger: "Thủy Áp & Nước (4s CD)"
  description: "Sidegrade Sandstorm Trident (4s CD): +2.5 Phép (+2.0 thêm nếu bạn/mục tiêu đang chạm nước hoặc trời mưa!) & ban Dolphin's Grace + Conduit Power (4s)."
flavor: "❝ Nơi có đại dương và cơn mưa, áp suất của Aegir sẽ nghiền nát mọi giáp sắt. ❞"
obtaining:
  - method: "Bàn Chế Tạo 3×3"
    description: "Chế tạo trực tiếp theo công thức bên trên."
    chance: "100%"
craftGrid:
  - id: "minecraft:prismarine_crystals"
    name: "Tinh Thể Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#2dd4bf"
    short: "TT"
  - id: "minecraft:heart_of_the_sea"
    name: "Trái Tim Đại Dương"
    icon: "/assets/icons/eyes/guardian_eye.png"
    color: "#06b6d4"
    short: "TT"
  - id: "minecraft:prismarine_crystals"
    name: "Tinh Thể Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#2dd4bf"
    short: "TT"
  - id: "minecraft:diamond"
    name: "Kim Cương"
    icon: "/assets/mc/diamond.png"
    color: "#38bdf8"
    short: "KC"
  - id: "minecraft:trident"
    name: "Đinh Ba"
    icon: "/assets/stellarity/sandstorm_trident.png"
    color: "#38bdf8"
    short: "ĐB"
  - id: "minecraft:diamond"
    name: "Kim Cương"
    icon: "/assets/mc/diamond.png"
    color: "#38bdf8"
    short: "KC"
  - id: "minecraft:prismarine_crystals"
    name: "Tinh Thể Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#2dd4bf"
    short: "TT"
  - id: "minecraft:heart_of_the_sea"
    name: "Trái Tim Đại Dương"
    icon: "/assets/icons/eyes/guardian_eye.png"
    color: "#06b6d4"
    short: "TT"
  - id: "minecraft:prismarine_crystals"
    name: "Tinh Thể Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#2dd4bf"
    short: "TT"
craftNote: "Có thể chế tạo trực tiếp hoặc rơi 20% từ Boss tương ứng."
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
**Đinh Ba Hải Thần Aegir (3D)** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Đinh Ba Thủy Áp). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
