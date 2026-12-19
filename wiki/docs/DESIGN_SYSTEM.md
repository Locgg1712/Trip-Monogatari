# Design System — Trip Monogatari Wiki

- **Design Tokens:** Khai báo tập trung tại `src/styles/tokens.css` (Light mode mặc định) và `src/styles/themes.css` (`[data-theme='dark']`, không dùng `filter: invert`).
- **Layout Responsive:**
  - Desktop (`> 1180px`): 3 cột (`Sidebar 248px | Article | Infobox 292px`, max `1440px`).
  - Tablet (`≤ 1180px`): Sidebar dạng drawer, Infobox chuyển lên trên nội dung.
  - Mobile (`≤ 768px`): 1 cột, header rút gọn, bảng cuộn ngang.
- **Accessibility:** Semantic HTML, skip link, focus-visible ring, alt text bắt buộc cho ảnh gallery, tôn trọng `prefers-reduced-motion`.
- **Pixel Art:** Dùng class `.px-icon` (`image-rendering: pixelated`) cho icon Minecraft/item 16×16.
