# Chọn đích từ bản nguồn

| Đích | File giao | Kiểm dễ bỏ sót |
|---|---|---|
| Java item tĩnh | .bbmodel, atlas, models/item, items, pack.mcmeta | UV từng mặt, điểm cầm, hai tay, GUI, metadata và lệnh thử |
| Datapack có item_display | Resource pack từng phần, datapack, hàm sinh, đổi pose và dọn entity | Truyền chuyển động từ cha tới con, nội suy, chi phí mỗi tick |
| BetterModel hoặc ModelEngine | Nguồn đúng format engine, atlas, clip, cấu hình và hướng dẫn build pack | Bone tag, limit xoay theo bản, tên clip và locator |
| GeckoLib | Hình học, animation, PNG và mã tích hợp theo loader | Dấu trục, quy ước thư mục, tên bone, controller |
| Bedrock | Geometry, animation, texture, khai báo entity và manifest theo nhu cầu | Identifier, controller, particle, tài nguyên và behavior pack |

## Chuyển đổi không mất dữ liệu

- Đọc [quy trình MCP](mcp.md) để ưu tiên tool đúng đích. Chạy thử trên bản sao. Bảo toàn bản gốc, file mới và báo cáo các thuộc tính không chuyển được.
- **Java tĩnh** · Profile Python chung giới hạn từng cube trong −16 tới 32, xoay tối đa một trục với 0, ±22.5 hoặc ±45 độ. Đây là tập tương thích, không phải giới hạn chung của mọi phiên bản. Muốn khai thác xoay nhiều trục trên Java 1.21.11 thì dùng bộ xuất hỗ trợ đúng bản và kiểm native. Tệp models/item không tự tạo ra item hoặc skill server.
- **Datapack** · Chuyển từng cụm sang hệ trục cục bộ trước khi kiểm giới hạn JSON. Không áp hộp giới hạn một item lên chiều cao của cả boss. Dùng Animated Java hoặc chương trình riêng để tính ma trận thế giới của xương con bằng ma trận cha nhân ma trận cục bộ quanh pivot. Quy đổi đơn vị ở ranh giới 16u/block. Kiểm ít nhất vai → cẳng tay → bàn tay → vũ khí tại tick giữa. Bộ CLI đi kèm chưa tạo datapack FK hoàn chỉnh.
- **Plugin** · Ưu tiên định dạng engine hỗ trợ. Giữ rotation xương tách khỏi rotation của cube đưa vào JSON. Kiểm mã build của engine, phiên bản Minecraft và pack sau khi ghép. Không mặc định hai engine hỗ trợ cùng tag.
- **Mod và Bedrock** · Đọc [hướng dẫn chuyển xương](engine_tags_and_export.md). `bbmodel_export_bedrock_geometry` và `bbmodel_export_bedrock_animation` tạo hai phần khác nhau. `python scripts/bbmodel_studio.py export-geo mob.bbmodel --out out/mob.geo.json` chỉ xuất hình học cơ bản, cần kiểm khi nhập lại.
- Nếu cần chuyển ngược từ Java hoặc format cũ, xem khả năng của `bbmodel_import_java_block` và `bbmodel_convert_legacy`. Với geo.json, dùng codec nhập phù hợp của Blockbench, không coi import Java là import Bedrock.
