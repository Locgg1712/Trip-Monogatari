# Sổ tay pixel cho phong cách Vanilla+

Các quy tắc dưới đây là gợi ý cho mob theo phong cách vanilla. Có thể đổi mật độ, palette và khuôn mặt theo thiết kế. Dùng [bảng kiểm chung](quality.md) để ghi nhận kết quả.

## 1. Tham khảo tỷ lệ

Chọn một hoặc hai sinh vật để so tỷ lệ khối và độ rõ ở cự ly chơi. Dựng nhân vật nguyên bản hoặc điều chỉnh tài sản có quyền sử dụng. Tránh sao chép chi tiết nhận diện từ tác phẩm khác.

| Loại sinh vật / Boss | Mob Vanilla chuẩn nên học theo |
|---|---|
| Vua / Hiệp sĩ / Người giáp nặng | `Player Skin (64×64)`, `Iron Golem`, `Pillager`, `Vindicator`, `Piglin Brute` |
| Thú to / Quái thú 4 chân | `Ravager`, `Hoglin`, `Polar Bear` |
| Quái hầm ngục / Xương chúa | `Warden`, `Skeleton`, `Wither Skeleton` |
| Rồng / Quỷ có cánh | `Ender Dragon`, `Phantom`, `Vex` |
| Rắn / Thủy quái dài | `Elder Guardian`, `Silverfish`, `Ender Dragon` (đuôi) |
| Pháp sư / Phù thủy | `Evoker`, `Witch`, `Illusioner` |
| Quái Nether / Lửa | `Blaze`, `Ghast`, `Magma Cube`, `Piglin` |

---

## 2. Bảng màu 4 tông chuẩn Minecraft (Ramp: Tối → Sáng)

Thử một dải bốn tông cho mỗi vật liệu.

| Chất liệu | Tối (1) | Tối vừa (2) | Sáng vừa (3) | Sáng (4) |
|---|---|---|---|---|
| Đá / Deepslate | `#2b2d33` | `#3d4048` | `#575b66` | `#767b88` |
| Thép / Giáp | `#3a4150` | `#566073` | `#7d8aa0` | `#a9b6c9` |
| Xương | `#8a7f6a` | `#b5aa94` | `#d8d0bb` | `#efe9d8` |
| Vàng | `#7a5a14` | `#b58a1f` | `#e0b73a` | `#f7dc7a` |
| Nether Brick | `#2a1216` | `#3e1b20` | `#5a2a2e` | `#7a3a3c` |
| Dung nham *(emissive)* | `#a8350f` | `#d9561a` | `#f58a2a` | `#ffd25a` |
| Vải đỏ | `#4a1115` | `#7a1a22` | `#a82a30` | `#cf4a4a` |
| Vải tím *(Ender)* | `#1e1736` | `#33265a` | `#4e3a86` | `#7a5fc0` |
| Prismarine / Băng | `#1f4a58` | `#2f7a85` | `#4fb0aa` | `#9be3d6` |
| Độc / Acid *(emissive)* | `#2a5a1c` | `#47a02e` | `#7fe05a` | `#c4ff9a` |
| Da / Lông | `#3a2616` | `#58391f` | `#7a5430` | `#9c7448` |

**Quy tắc phối 60–30–10:**
- **60%** màu nền trung tính (đá / thép / da), **30%** màu phụ (vải / vàng / xương), **10%** màu nhấn emissive.
- Màu phát sáng chỉ đặt ở nơi hút mắt: **mắt, lõi ngực, mạch vũ khí**. Không dùng quá 2 màu bão hòa cao cùng lúc.

---

## 3. Công thức vẽ Texture trên lưới Pixel 1:1 (Không Noise, Không Caro!)

- **Mật độ chuẩn:** Ưu tiên **1:1 texel density** (`1 px = 1 đơn vị Blockbench`) với UV riêng từng mặt (hoặc chuẩn `64×64` cho mob người / Mini-Boss, `128×128` cho Boss lớn).
- **Đá / Deepslate:** Nền tông 2–3, rải 8–12% pixel tông 1 và 8–12% tông 4 thành **cụm 1–3 px không đều**; thêm 1 vết nứt 3–5 px chéo.
- **Giáp thép:** Viền trên **1px sáng nhất (tông 4)**, viền dưới **1px tối nhất (tông 1)**, giữa tông 2–3; thêm đinh tán (`1 px sáng + 1 px tối` cạnh nhau).
- **Xương:** Nền tông 3, dải dọc tông 2 ở 1/4 bên phải, đầu xương tông 4, vài chấm nứt tông 1.
- **Vải / Áo choàng:** Sọc dọc **1px xen kẽ tông 2 & 3** (không vẽ caro); mép dưới rách bằng các cột pixel dài ngắn không đều.
- **Da / Lông:** Nền tông 2, chấm tông 1 & 3 rải **theo chiều dọc** (lông chảy xuống), không rải noise ngẫu nhiên đồng đều.
- **Dung nham / Năng lượng:** Nền tối + vài mạch **1px uốn góc vuông** (không cong mượt), tâm mạch sáng nhất.
- **Vảy / Giáp rồng:** Gạch so le `2×2`, hàng trên sáng hơn hàng dưới.
- **Cánh dơi:** Màng tông 2–3 đơn sắc + 1–2 đường gân 1px tông 1 (không caro, không sọc dày).

---

## 4. Khuôn mặt & Shading chuẩn Minecraft

- **Mặt tối giản:** Chỉ gồm **2 mắt + mũi/mõm + miệng/râu**.
- **Mắt chuẩn MC:** `2×1 px` hoặc `2×2 px` phát sáng (`emissive`), cách nhau `2 px`, tùy chọn 1 px sáng góc — không vẽ tròng/đồng tử kiểu hoạt hình.
- **Lông mày / Răng:** Lông mày = 1 hàng pixel tối nghiêng 1 bậc; răng = 1 hàng pixel trắng/ngà xen kẽ cao-thấp trên nền tối.
- **Shading kiểu MC:** Minecraft đã tự đổ bóng theo hướng mặt — **không bake AO nặng**, **không vẽ viền đen quanh mọi khối**, chỉ dùng **1px bóng nhẹ ở cạnh dưới/phải** để tách khối.

---

## 5. Chuẩn Humanoid / Vua / Hiệp sĩ Skin Minecraft (`64×64`)

Khi dựng Boss/Mini-Boss dạng người (VD: `Fair Challenger / Fallen King`, `Witch Sisters`, `Necromancer`, `Samurai`):
1. Dùng đúng cấu trúc **Skin Minecraft 2 lớp** (`10–20` cube sạch thay vì `50+` khối vụn!):
   - `head` (`8×8×8`) + lớp mũ/vương miện (`inflate: 0.5` hoặc vành vương miện 1px chuẩn).
   - `body` (`8×12×4`) + lớp giáp ngoài (`inflate: 0.5`) — vẽ toàn bộ huy hiệu, đai lưng, đường viền trực tiếp bằng **pixel-art 1:1**.
   - `left_arm` / `right_arm` (`4×12×4` + tay áo `inflate: 0.5`).
   - `left_leg` / `right_leg` (`4×12×4` + giáp chân `inflate: 0.5`).
   - Áo choàng phẳng **1px dày (`10×16×1`)** + vũ khí pixel-art phẳng (`1px` lưỡi sắc nét như item Minecraft thực thụ).
2. Có thể tăng scale nhẹ `1.1–1.25×` cho Mini-Boss để tạo uy thế nhưng vẫn giữ nguyên tỷ lệ khối vuông đặc trưng của Minecraft.

---
