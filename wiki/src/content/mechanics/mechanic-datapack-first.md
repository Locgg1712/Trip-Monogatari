---
id: "mechanic-datapack-first"
title: "Kiến Trúc Datapack-First & Zero-Shader"
slug: "mechanics/datapack-first"
type: "mechanic"
description: "Mọi gameplay chạy trên Datapack 26.3 + 1 Resource Pack Zero-Shader duy nhất. Đã gỡ vĩnh viễn BetterModel, MythicMobs và Oraxen."
category:
  - "mechanics"
  - "getting-started"
tags:
  - "mechanic"
  - "datapack"
origin: "trip-monogatari"
icon: "/assets/icons/whq_codex.png"
pixelArt: true
systemOwner: "datapack"
keyStats:
  - label: "Resource Pack"
    value: "5837 files · 20.49 MB"
  - label: "File Shader"
    value: "0 (tuyệt đối)"
  - label: "JUnit 5 Tests"
    value: "86/86 PASS (JDK 25)"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "guide-cai-dat-paper-26-3"
  - "technical-danh-muc-datapack"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Thứ Tự Ưu Tiên Công Nghệ
1. **Vanilla Datapack (MC 26.3):** functions, macros, predicates, zero-tick advancements, loot tables, dialogs, worldgen.
2. **Unified Zero-Shader Resource Pack:** SHA-1 `e8293a65df25a76cf0513e7913e28f4ff92a6a78` — lọc sạch 100% file shader.
3. **Display / Interaction Entities:** `marker`, `interaction`, `item_display`.
4. **Minimal Kernel (`TripMonogatariCore`):** Chỉ giữ các ngoại lệ kỹ thuật đã đăng ký trong `.ai/PLUGIN_EXCEPTION_REGISTER.md` (`CustomItemCraftGuard`, `BackpackManager`, `CuriosGuiManager`, `SpiritProfileManager`, `BossHitboxBridgeListener`, synchronous Phase Gate / contribution / `-10%` Soul Decay heal hook, `QuirkyWildlifeManager`).

## Đã Gỡ Vĩnh Viễn
`BetterModel 3.8`, `MythicMobs 5.14`, `Oraxen` đã bị gỡ hoàn toàn. `GravesX` được giữ nguyên là plugin ngoài phạm vi chuyển đổi.
