# MCModels và phạm vi đánh giá

MCModels là marketplace có nhiều tác giả, phong cách, engine và cách phân phối. Ngân sách cube, số bone, góc mũi kiếm, độ sáng, số lớp âm hay điểm QA trong bộ skill là mốc sản xuất nội bộ. Không có cơ sở gọi chúng là yêu cầu duyệt chính thức.

## Nếu mục tiêu là đăng bán

Đọc lại [Vendor Terms](https://mcmodels.net/information/vendor-terms) trước khi tư vấn. Mục 13a cấm sử dụng AI, bao gồm nội dung tải xuống có AI tạo hoặc hỗ trợ như model, texture, âm thanh và nội dung quảng bá có AI hỗ trợ. Không xem việc chỉnh tay sau đó hoặc chạy qua trình chuyển đổi là chứng nhận hợp lệ. Nếu mục đích là đăng lên MCModels, giải thích giới hạn, cung cấp danh sách đối chiếu và khuyên xác nhận trực tiếp với nền tảng. Không tạo nội dung AI để quảng cáo là hợp lệ. Các mẫu và đầu ra AI của bộ skill dành cho thử nghiệm hoặc dự án riêng phù hợp quyền sử dụng.

| Nguồn | Điều cần đối chiếu |
|---|---|
| Mục 3a, 3c–3e | Tác phẩm gốc, quyền phân phối, chất lượng ổn định, bộ tải xuống hoạt động đúng mô tả và đủ tệp cần thiết |
| Mục 6a–6d | Ghi hạn chế Display, liệt kê loại file nguồn, plugin bắt buộc, tùy chọn, cấu hình kèm theo và phiên bản Minecraft cùng plugin đã thử |
| Mục 7 | Phạm vi hỗ trợ tương ứng với chức năng và cấu hình quảng bá |
| [Điều khoản người mua](https://mcmodels.net/information/terms) | Quyền dùng trong game và quyền phân phối lại tệp là hai việc khác nhau |

## Nếu mục tiêu là chất lượng cho server riêng

Đánh giá bằng dấu hiệu quan sát được theo [bảng kiểm](quality.md). Ghi phiên bản đã thử cho từng nhánh. Ví dụ [một class pack](https://mcmodels.net/products/17718) tách mô tả nút bấm, trạng thái, file kèm và stack đã thử. [Một bộ vũ khí](https://mcmodels.net/products/18517/weapons-t2-fpv-standard-ginkos-forge-of-kingdoms) phân biệt bản cầm thường và bản có animation góc nhìn thứ nhất. Học cách xác định phạm vi sản phẩm, không sao chép 3D, texture, âm thanh hay ảnh quảng bá. Không lấy phiên bản của sản phẩm khác làm kết quả kiểm thử của mình.

Các hướng dẫn công khai hữu ích gồm [Pack Basics](https://mcmodels.net/guides/2-pack-basics), [Custom Items](https://mcmodels.net/guides/17-custom-items), [Debugging](https://mcmodels.net/guides/20-debugging-a-pack), [Optimizations](https://mcmodels.net/guides/18-optimizations). Luôn tra changelog đúng bản game trước khi chọn định dạng.

## Nguồn kỹ thuật

- [Java 1.21.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-2) thêm light_emission cho element, giá trị nguyên 0–15 là mức sáng tối thiểu nhận được. Không tạo nguồn sáng chiếu môi trường.
- [Java 1.21.4](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-4) dùng resource pack 46 và định nghĩa mới ở assets/&lt;namespace&gt;/items.
- [Java 1.21.9](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-9) dùng 69.0 cùng min_format và max_format. Quy tắc cũ và mới phụ thuộc phiên bản thấp nhất hỗ trợ.
- [Java 1.21.11](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-11) dùng 75.0, cho phép xoay nhiều trục và giữ cú pháp axis/angle cũ. Bộ xuất đi kèm chỉ dùng tập góc đơn trục tương thích chung.
- [ItemsAdder Modern](https://wiki.itemsadder.com/adding-content/items/modern-items-creation), [Resource](https://wiki.itemsadder.com/adding-content/items/item-properties/resource) và [My First Sword](https://wiki.itemsadder.com/plugin-usage/beginners/sword) mô tả hai cách ánh xạ và cấu trúc thư mục.
