# Boss V5 · Phần dựng hình

Đọc [kịch bản dev](DEV.md) và [đạo cụ của 100 chiêu](DAO_CU.md). Người dựng hình phụ trách xương, đạo cụ, đường chuyển động nhìn thấy được, màu sắc, tín hiệu âm thanh và bản xem trước. Dev giữ quyền quyết định trúng đòn. Hai bên dùng chung ID chiêu, tick và vị trí khóa. Không đưa file bbmodel vào thư mục datapack.

## Bộ mẫu đầu tiên của Lux

Bảy dự án trong [models/vfx/lux](../../models/vfx/lux) dùng định dạng Blockbench 5 Free Model, atlas pixel 64×64 nhúng sẵn. Tọa độ tính theo đơn vị Blockbench, 16 đơn vị tương ứng một khối. Mỗi file có một clip cục bộ. Tick toàn trận bằng tick đầu của đạo cụ cộng tick cục bộ. Nhân tỉ lệ gốc trong bảng đúng một lần, sau khi áp dụng clip cục bộ. Tọa độ đặt gốc trong thế giới giữ nguyên.

| Mẫu | Căn chuyển động | Mốc giao cho dev |
|---|---|---|
| lux_warning | Viền ngoài đứng yên, vòng trong co. Tâm sàn P, nhấc nhẹ để tránh trùng mặt. | t8–44. Gốc ×4. Mép tại trục chính cách tâm 14 × 4 = 56 đơn vị, tương ứng 3,5 khối. |
| lux_meteor | Xoay lõi đá quanh ba trục. Dev điều khiển tọa độ rơi theo parabol. | Gốc ×1, t20–44. Tắt khi đá chạm P, phát nổ cùng tick. |
| lux_vent | Miệng nở, cột nham dâng rồi hạ, vành đá co. | Gốc ×2. Khởi tạo ở t12, 24, 36. Đỉnh phun tại tick cục bộ 20, cao 5 khối. |
| lux_shelter | Đá nguội có viền lam trắng nhấp nhẹ. | Gốc ×2. Lặp 20t. Thay từng miệng sau 32t cục bộ. Kiểm tra che chắn bằng hộp 2,4 × 2 × 2,4 trong logic. |
| lux_fractured_sun | Vành nhật hoa quay, bốn mảnh trượt bung. | Gốc ×2, t0–40. Dựng mặt đĩa lên theo trục X, đặt sau lưng boss, không che khe né. |
| lux_uplift | Sóng tròn hở hai khe theo trục Z cục bộ, tăng bán kính. | Gốc ×1, t40–54. Khe khoảng 50° khi có đá. Bán kính giữa dải sóng đạt 14 khối tại t54. |
| lux_uplift_wide | Cùng trục và cùng tiến độ sóng, hai khe rộng khoảng 70°. | Gốc ×1, t40–54. Chọn khi thiếu đá ngay lúc khóa, giữ nguyên đến hết chiêu. |

Đây là nguồn biên tập thử. Để đưa vào game, chia xương thành part tương thích trình biên dịch trong `tools/v4_rig.py`, kiểm tra giới hạn kích thước và góc xoay khi xuất sang item model. Gộp part tĩnh, không biến từng cube thành một entity. Dùng một resource pack Zero-Shader. Chuyển động của gốc lấy từ datapack, dùng nội suy cho từng part, không dùng nhiều hạt để che lỗi lệch nhịp.

## Cách phân biệt ba tư thế Lux từ xa

- **Núi Lửa** — Trọng lượng dồn về trước, đầu gần chạm đất, chân sau bám sàn, đuôi căng thẳng. Vạch nứt khởi phát từ cằm. Âm đá nghiến sâu, hơi phụt theo ba nhịp.
- **Thiên Thạch** — Vai trái chìm, chân phải nhấc tách nền, đuôi vung ngang cân bằng. Khi dậm chân, đầu ngẩng nhìn trời. Tách rõ tiếng giẫm nhỏ và tiếng đá nổ lớn sau đó.
- **Đại Họa** — Dựng cả thân trên, hai chân trước nhấc cùng lúc, xương sườn mở, đuôi chống trụ. Nện cả hai chân đúng t40, gục đầu hồi phục. Khe trú vẫn nhìn thấy ngay khi mặt trời vỡ.

## Quy trình giao từng đợt

1. Chốt bản phác ở ba góc nhìn trước, ngang và góc người chơi dưới chân. Đặt cạnh nhau bốn khung chuẩn bị, khóa hướng, tiếp xúc và hồi. Nếu hai chiêu có cùng dáng ở khung khóa hướng thì sửa xương trụ hoặc đường chuyển động trước khi thêm hạt.
2. Dựng Lux trước, sau đó Void Worm, Tremorzilla, Hullbreaker, rồi các nhóm còn lại. Mỗi lần giao có file nguồn, tên xương, điểm neo, chiều quay, đoạn clip, biến thể vật thể và ảnh mốc tiếp xúc. Thử bản không có hạt và bản giảm âm.
3. Đối chiếu mốc với dev ở 20 TPS, sau đó kiểm tra trên Paper với Vanilla Client. Sai lệch hình so với vùng trúng mục tiêu tối đa 1 nhịp cập nhật 2t. Vật thể không xuyên mặt đất, đá không lơ lửng, tuyết hoặc nền dốc không nuốt cảnh báo.

## Tiến độ

- [x] Kịch bản và mô tả đạo cụ cho 100 ID. Có thể dựng lại hai danh mục bằng `python boss_studio/v5/render_catalog.py` từ gốc repo.
- [x] Nguồn thử bảy model Lux, gồm hai góc khe. Dựng lại bằng `python boss_studio/v5/build_props.py` với Pillow.
- [x] Biên dịch 7 đạo cụ Zero-Shader (`tools/v5_props.py`, hỗ trợ `linear` và `catmullrom`, `animate_local` cho từng miệng phun) và 8 clip thân Lux tiếp đất (`tools/v5_lux_clips.py`, `Y ≥ -0.017` BB ở 20 TPS), đóng gói thử riêng tại `out/boss_v5_lux/` (`tools/build_boss_v5_lux.py --local`).
- [x] **Đợt 2 — World Boss Titans (9 đạo cụ + 18 clip thân):** Dựng bằng `python3 boss_studio/v5/build_world_props.py` (tất cả vòng dùng `count=8`/`16` theo tập góc xoay Java) vào `models/vfx/{void_worm,tremorzilla,hullbreaker}/`, biên dịch chung với Lux qua `tools/v5_props.py` (`owner_tag=tm.v5.wprop.{boss_id}`, atlas `64×64` RGBA riêng `v5_<boss>_atlas.png`, tổng **`16` đạo cụ**) và 18 clip thân trong bộ nhớ (`tools/v5_world_boss_clips.py`, đã hiệu chỉnh dấu cánh tay `+Z` trái / `-Z` phải trên `Tremorzilla`, giới hạn ngẩng đầu `Meltdown` `+21°`, phân tách rõ `Void Worm` `CoilCrush`/`TwinGate`/`RiftCollapse` và `Hullbreaker` `AbyssalLunge`/`Breach`/`DepthCrush`), đóng gói tại `out/boss_v5_world/` (`tools/build_boss_v5_world.py --local`).
- [x] [Đạo cụ đợt 3–4](CASTS.md) cho 74 chiêu của 16 boss, 222 hàm đã tích hợp.
- [ ] Kiểm tra trong Blockbench và thay dần hoạt ảnh thân V4.
- [ ] Kiểm tra hình ảnh, góc nhìn thấp, nền tuyết, nội suy 2t và độ lệch vùng đánh trên Paper 26.3 + Vanilla Client. Xem [kết quả kiểm tra model V4 và V5](QA.md).
