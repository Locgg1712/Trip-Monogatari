# Chuyển đổi và kiểm thử pack

## 1. Chọn phiên bản và nhánh

| Java client | Metadata resource pack mẫu | Phạm vi bộ xuất |
|---|---|---|
| 1.21.4 | pack_format 46 | Java item model tĩnh |
| 1.21.9 | min_format và max_format [69,0] | Cùng hình học, metadata mới |
| 1.21.11 | min_format và max_format [75,0] | Chỉ dùng cú pháp góc cũ tương thích |

Xem [changelog và tài liệu ItemsAdder](mcmodels.md). Không lấy định dạng datapack gán cho resource pack. Không dùng ký hiệu “+” để hứa hỗ trợ bản chưa thử. Kiểm cả client qua proxy và server khi hai phiên bản khác nhau.

## 2. Nhận JSON từ bbmodel MCP

Khi đã có `bbmodel_export_java_block`, dùng đúng JSON vừa xuất và .bbmodel cùng revision. Ví dụ các đường dẫn dưới đây là dữ liệu dự án, cần thay bằng file thực. Đối số revision chỉ ghi nhận nguồn. Bảo vệ ghi đè nằm ở expected_revision của bbmodel_edit.

```bash
python scripts/delivery.py work/source/blade.bbmodel --java-model work/native/blade.json --revision r17 --mc 1.21.4 --preset sword --id reef:blade --itemsadder modern --out work/r17
```

Bộ đóng gói giữ một bản JSON nhập ở models/native.json, lấy atlas từ bản .bbmodel, ánh xạ lại một đường dẫn texture tới ID mới, bảo toàn element và ưu tiên các slot đã có trong JSON. Kiểm số lượng, thứ tự, vị trí, rotation, pivot, mặt ẩn, UV và PNG. Hỗ trợ model độc lập, một atlas, cùng hệ tọa độ và thứ tự element. Nếu bộ xuất gốc đã tối ưu bằng cách bỏ mặt, đổi thứ tự, dịch gốc hoặc dùng nhiều atlas, dựng gói thủ công, đối chiếu native rồi chạy validate-pack. Không ép xóa chi tiết để qua kiểm tra.

Nếu chưa có JSON thì bỏ `--java-model`, dùng bộ xuất Python. Các lựa chọn preset gồm sword, greatsword, katana, staff, axe, scythe, spear_melee và spear_ranged. Mặc định base item là netherite_sword để thử. Dùng `--material` khi cần đổi. Kiểm hành vi chuột phải, sạc, đỡ và ném theo base item thật.

### Các đường dẫn tạo cho ví dụ reef:blade

```text
r17/
  models/blade.bbmodel
  models/native.json                         (khi nhập JSON)
  handoff.json
  qa.json
  renders/{contact,display,hero}.png
  README.md
  resourcepack.zip
  resourcepack/
    pack.mcmeta
    assets/reef/items/blade.json
    assets/reef/models/item/blade.json
    assets/reef/textures/item/blade.png
  ItemsAdder.zip                             (tùy chọn)
  ItemsAdder/contents/reef/
    configs/blade.yml
    models/item/blade.json
    textures/item/blade.png
```

- **Vanilla** · Đặt resourcepack.zip vào resourcepacks, chọn pack trong game, dùng lệnh ghi trong README. Kiểm /give với `minecraft:item_model="reef:blade"`, tên texture và GUI. Tệp items/blade.json chọn model, còn models/item/blade.json chứa hình học.
- **ItemsAdder** · Sao lưu cấu hình hiện có, kiểm trùng namespace và ID. Chọn graphics.model khi dùng modern, hoặc resource.generate=false kèm resource.model_path khi dùng legacy. Giải nén nhánh ItemsAdder.zip vào thư mục plugin trên máy thử, tạo lại pack bằng quy trình bản cài, kiểm log, thử cấp item. Kiểm cả ảnh trong pack cuối do plugin tạo. Không cài cả hai nhánh đè lên nhau.
- **Gỡ thử** · Khôi phục cấu hình và pack đã sao lưu. Khi làm trên server có người dùng, không xóa dữ liệu item đang dùng hoặc thay pack đang chạy nếu chưa được phép.

## 3. Nếu yêu cầu class pack

Công cụ delivery chỉ tự xuất item. Viết và kiểm tra các phần gameplay riêng theo API của stack mục tiêu. Ví dụ một nhánh dùng MythicMobs và BetterModel có thể thêm các tệp sau trong thư mục làm việc.

```text
BetterModel/models/sweep.bbmodel
MythicMobs/Skills/reef.yml
MythicMobs/Items/reef.yml
MythicMobs/Mobs/reef.yml
MythicExpansion/weapons/reef.yml             (nếu có tích hợp)
resourcepack/assets/reef/sounds.json          (nếu dùng âm riêng)
resourcepack/assets/reef/sounds/skills/*.ogg
```

Tên thư mục trên là quy ước kiểm tra cục bộ. Xác minh cấu trúc cài của từng plugin, kể cả chữ hoa và thường trên Linux. Tạo bảng một dòng cho mỗi biến thể và trạng thái. Ví dụ thiết kế, chưa xác nhận plugin triển khai được.

| ID | Kích hoạt | Điều kiện | Hồi | Báo và đánh | VFX | Hủy |
|---|---|---|---|---|---|---|
| reef_sweep | Chuột trái | Cầm đúng ID | 12 tick | Báo 0–3, đánh 4 | sweep / sweep, tay phải | Đổi vật, chết, logout |
| reef_shift | Giữ Shift 20 tick | Đang đứng | 30 tick | Đổi trạng thái ở tick 20 | Hiệu ứng cổ tay | Nhả sớm |

- Ghi rõ mechanic gốc, plugin cung cấp, bản đã cài, lựa chọn thay thế và phần mất khi đổi stack. `mxVfx` là ví dụ cầu nối tùy dự án, không mặc định có trong MythicMobs Free. Nếu thiếu, chọn mechanic do engine thực tế hỗ trợ hoặc ghi phụ thuộc còn thiếu.
- Tránh nhận cùng thao tác là giữ và nhấp đúp. Thử bấm nhanh, hai tay, trễ mạng, cooldown dùng chung, đánh hụt và hủy. Chặn lặp damage cho cùng mục tiêu. Đặt giới hạn số entity VFX và thời gian tồn tại. Bản nocool nếu cần chỉ để kiểm tra riêng.
- Gắn âm thanh tại tick hợp lý theo [thiết kế âm thanh](sound_design_pipeline.md). Khi sửa Java plugin, chạy bộ build/test có thật trong repo. Không tự ghi kết quả nếu thiếu môi trường.

## 4. Kiểm tra bản cuối

```bash
python scripts/bbmodel_studio.py validate-pack work/r17 --mc 1.21.4 --profile item --json
```

`item` và `auto` kiểm gói có item, kiểm bổ sung plugin nếu có. `class` cần cả định nghĩa skill trong thư mục MythicMobs/Skills. Cả ba nhận thư mục cha của resourcepack. Không áp profile này cho boss độc lập hoặc pack chỉ có âm thanh. Bộ kiểm tra xem các nhánh model, texture, định dạng, ánh sáng, một số schema YAML, header Ogg Vorbis và tham chiếu tĩnh dạng mxVfx. Không mô phỏng toàn bộ engine, Molang, điều kiện động, alias plugin, parent vanilla hoặc dữ liệu trong JAR.

Sau khi thêm âm hoặc sửa file, tạo ZIP mới từ nội dung cuối. Chạy từ thư mục skill, đổi tên thư mục và file đích cho phù hợp.

```bash
python -c "import sys; sys.path.insert(0, 'scripts'); from delivery import write_zip; from pathlib import Path; write_zip(Path('work/r17/resourcepack'), Path('work/r17/resourcepack-final.zip'))"
```

Mở ZIP và kiểm pack.mcmeta nằm ngay ở gốc. Bản QA của bước item không thay thế báo cáo sau khi thêm class. Cài trên máy thử sạch, thử cài ghép, khởi động lại, đọc latest.log, kiểm điều kiện lỗi và dọn dẹp. Lưu tên phiên bản, log và ảnh. Nếu không truy cập được game, ghi rõ chỉ kiểm tra tĩnh.
