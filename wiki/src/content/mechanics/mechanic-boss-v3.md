---
id: "mechanic-boss-v3"
title: "Cơ Chế Boss V3, Scaling V1 & Đóng Góp"
slug: "mechanics/boss-v3"
type: "mechanic"
description: "Toàn bộ 20 Boss chạy thuần Datapack Boss Engine (`dp_boss/*`) kết hợp Minimal Kernel đồng bộ Phase Gate, Parry, Scaling V1 và Fatigue 24h UTC."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "hybrid"
origin: "trip-monogatari"
icon: "/assets/bosses/luxtructosaurus.png"
pixelArt: false
systemOwner: "hybrid"
keyStats:
  - label: "Ngưỡng Phase"
    value: "65% / 45% / 35% HP"
  - label: "Đóng góp tối thiểu"
    value: "≥10% & ≥25đ"
  - label: "World Boss Solo"
    value: "×0.75 HP · ×0.85 DMG"
commands:
  - command: "/tmtest"
    role: "QA / Admin"
    description: "Dịch tới Đền thật, spawn nhanh, xem VFX và dọn dẹp Boss."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "guide-boss-combat-tier"
  - "boss-luxtructosaurus"
  - "boss-tremorzilla"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Đường Cong Scaling Giảm Dần V1 (STATUS.md B3)
`HP_final = HP_base × (1 + a × (min(N, 10) − 1)^b)`
- `MINI_BOSS`: `a=0.35, b=0.70, k_dmg=0.06` (trần `+36%`)
- `DUNGEON_BOSS`: `a=0.50, b=0.72, k_dmg=0.08` (trần `+48%`)
- `RAID_BOSS`: `a=0.55, b=0.72, k_dmg=0.08` (trần `+48%`)
- `WORLD_BOSS`: `a=0.65, b=0.75, k_dmg=0.08` (trần `+48%`; **Solo N=1**: `×0.75 HP`, `×0.85 DMG`)

## Multi-Role Contribution (`BossContributionTracker`)
- `damage-weight`: `1.0`
- `heal-weight`: `0.65` (cap `35%` BaseHP, khóa self-damage `4000ms`)
- `mitigation-weight`: `0.55` (cap `30%` BaseHP)

## Boss Fatigue 24h UTC
- Lần 1–2: 100% thưởng
- Lần 3–4: giảm 50% EXP
- Lần 5+: giảm 50% Trophy & 75% EXP
