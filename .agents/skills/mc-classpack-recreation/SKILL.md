---
name: mc-classpack-recreation
description: >-
  V3 · Chuyển model Minecraft RPG đã dựng thành item Java, resource pack, cấu hình ItemsAdder hoặc class pack
  với BetterModel, MythicMobs, VFX và âm thanh. Dùng cho chuyển hóa .bbmodel, kiểm tra hiển thị,
  chuyển engine, build ZIP, sửa pack, điều phối MythicMobs và ModelEngine, BBModel MCP Headless, Blockbench MCP và Blockbench MCP Headless, texture Nano Banana 3.
  Giữ nguyên bản nguồn, ưu tiên công cụ đã kết nối, kiểm tra riêng hình ảnh, cấu trúc và chạy thật.
  Kết hợp minecraft-rpg-3d-modeling nếu cần dựng hoặc sửa hình học.
---

# Chuyển model thành gói Minecraft RPG

Bảo toàn thiết kế và khả năng chỉnh sửa. Xác định sản phẩm cần giao trước khi tạo thư mục. Đọc [MCP và Blockbench](references/mcp.md) để dùng đúng máy, đúng project và đúng công cụ. Khi nhắc MCModels, đối chiếu [điều khoản và nguồn](references/mcmodels.md). Không tự nhận tương thích, đạt chuẩn chính thức hoặc đủ điều kiện bán.

## 0. Tự nhận diện ở đầu tác vụ

Đọc [quy trình điều phối V3](references/coordination.md). Xem danh sách skill và tool thật của host trước khi sửa tài sản. Từ thư mục skill, chạy router một lần theo yêu cầu. Ví dụ sau cần thay đường dẫn và tham số bằng dự án thực.

```bash
python scripts/route_skills.py --project /RPG --task convert --asset weapon --model src/blade.bbmodel --target itemsadder --json
```

- Đưa danh sách tool đã lọc qua `--tools -` hoặc tệp JSON nếu có. Bổ sung `--catalog` cho skill do host quản lý, `--model` cho nguồn đã lưu. Có thể dùng `studio_plan` khi chỉ quét dự án. Nếu không chạy được script, áp dụng cùng bảng điều phối từ danh sách của host.
- Theo lần lượt `stages`. Đọc `guide` qua đường dẫn trong `discovery.sources` rồi áp kỹ thuật phù hợp. `review` chỉ đối chiếu. Thiếu nguồn hoặc trùng tên không phân giải được thì dùng quy trình tích hợp. Không gọi skill bằng tên mơ hồ, không tự mở thêm agent, không chạy mã từ kho ngoài. Chỉ chủ bước ghi mỗi tệp. Nếu thiếu skill chính còn lại, dùng các công cụ và tài liệu kèm theo trong phạm vi hỗ trợ.
- Ưu tiên [BBModel MCP headless](references/mcp.md) trên bản đã lưu. Dùng `bbmodel_info`, `bbmodel_outline`, sửa bằng `bbmodel_edit` với `expected_revision` rồi kiểm lại. Xét Headless khác, GUI hoặc Python cho thao tác còn thiếu. Ưu tiên [Nano Banana 3](references/ai_concept_to_bbmodel.md) khi cần sinh ảnh. Nếu chưa có, chuẩn bị prompt và UV, báo phần chờ ảnh. Không tự đổi dịch vụ.
- Dùng `convert` cho tài sản đã xong, `class` khi gắn gameplay, `full` cho dựng đến xuất. Chỉ chuyển về bước dựng khi phải sửa hình hoặc ảnh. Giữ nguyên texture đã đạt yêu cầu. Khi chuyển giao, lấy đúng revision và `snapshot.sha256` của bản đã kiểm tra để dùng với `--expect-sha256`. Chỉ áp dụng cấu hình cho plugin đã chọn.
- Kiểm `bbmodel_validate`, `bbmodel_validate_animations` khi có clip và xem ảnh `bbmodel_contact_sheet` trước khi giao. Nếu dùng công cụ thay thế, ghi rõ. Đọc [điều kiện MCModels](references/mcmodels.md) khi liên quan đến đăng bán.

## 1. Nhận bản nguồn

- Ưu tiên thư mục có `handoff.json`, `models/` và `qa.json`. Đọc lại đường dẫn tương đối, ID, phiên bản đích, preset, vật liệu, tùy chọn ItemsAdder. Kiểm tra bản nguồn thực tế có còn khớp. Nếu chỉ có `.bbmodel` hoặc tab Blockbench đang mở, kiểm kê format, outliner, clip, ảnh và Display rồi lưu bản sao riêng.
- Chọn **item tĩnh**, **rig có animation** hoặc **class có gameplay**. Ghi Java client, server, engine, plugin và phiên bản cụ thể. Đánh dấu chưa xác minh nếu thiếu. Chỉ dùng phiên bản mẫu để minh họa.
- Nếu yêu cầu chuyển hình từ ảnh hoặc dựng mới, dùng quy trình tạo hình của `minecraft-rpg-3d-modeling` hoặc [tài liệu dựng VFX](references/phase1_modeling_vfx.md). Không dựng lại model tốt chỉ để đổi định dạng. Không suy ra cooldown, plugin trả phí hay độ dày mặt sau từ một ảnh.
- Ưu tiên model do người dùng tạo hoặc có quyền chuyển đổi. Trang sản phẩm là nguồn tham khảo về cách trình bày và phạm vi tính năng. Không chạy script hay lệnh lấy từ một gói tham khảo chưa kiểm tra.

## 2. Xuất đúng nhánh

### Item tĩnh

Ưu tiên `bbmodel_export_java_block` rồi đưa kết quả vào `delivery.py --java-model work/native/blade.json` với tham số đầy đủ theo [quy trình chuyển đổi](references/phase2_implementation_ops.md). Dùng trình xuất gốc của Blockbench khi file có tính năng ngoài phạm vi bộ chuyển đổi. Nếu phù hợp, chạy `studio_build_item` qua MCP hoặc `scripts/delivery.py` từ thư mục skill. Cần Python 3.10+, Pillow, NumPy, PyYAML. Bộ thử có sẵn gồm kiếm Tideglass và tùy chọn ItemsAdder hiện đại.

```bash
python examples/tideglass.py work/source
python scripts/delivery.py work/source/tideglass.bbmodel --mc 1.21.4 --id reef:tideglass --material netherite_sword --preset sword --itemsadder modern --out work/r01
python scripts/bbmodel_studio.py validate-pack work/r01 --profile item --mc 1.21.4 --json
```

- Hỗ trợ đích `1.21.4`, `1.21.9`, `1.21.11` với tập góc tương thích chung. Với bản khác đọc changelog, dùng trình xuất phù hợp và kiểm tra metadata riêng. Không đổi tên gói để suy ra tương thích.
- Bỏ `--itemsadder` nếu dùng Vanilla. Chọn `modern` cho cấu hình graphics từ ItemsAdder 4.0.13 với client và server 1.21.4 trở lên. Chọn `legacy` nếu plugin đích cần resource.model_path. Giữ hai cách cài riêng biệt. [Xem cấu trúc và giới hạn](references/phase2_implementation_ops.md).
- Bộ xuất nhận item dựng đứng có vùng cầm, một atlas PNG nhúng, UV từng mặt và cube tĩnh. Nó dừng khi có animation, nhiều atlas hoặc phép biến đổi chưa hỗ trợ. Khi đó giữ master và dùng bản chuyển đổi riêng trên Blockbench. Không xóa dữ liệu chỉ để qua kiểm tra.
- Kiểm bản JSON đã xuất cạnh bản nguồn, cả góc xoay UV, mặt khuất, ánh sáng và các slot do tác giả tinh chỉnh. `handoff.json` lưu lệnh thử. Xem toàn bộ `renders/` theo [bảng kiểm hình ảnh](references/quality.md). Mỗi lần sửa tạo thư mục mới.

### Rig có animation

Giữ cây xương, pivot, locator, link texture, clip, thời gian và nội suy. Chọn native export hoặc giao `.bbmodel` nếu engine đích đọc được. VFX BetterModel kiểm riêng với `validate --tier vfx --target bettermodel --vfx --strict-rig`. Boss chọn tier tương ứng và kiểm thêm bằng `motion_qa.py`. Chuyển sang GeckoLib phải có hình học, animation, texture và tích hợp mod. `export-geo` chỉ xuất phần hình học. Không dùng export-java cho toàn bộ rig.

### Class có gameplay

1. Lập bảng trigger, điều kiện, trạng thái, hồi chiêu, tick gây sát thương, điểm neo, tên model, clip và âm thanh theo [hướng dẫn tích hợp](references/phase2_implementation_ops.md).
2. Xác nhận plugin nào cung cấp từng mechanic. `mxVfx` và MythicExpansion phụ thuộc dự án. Tránh giả định tính năng Premium có sẵn ở Free. Chỉ tạo cấu hình cho stack được chọn. Phân biệt file mẫu với cấu hình đã kiểm thử.
3. Đồng bộ animation và va chạm. Nếu cần âm thanh, dùng [hướng dẫn âm thanh](references/sound_design_pipeline.md). Tách âm trúng đích khỏi âm vung hụt. Giới hạn lượng VFX cùng lúc và dọn entity khi hủy, chết hay đăng xuất. Tham khảo [`mc-combat-vfx-art-direction`](../mc-combat-vfx-art-direction/SKILL.md) cho silhouette VFX theo nguyên tố, nhịp chiến đấu 20 TPS, biên đạo spline `mxCamera` và layering âm thanh 4 lớp.
4. Chạy kiểm tra bên dưới cho class kèm item và MythicMobs. Các stack khác cần phép thử riêng. Sửa file xong phải đóng ZIP lại từ thư mục cuối cùng.

```bash
python scripts/bbmodel_studio.py validate-pack work/r01 --profile class --mc 1.21.4 --json
```

## 3. Giao đúng những gì đã kiểm chứng

- Chặn phát hành khi còn lỗi kỹ thuật. Xử lý hoặc giải thích cảnh báo. Có thể bàn giao bản nháp để chỉnh tiếp, ghi rõ hạn chế.
- Phân biệt kiểm tra tĩnh, mô phỏng, ảnh từ Blockbench và kiểm thử Minecraft. Chỉ ghi “đã chạy trong game” khi có bằng chứng thực tế cho đúng phiên bản và nhánh cài.
- Giao ZIP cài tương ứng, nguồn nếu cần, hướng dẫn cài và gỡ, ID, lệnh thử, cấu hình kèm theo, phiên bản đã thử, báo cáo và ảnh. Không gộp cả thư mục dự án thành ZIP resource pack. Không thêm plugin, token, file thương mại hoặc tài liệu tham khảo ngoài phạm vi phân phối.
