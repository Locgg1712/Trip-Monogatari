---
id: "recipe-class-codex"
title: "Công Thức: Sổ Chức Nghiệp (5 Phái)"
slug: "recipes/class-codex"
type: "recipe"
description: "Chế tạo Sổ Chức Nghiệp (5 Phái) tại Bàn Chế Tạo 3×3 (tự động mở khóa trong Sách Công Thức)."
category:
  - "crafting"
tags:
  - "recipe"
  - "crafting-table"
origin: "trip-monogatari"
icon: "/assets/icons/class_codex.png"
pixelArt: true
recipeId: "trip_monogatari:class_codex"
recipeType: "crafting"
station: "Bàn Chế Tạo 3×3 (Crafting Table)"
isCustomStation: false
ingredients:
  - itemId: "minecraft:book"
    label: "Sách"
    count: 1
  - itemId: "minecraft:iron_ingot"
    label: "Thỏi Sắt"
    count: 1
  - itemId: "minecraft:feather"
    label: "Lông Vũ"
    count: 1
result:
  itemId: "trip_monogatari:class_codex"
  label: "Sổ Chức Nghiệp (5 Phái)"
  count: 1
  icon: "/assets/icons/class_codex.png"
grid:
  - id: "minecraft:book"
    name: "Sách"
    icon: "/assets/mc/book.png"
    color: "#b45309"
    short: "S"
  - id: "minecraft:iron_ingot"
    name: "Thỏi Sắt"
    icon: "/assets/mc/iron_ingot.png"
    color: "#e2e8f0"
    short: "TS"
  - id: "minecraft:feather"
    name: "Lông Vũ"
    icon: "/assets/mc/feather.png"
    color: "#f8fafc"
    short: "LV"
  - null
  - null
  - null
  - null
  - null
  - null
conditions:
  - "Tự động mở khóa trong Sách Công Thức (nút xanh) của Bàn Chế Tạo 3×3."
  - "Không cần xếp đúng vị trí (Shapeless — đặt đủ nguyên liệu vào ô bất kỳ)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-5-classes"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Công Dụng
Mở bảng chọn 1 trong 5 Chức Nghiệp (Kiếm Sĩ, Pháp Sư, Cung Thủ, Hộ Vệ, Thích Khách) và cây kỹ năng 60 nút.

## Cách Xem Trong Game
Mở **Bàn Chế Tạo 3×3**, bấm biểu tượng **Sách Công Thức (màu xanh lá)** — toàn bộ 36 công thức đặc sản Trip Monogatari đều được tự động mở khóa cho mọi người chơi ngay khi vào thế giới.
