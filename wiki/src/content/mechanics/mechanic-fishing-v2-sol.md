---
id: "mechanic-fishing-v2-sol"
title: "Câu Cá Tương Tác V2 (40 Loài) & SOL: Carrot"
slug: "mechanics/fishing-v2-sol"
type: "mechanic"
description: "28 loài cá Trip + 12 loài Cá Hư Không Stellarity = 40 loài cá, Minigame kéo dây ActionBar và 40 món SOL: Carrot thưởng EXP thuần túy."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "datapack"
origin: "trip-monogatari"
icon: "/assets/icons/rods/neptunium_fishing_rod.png"
pixelArt: true
systemOwner: "datapack"
keyStats:
  - label: "Tổng loài cá"
    value: "40 (28 Trip + 12 End)"
  - label: "Kích thước động"
    value: "18–240 cm"
  - label: "SOL: Carrot"
    value: "40 món (+EXP, 0 cộng HP)"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "item-rod-neptunium-fishing-rod"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Quy Tắc Sưu Tầm Ẩm Thực (SOL: Carrot)
- **Không còn cộng máu tối đa** từ hệ thống ẩm thực.
- 40 món (`24` Vanilla + `16` cá Trip đầu) là mục tiêu sưu tầm Lifestyle thuần túy: `+40 EXP` mỗi 4 món (`+200 EXP` ở mốc `40/40`).

## Câu Cá Tương Tác V2
- 8 hồ Biome × Độ sâu × Thời tiết × Ngày/Đêm, 4 bậc độ hiếm, 3 Rương Kho Báu & Sổ Tay Kỷ Lục Câu Cá (`fishing_journal`).
- Giữ nguyên 12 loài Cá Hư Không của **Stellarity 6.0.1** ở The End nhờ guard `dim/is_end`.
