---
id: "recipe-xp-tome"
title: "Công Thức: Kinh Nghiệm Thư (XP Tome)"
slug: "recipes/xp-tome"
type: "recipe"
description: "Chế tạo Kinh Nghiệm Thư (XP Tome) tại Bàn Chế Tạo 3×3 (tự động mở khóa trong Sách Công Thức)."
category:
  - "crafting"
tags:
  - "recipe"
  - "crafting-table"
origin: "trip-monogatari"
icon: "/assets/icons/mod_wave1/xp_tome.png"
pixelArt: true
recipeId: "trip_monogatari:mod_wave1_xp_tome"
recipeType: "crafting"
station: "Bàn Chế Tạo 3×3 (Crafting Table)"
isCustomStation: false
ingredients:
  - itemId: "minecraft:ender_pearl"
    label: "Ngọc Ender"
    count: 4
  - itemId: "minecraft:book"
    label: "Sách"
    count: 1
result:
  itemId: "trip_monogatari:xp_tome"
  label: "Kinh Nghiệm Thư (XP Tome)"
  count: 1
  icon: "/assets/icons/mod_wave1/xp_tome.png"
grid:
  - null
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - null
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:book"
    name: "Sách"
    icon: "/assets/mc/book.png"
    color: "#b45309"
    short: "S"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - null
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - null
conditions:
  - "Tự động mở khóa trong Sách Công Thức (nút xanh) của Bàn Chế Tạo 3×3."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "item-xp-tome"
  - "mechanic-mod-waves"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Công Dụng
Lưu trữ điểm kinh nghiệm (EXP) an toàn trước khi vào trận Boss khó để không bị mất trắng cấp độ khi tử vong.

## Cách Xem Trong Game
Mở **Bàn Chế Tạo 3×3**, bấm biểu tượng **Sách Công Thức (màu xanh lá)** — toàn bộ 36 công thức đặc sản Trip Monogatari đều được tự động mở khóa cho mọi người chơi ngay khi vào thế giới.
