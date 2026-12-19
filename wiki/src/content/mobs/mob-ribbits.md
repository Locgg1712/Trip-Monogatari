---
id: "mob-ribbits"
title: "Ếch Làng Đầm Lầy (Ribbits — 5 Nghề)"
slug: "mobs/ribbits"
type: "mob"
description: "Nitwit tụ Ban Nhạc 4 nhạc cụ (Guitar, Bongo, Sáo trúc, Cello)."
category:
  - "entities"
  - "mobs"
tags:
  - "mob"
  - "passive"
  - "vanilla-client"
origin: "trip-monogatari"
icon: "/assets/wildlife/ribbit_merchant.png"
image: "/assets/wildlife/ribbit_merchant.png"
pixelArt: false
entityId: "trip_monogatari:ribbit"
hostility: "passive"
spawnLocations:
  - "Swamp / Mangrove Swamp (ribbit_swamp_village.nbt)"
taming: "Shift + Amethyst Shard (đổi nhà)"
rigInfo: "8 .bbmodel / 33 khớp / 9 đạo cụ 128×128"
abilities:
  - "Nitwit tụ Ban Nhạc 4 nhạc cụ (Guitar, Bongo, Sáo trúc, Cello)."
  - "Merchant & Fisherman giao dịch Amethyst Shard (kèm Maraca)."
  - "Gardener tưới cây; Sorcerer ban buff."
  - "Tự bung Ô Lá Sen hoặc Ô Hoa Cúc (Slow Falling) khi mưa/rơi."
drops:
  - itemId: "item-ribbit-maraca"
    label: "Xúc Xắc Nhạc Ếch (Maraca)"
    note: "Mua từ Merchant: 3 Amethyst Shard"
    icon: "/assets/icons/wildlife/ribbit_maraca.png"
gallery:
  - src: "/assets/wildlife/ribbit_nitwit.png"
    caption: "Nitwit — Nhạc Công 4 Nhạc Cụ"
    alt: "Nitwit — Nhạc Công 4 Nhạc Cụ"
    kind: "render"
    version: "26.3"
  - src: "/assets/wildlife/ribbit_merchant.png"
    caption: "Merchant — Thương Nhân (Balo Chi Tiết)"
    alt: "Merchant — Thương Nhân (Balo Chi Tiết)"
    kind: "render"
    version: "26.3"
  - src: "/assets/wildlife/ribbit_fisherman.png"
    caption: "Fisherman — Ngư Dân"
    alt: "Fisherman — Ngư Dân"
    kind: "render"
    version: "26.3"
  - src: "/assets/wildlife/ribbit_gardener.png"
    caption: "Gardener — Làm Vườn (Mũ Cói)"
    alt: "Gardener — Làm Vườn (Mũ Cói)"
    kind: "render"
    version: "26.3"
  - src: "/assets/wildlife/ribbit_sorcerer.png"
    caption: "Sorcerer — Phù Thủy (Mũ Phù Thủy)"
    alt: "Sorcerer — Phù Thủy (Mũ Phù Thủy)"
    kind: "render"
    version: "26.3"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "structure-ribbit-village"
  - "item-ribbit-maraca"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
Sinh vật xuất hiện tại **Swamp / Mangrove Swamp (ribbit_swamp_village.nbt)** với rig tối ưu cho server 6 GB RAM / 2–5 người chơi (ngủ đông animation ngoài 28 block, không dùng BetterModel/MythicMobs).
