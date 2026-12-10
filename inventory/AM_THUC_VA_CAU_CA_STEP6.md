# BƯỚC 6 — ĂN ĐA DẠNG (`SOL: CARROT`) & 28 LOÀI CÁ 3 CHIỀU KHÔNG GIAN + VFX DUNG NHAM

> **Tương thích 100% `Crop & Kettle v1.4` & `Stellarity 6.0.1`** (0 đè bảng loot câu cá vanilla/Stellarity, 0 polling cho SOL).  
> **Xem trước 16 Loài Cá & 4 Cần Câu Art gốc:** [preview_step6_fishing.png](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/preview_step6_fishing.png)

## 1. Hệ thống Sưu Tầm Ẩm Thực (`SOL: Carrot` — Zero-Tick Lifestyle/Collection)
- Theo dõi **40 món ăn khác nhau** (**24 món Vanilla + 16 loài Cá đặc sản**) bằng advancement `minecraft:consume_item` (0 lag TPS).
- **Đã bỏ cơ chế ăn đủ món để tăng máu tối đa (`sol_hearts`):** hàm `sol/apply_hearts` tự động gỡ bỏ `trip_monogatari:sol_hearts` nếu có và chuyển thành mốc sưu tầm Lifestyle thuần túy (mỗi **4 món ăn mới** thưởng `+40 EXP`, mốc `40/40` thưởng `+200 EXP`).
- Nhờ bỏ cộng máu từ ăn uống, **6 ô phụ kiện `/trip curios` cũng đã mở trần không giới hạn Máu tối đa & Sát thương**.

## 2. 28 Loài Cá & 5 Cần Câu Trên 3 Chiều Không Gian
- **Overworld (`Aquaculture 2` — 10 loài Cá đặc sản):**
  - Sông / Rừng / Đồng bằng: `brown_trout`, `rainbow_trout`, `smallmouth_bass`, `catfish`
  - Rừng rậm / Đầm lầy: `arapaima`, `piranha`, `gar`
  - Đại dương / Băng: `tuna`, `atlantic_halibut`, `pink_salmon`
- **The Nether (`Nether Depths Upgrade` — 6 loài Cá Dung Nham có buff & VFX chuẩn Stellarity):**
  - Loài cá: `blazefish` *(Kháng Lửa 45s)*, `searing_cod`, `glowdine` *(Nhìn Đêm 45s)*, `magmacubefish` *(Sức Mạnh 30s)*, `obsidianfish` *(Kháng Sát Thương 30s)*, `soulsucker` *(Tốc Độ II 30s)*.
  - **VFX Câu Dung Nham Nether:** Thả phao `lava_fishing_rod` trực tiếp xuống hồ Lava (`chống cháy phao`) → trước khi cá cắn 3 giây xuất hiện **vệt bọt lửa & hạt cam ngoằn ngoèo lao vào phao** kèm tiếng dung nham sôi dồn dập → lúc kéo cá tạo **sóng nổ dung nham 360°** (khớp phong cách câu Hư Không của Stellarity)!
- **The End (`Stellarity 6.0.1 Void Fishing` — 12 loài Cá Hư Không + `Fisher of Voids`):**
  - Sử dụng trực tiếp hệ thống Void Fishing nguyên bản của `Stellarity 6.0.1` tại The End (không ghi đè namespace `stellarity:*`).
- **5 Cần Câu (đủ model khi thu/thả cần `fishing_rod/cast`):**
  - Trip Monogatari (`4 cần`): `iron_fishing_rod`, `diamond_fishing_rod`, `neptunium_fishing_rod` *(+4 Luck, 65% cá đặc sản)*, **`lava_fishing_rod`** *(câu trực tiếp trong hồ Lava Nether)*.
  - Stellarity 6.0.1 (`1 cần`): **`Fisher of Voids`** *(cần câu Hư Không tại The End)*.
