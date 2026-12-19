# Đóng Góp & Quy Trình Kiểm Tra

## Cập nhật dữ liệu tự động
Từ thư mục gốc repo:
```powershell
python tools/build_wiki.py
```

## Chạy kiểm tra cục bộ
```powershell
cd wiki
npm run typecheck
npm test
npm run build
```

Pipeline `npm run build` tự động chạy:
1. `validate-content.ts` — kiểm tra Zod schema, trùng ID/slug, category hợp lệ.
2. `validate-links.ts` — kiểm tra toàn bộ `related`, `articleId` công thức và liên kết Markdown nội bộ.
3. `check-assets.ts` — kiểm tra tồn tại file ảnh dưới `public/`, alt text và chặn đường dẫn tuyệt đối máy cá nhân.
4. `generate-index.ts` — tạo chỉ mục dự phòng dev.
5. `astro build` — sinh HTML tĩnh vào `wiki/dist/`.
6. `pagefind --site dist` — tạo chỉ mục tìm kiếm toàn văn.
