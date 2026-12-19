# Kiến Trúc Wiki — Trip Monogatari

Wiki được xây dựng theo mô hình **Static-first, Content-driven Minecraft Wiki Engine** (định hướng trải nghiệm bách khoa toàn thư Prismatic Shards / Stellarity):

- **Framework:** Astro 5 (`output: static`, `base: '/Trip-Monogatari'`)
- **Ngôn ngữ & Schema:** TypeScript strict + Zod discriminated union (`src/lib/validation.ts` & `src/content.config.ts`)
- **Nội dung:** 100% Markdown/MDX trong `src/content/` — sinh tự động từ mã nguồn bằng `python tools/build_wiki.py` (`tools/sync_wiki_content.py`)
- **Tìm kiếm:** Pagefind lập chỉ mục HTML tĩnh sau build (`dist/pagefind/`), kèm `public/search-fallback.json` dự phòng khi chạy dev
- **Hosting:** GitHub Pages qua `.github/workflows/deploy-wiki.yml`
