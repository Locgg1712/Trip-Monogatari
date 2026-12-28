# Tạo texture bằng Nano Banana 3 rồi đặt đúng UV

Dùng cho dự án riêng có quyền sử dụng hình ảnh. Xem [điều kiện MCModels](mcmodels.md) nếu dự định đăng bán. Tôn trọng dịch vụ và model người dùng chỉ định. Kiểm tra công cụ tạo ảnh thực tế có cung cấp đúng **Nano Banana 3** hay không. Không đoán model ID từ tên gọi, không giả lập đăng nhập, không gửi file riêng lên dịch vụ khác khi chưa được phép. Nếu chưa có kết nối, chuẩn bị prompt, ô vật liệu, UV và dùng atlas nháp hoặc ảnh có sẵn. Ghi rõ phần chưa sinh và nguồn thật của từng ảnh. Không tự nhận đã gọi Nano Banana 3.

## Tự chọn tool trong V3

Đọc `tools.images` từ [bộ điều phối](coordination.md). Xác minh model và khả năng sinh hoặc sửa ảnh trong schema thật. Với `skip`, giữ nguyên ảnh nguồn hoặc làm thủ công theo yêu cầu. Với `select_exact_tool`, phân biệt sinh mới và chỉnh ảnh rồi chọn tên đã xác nhận. Chỉ dùng `--image-tool` cho bí danh đã kiểm tra hoặc công cụ người dùng đã chấp thuận. Không gửi model, tệp server hay khóa API làm dữ liệu đầu vào tạo ảnh.

Lưu riêng prompt, phiên bản ảnh, mục đích, model thực sự dùng và quyền sử dụng ảnh đầu vào. Tạo mẫu vật liệu độc lập cho kim loại, vải, gỗ hoặc tinh thể theo nhu cầu. Với lần sửa, giữ vùng đã duyệt và đối chiếu đúng UV sau mọi lần cập nhật. Không thay ảnh khi chỉ đóng gói.

## 1. Chuẩn bị bố cục

Nếu đã có model thì bỏ bước tạo concept. Dùng `bbmodel_info`, `bbmodel_outline`, `bbmodel_list_textures` và `bbmodel_get_node` lấy kích thước ảnh, hệ tọa độ UV, ID texture hiện tại, UV của từng mặt, góc xoay và cặp mặt dùng chung. Ghi revision. Tạo bản sao trước khi thử vật liệu.

Nếu dựng mới, khóa đường bao và tỷ lệ bằng khối thô. Dùng hai tờ riêng cho hình dáng và màu. Với dự án phức tạp, sinh riêng từng nhóm vật liệu. Giữ cùng brief, hình tham chiếu được phép, palette và tỷ lệ qua các lần sinh. Màu và góc trên hình AI chỉ là gợi ý. Dữ liệu UV thật do model quyết định.

### Prompt A · hình dáng tùy chọn

```text
Design an original Minecraft RPG [asset] around [one signature feature].
Show aligned orthographic front, right, back and left views on one baseline.
Use [scale] blocks, broad readable cuboids and clear negative space around [features].
Keep [palette], [material hierarchy] and [symmetry or asymmetry] across all views.
Show the full shape, including [tip, wings or tail]. Neutral flat lighting.
No perspective, cropping, text, borders, existing characters or logos.
```

### Prompt B · texture màu phẳng

```text
Paint an original, flat pixel-art albedo tile for [part and face].
The tile fills the entire frame, aspect ratio [width:height], final pixel grid [W by H].
Top of the tile faces [edge]. Material [material], four tones [hex colors].
Place [motif] at [location]. Preserve the outside boundary and [UV seam constraints].
Make the design readable after nearest-neighbor reduction. Hard pixel clusters.
No 3D render, perspective, bloom, text, grid lines, border, drop shadow or background scene.
```

### Prompt C · mặt nạ phát sáng tùy chọn

```text
Use the exact tile layout of the supplied albedo. Keep every contour and position.
White pixels only at [marked areas]. Everything else pure black. No halo or soft blur.
Do not add motifs. Preserve canvas size, aspect, margins and orientation.
```

Chỉ dùng mask nếu vị trí khớp albedo khi chồng ảnh ở đúng kích thước cuối. Trường hợp rune nhỏ, tách trực tiếp theo vùng đã duyệt sẽ chính xác hơn việc tái tạo cả tờ.

## 2. Căn theo model

Ví dụ `examples/tideglass.py` có một cán dùng chung UV trước và sau, kích thước 7×34 px. Dùng panel dọc cùng tỷ lệ, không có chữ và khung viền. Nếu cần đúng chi tiết hai mặt khác nhau, tách UV trong bản nháp trước. Dùng ảnh nguồn có sẵn hoặc kết quả thật từ Nano Banana 3 thay cho đường dẫn ảnh bên dưới.

```bash
python examples/tideglass.py work/source
python scripts/texture_sheet.py work/source/tideglass.bbmodel work/grip.png examples/patches.json --out work/texture_r02
```

Script lấy UV theo UUID hoặc tên cube duy nhất, giữ nguyên các pixel ngoài vùng chọn, ghi `atlas.png`, `patches.json` và `atlas_e.png` nếu có pixel sáng. Không sửa master. Xem [map mẫu](../examples/patches.json). Mỗi vùng chọn một trong `uuid` hoặc `name`, thêm `face`, `crop` theo x0, y0, x1, y1 trên ảnh nguồn và `ramps`. Tọa độ 0–1 là tỷ lệ, ngoài khoảng này là pixel. Mặc định chặn vùng dùng chung, chỉ đặt `allow_shared` khi muốn thay toàn bộ các mặt liệt kê. Nhiều vùng không được ghi đè cùng pixel.

- Để dùng mask riêng thêm `--mask work/glow.png` và `mask_crop` cho từng vùng. Với palette phát sáng chọn trường `emissive` là danh sách ramp. Xem tên màu trong `scripts/bbgen.py`. Bản đồ sáng chỉ gồm vùng mới, cần ghép với bản cũ khi giữ vùng sáng khác.
- Công cụ mẫu nhận atlas nhúng đơn với lưới UV nguyên 1:1, từng mặt, không xoay 90°. Nếu có UV xoay hoặc nhiều texture, dùng thao tác UV native hoặc xử lý có kiểm soát trên bản riêng. Không xóa texture hoặc ghi đè UV gốc chỉ để dùng script.
- Chọn nearest cho mắt và nét mảnh, box khi cần lấy trung bình trên mảng lớn. `img2atlas.py` ngưỡng hóa alpha tại 128, phù hợp cutout. Với VFX bán trong suốt, giữ nguyên alpha liên tục bằng quy trình RGBA riêng. Không đưa dải gradient qua bước lượng tử này.
- API `paste_cross_net` chỉ dùng khi tờ nguồn thực sự khớp lưới ô đều 4×3. Với hộp chữ nhật, ghép từng mặt bằng `paste_ai_region` hoặc map vùng riêng. Không căn theo nhãn AI tự vẽ.

## 3. Gắn lại và so sánh

Kiểm tra danh sách texture trước khi gắn. Với bản mới, nạp bằng `bbmodel_add_texture` rồi đọc lại ID. Với bản có atlas, ưu tiên thay nội dung cùng ID nếu backend hỗ trợ. Nếu phải tạo ID mới, ánh xạ lại toàn bộ mặt cần dùng và kiểm trước khi loại bỏ atlas cũ trên bản sao. Lấy revision mới sau mỗi lần ghi. Kiểm màu, UV đảo, mặt trong, rìa đen, pixel đi lạc và chuyển động qua `bbmodel_validate`, `bbmodel_render` và `bbmodel_contact_sheet`. Không mặc định `_e.png` hoạt động trên Vanilla. Đặt light_emission có chọn lọc trên element nếu đích hỗ trợ.
