---
id: "guide-cai-dat-paper-26-3"
title: "Cài Đặt Server Paper 26.3 & Vận Hành"
slug: "guides/cai-dat-server-paper-26-3"
type: "guide"
description: "Yêu cầu hạ tầng, cấu hình Resource Pack Zero-Shader và lưu ý vận hành cho admin server."
category:
  - "getting-started"
  - "guides"
  - "technical"
tags:
  - "guide"
  - "admin"
  - "server"
  - "paper-26-3"
origin: "trip-monogatari"
difficulty: "admin"
keyStats:
  - label: "Runtime"
    value: "PaperMC 26.3 / Java 25 LTS"
  - label: "RAM khuyến nghị"
    value: "6–8 GB"
  - label: "Datapacks"
    value: "31 ZIP"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-datapack-first"
  - "technical-danh-muc-datapack"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Yêu Cầu Hạ Tầng (STATUS.md E1–E2)
- **Server:** PaperMC **26.3**, **Java 25 LTS**.
- **RAM:** khuyến nghị **6–8 GB** cho 31 datapack và 22 rig 3D Boss Datapack.
- **Pre-gen:** nên chạy `Chunky` bán kính `2000–3000` block Overworld trước khi mở server.

## Gắn Resource Pack Zero-Shader
Upload `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` (20.49 MB · 5837 files) lên HTTPS tĩnh và điền vào `server.properties`:
```properties
resource-pack=https://<url-cua-ban>/trip_monogatari_unified_rp_26_3.zip
resource-pack-sha1=bd986438d020da9b3037525fdb343c43787587bf
```

## Bảo Mật & Plugin Hạ Tầng
- Khuyến nghị cài **`LuckPerms`** và **`spark`** để phân quyền và đo MSPT.
- Nếu đặt `online-mode=false`, **bắt buộc** cài thêm plugin xác thực đăng nhập (`AuthMeReloaded` hoặc `nLogin`).
- **Không** cài lại `BetterModel`, `MythicMobs` hay `Oraxen` — toàn bộ Boss đã chạy 100% Datapack.
