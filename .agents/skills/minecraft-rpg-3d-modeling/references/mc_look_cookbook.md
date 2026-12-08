# MC_LOOK_COOKBOOK — Công thức "Nhìn Là Thấy Minecraft"

> Tài liệu chuẩn thẩm mỹ Minecraft thuần (Vanilla+ / Alex's Mobs / Illager Additions) tích hợp vào skill `minecraft-rpg-3d-modeling`. Tập trung vào **tỷ lệ khối gọn gàng, mật độ texel 1:1, chi tiết bằng pixel-art có chủ đích thay vì nhồi hàng trăm khối nhỏ**.

---

## 1. Quy trình bắt buộc: Tra cứu mẫu Mod gốc + Tham chiếu Mob Vanilla trước khi dựng

0. **Tra cứu tạo hình gốc trên Wiki / Web (BẮT BUỘC với mọi Boss có tên từ Mod/Modpack):** Trước khi đặt bất kỳ khối cube nào cho các Boss có sẵn danh tính (VD: *The Fell King*, *Magnetron*, *Farseer*, *Mimic*, *Boss Witch Sisters*, *Alex's Mobs/Caves*, *Cisco's RPG*), phải **tìm kiếm wiki/ảnh chụp thực tế trong Minecraft** của đúng sinh vật đó để ghi nhận chính xác: dáng người/khung xương, màu giáp/da chủ đạo, chi tiết đầu/vương miện/mũ giáp, màu mắt phát sáng và vũ khí cầm tay — sau đó tái hiện giống nhất theo thẩm mỹ Minecraft thuần!
1. Chọn **2 mob vanilla** gần nhất với ý tưởng (VD: `Iron Golem` + `Pillager` cho hiệp sĩ/vua giáp nặng; `Warden` + `Ravager` cho thú nặng).
2. Đối chiếu tỷ lệ khối, mật độ pixel (chuẩn `1 px = 1 đơn vị Blockbench`, `16 px/block`), cách vẽ mắt và điểm phát sáng của mob vanilla.
3. Chỉ **mượn cấu trúc & mức chi tiết**, không copy nguyên texture.
4. Khi hoàn thành, đặt cạnh mob vanilla trong preview: nếu trông "khác thế giới" (quá nhiều voxel vụn, quá chói, sai texel density) → quay lại chỉnh.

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

Mỗi vật liệu dùng **đúng 1 ramp 4 tông** xuyên suốt toàn bộ model:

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

## 6. Thang điểm tự chấm "MC-ness" (Bắt buộc đạt ≥ 12/16 trước khi bàn giao!)

Tự chấm `0–2` điểm cho từng tiêu chí (tối đa 16 điểm):
1. **Số cube trong ngân sách** (gọn gàng, không vụn vặt thừa thãi)
2. **Texel density đồng nhất (`1:1`, không mixel)**
3. **Silhouette đọc rõ** (tô đen 3 góc vẫn nhận ra ngay, không có cục rối, thấy rõ khe giữa tay/chân)
4. **Palette ≤ 5 màu + 1 màu nhấn emissive (60–30–10)**
5. **Texture pixel-art có chủ đích** (không noise đồng đều, không caro, không viền đen bao quanh)
6. **Mặt tối giản chuẩn MC** (mắt `2×1`/`2×2` emissive, dễ đọc)
7. **Đặt cạnh mob vanilla vẫn "cùng một thế giới"**
8. **Animation giòn, tự nhiên** (`death` nằm sấp / 4 chân duỗi trước / cánh bay thật, 0 lỗi MCP)
