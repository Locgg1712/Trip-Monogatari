---
id: "technical-quy-chuan-bien-tap"
title: "Quy Chuẩn Biên Tập & Đóng Góp Wiki"
slug: "technical/quy-chuan-bien-tap"
type: "guide"
description: "Hướng dẫn thêm/cập nhật bài viết Markdown theo Content Schema và quy trình kiểm tra tự động."
category:
  - "technical"
tags:
  - "contributing"
  - "schema"
  - "validation"
origin: "trip-monogatari"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "technical-changelog"
sources:
  - title: "wiki/docs/CONTENT_GUIDELINES.md"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Nguyên Tắc Không Được Phá Vỡ
1. **Không tự bịa thông số game:** Mọi số liệu HP, DMG, drop rate, recipe phải xuất phát từ mã nguồn hoặc `STATUS.md`.
2. **Tách rõ nguồn gốc (`origin`):** Phân biệt `trip-monogatari`, `stellarity`, `incendium`, `terralith`, `dnt`, `structory`, `vanilla`.
3. **Không đưa bài `draft`/`review` ra trang công khai:** Chỉ `published` và `deprecated` được render.
4. **Chạy validation trước khi PR / push:**
   ```bash
   cd wiki
   npm run typecheck
   npm test
   npm run build
   ```
5. Nếu cập nhật dữ liệu từ builder Python, hãy chạy `python tools/build_wiki.py` từ thư mục gốc để đồng bộ toàn bộ bài viết.
