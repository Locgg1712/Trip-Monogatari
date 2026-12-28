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

## Duyệt nội dung trước khi xuất bản

- Chỉnh trực tiếp hướng dẫn tân thủ và Tứ Nguyên Tố trong `wiki/src/content/`. Hai bài này dùng kết quả chơi thử trên Paper.
- Trình đồng bộ thêm bài mới, giữ nguyên bài đang có và ghi các bản khác nội dung vào thư mục `out/wiki-review-*` in ra ở dòng `[REVIEW]`. So sánh từng bản với bài cùng đường dẫn trong `wiki/src/content/` rồi đưa phần đã kiểm chứng vào bài chính. Các bản nháp không tự xuất bản.
- Dùng `npm run build` trong `wiki/` để kiểm tra cả liên kết sau khi dựng HTML dưới đường dẫn GitHub Pages. Kiểm tra này chỉ xét URL nội bộ, không kiểm tra URL ngoài và vị trí neo trong trang.
