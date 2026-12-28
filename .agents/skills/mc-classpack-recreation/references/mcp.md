# Quy trình chính với MCP bbmodel gồm 23 lệnh bbmodel và blockbench_launch

Dùng server **bbmodel** của người dùng để làm trực tiếp trên file, kể cả khi không mở Blockbench. Nếu thiếu thao tác, xét Blockbench MCP Headless khác trước, rồi đến Blockbench MCP có giao diện để chỉnh trực quan và xác nhận native. Đọc [quy tắc chọn công cụ V3](coordination.md). Cuối cùng mới dùng Python cho phần còn thiếu hoặc kiểm tra chéo. Không cần cài một MCP thứ hai để thay bbmodel đang hoạt động.

Danh sách [24 tên tool](bbmodel-tools.json) do người dùng cung cấp là bản đối chiếu, không xác nhận server đang online. Đọc schema của tool đã đăng ký trước khi gọi. Nếu host cho xuất JSON `tools/list`, có thể gộp các trang rồi chạy `python scripts/check_mcp_tools.py tools.json` để tìm tên thiếu, tên trùng và kiểm tra schema `expected_revision`. Chỉ dùng danh sách tên/schema. Không đưa token hoặc file cấu hình vào lệnh này. Không bắt buộc phải có đủ 24 tool cho một việc.

## Từ nguồn đến bản xuất

| Bước | Tool ưu tiên | Thực hiện và kiểm tra |
|---|---|---|
| 1 · Bắt đầu | `bbmodel_create`, `bbmodel_import_java_block`, `bbmodel_convert_legacy` | Chọn một theo nguồn mới, Java hay bản cũ. Nếu đã có file hiện hành, đọc trực tiếp. Luôn giữ bản gốc |
| 2 · Đọc | `bbmodel_info`, `bbmodel_outline`, `bbmodel_get_node`, `bbmodel_find_elements` | Lấy revision, cây cha con, ID của bộ phận, pivot, vùng UV, khối trùng hoặc mồ côi. Dùng ID ổn định khi tên trùng |
| 3 · Dựng và sửa | `bbmodel_edit` | Gộp một thay đổi có thể kiểm chứng mỗi lô. Dùng expected_revision, đọc lại đúng bộ phận và revision mới |
| 4 · Texture | `bbmodel_list_textures`, `bbmodel_add_texture` | Kiểm atlas hiện có. Dùng [Nano Banana 3](ai_concept_to_bbmodel.md) cho vật liệu theo brief. Nạp PNG đã căn UV khi cần, ánh xạ face với ID trả về bằng thao tác được hỗ trợ. Tránh thêm atlas trùng |
| 5 · Pose | `bbmodel_list_animations`, `bbmodel_sample_pose` | Đối chiếu tên, thời lượng, loop, sample khởi đầu, trước và sau va chạm, cực trị, khung cuối. Quy đổi tick sang đơn vị schema thực tế |
| 6 · Kiểm kỹ thuật | `bbmodel_validate`, `bbmodel_validate_animations` | Kiểm model trước, kiểm animation nếu có. Lưu các lỗi theo UUID, clip và thời điểm. Sửa nguồn và chạy lại |
| 7 · Kiểm mắt | `bbmodel_render`, `bbmodel_contact_sheet` | Render nhiều hướng, pose và đỉnh kỹ năng. Xem PNG thực tế. Dùng cùng camera và tỷ lệ khi so hai lần sửa |
| 8 · Particle Bedrock | `bbmodel_particle_effect`, `bbmodel_particle_pack` | Chỉ chạy khi đích cần particle Bedrock. Kiểm namespace, texture và pack tương ứng. Không nhập JSON Bedrock vào Java |
| 9 · Java | `bbmodel_export_java_block` | Xuất model JSON sau khi kiểm tra ràng buộc phiên bản. Đối chiếu texture, góc, face UV và Display. Tạo tiếp items, PNG, metadata và ZIP theo đích |
| 10 · Bedrock hoặc GeckoLib | `bbmodel_export_bedrock_geometry`, `bbmodel_export_bedrock_animation` | Xuất riêng hình học và clip từ cùng phiên bản nguồn, kèm atlas. Đối chiếu identifier, bone, pivot và hỗ trợ của loader cụ thể |
| 11 · Entity mod | `bbmodel_export_modded_entity` | Kiểm loader, mapping, phiên bản và phần cần đăng ký thêm. Build/test trong repo đích nếu có |
| 12 · Xem trực tiếp | `bbmodel_web_url`, `blockbench_launch` | Dùng khi cần và đúng môi trường. Kiểm cơ chế mở file, không chia sẻ URL chứa dữ liệu nguồn. Chỉ mở ứng dụng khi được yêu cầu |

## Ghi file an toàn khi nhiều agent cùng làm

- Một bản chuẩn cho mỗi asset. Ví dụ agent dựng làm trên `src/blade.bbmodel`, agent texture xuất `tex/blade_r02.png`, agent hiệu ứng làm trên `vfx/sweep.bbmodel`. Phép đọc và render chạy đồng thời trên cùng snapshot, đầu ra tách riêng. Không tự khởi chạy agent chỉ vì server có hỗ trợ.
- Mỗi lần sửa lấy revision đang có từ server. Gửi chính giá trị đó vào `expected_revision` của `bbmodel_edit`. Đọc lại sau mọi thay đổi, kể cả thao tác texture hoặc chỉnh tay trong GUI. Không tự cộng 1 và không dùng revision của tệp khác.
- Nếu xung đột, đọc lại info, outline và node liên quan. So sánh thay đổi với mục đích ban đầu, giữ sửa đổi của người khác, dựng lại phần chênh lệch trên revision mới. Nếu xung đột cùng một thuộc tính chưa thể tự giải quyết, giữ riêng hai phương án. Không bỏ cơ chế kiểm tra revision để ghi đè.
- Khi tool ghi không hỗ trợ revision, thao tác trên tệp nhánh riêng, kiểm tra lại và hợp nhất có kiểm soát. Trước khi giao kiểm tra revision nguồn sau render và export. Nếu đổi, tạo lại những file phát sinh bị ảnh hưởng.
- Giữ nguyên bản xuất từ MCP. Để đóng gói JSON tĩnh đã xuất, dùng `delivery.py --java-model path/to/native.json --revision REV` cùng tham số thông thường. Thay REV bằng revision thực, hoặc bỏ cờ này nếu server không trả về. MCP cục bộ hỗ trợ tham số tương ứng `java_model` và `revision`. Sau QA dùng thêm `--expect-sha256` hoặc `expect_sha256` với giá trị `snapshot.sha256` của đúng bản lưu. Tham số revision là ghi nhận nguồn, không thay thế expected_revision khi ghi model. Nếu tự xuất bằng Python, bỏ --java-model.

## Quyết định trước khi chỉnh sửa

Mỗi máy có thể đăng ký tên khác nhau. Xem danh sách tool mà host đưa cho agent hoặc kết quả MCP `tools/list` nếu client hỗ trợ. Kiểm tra schema, chính tả, định dạng đầu vào, đơn vị, đường dẫn được phép, phiên bản, khả năng hoàn tác và các giới hạn của tool. Nếu có nhiều máy chủ cùng tên, dùng cả định danh máy chủ khi gọi. Không tự đoán địa chỉ localhost, token hay tên hàm.

Ghi ngắn vào nhật ký dự án những chức năng có thật, máy thực thi, đường dẫn bản nguồn và nơi lưu kết quả. Ưu tiên công cụ người dùng chỉ định. Chọn theo chức năng ở từng bước, có thể phối hợp nhiều MCP.

| Việc | Ưu tiên | Khi thiếu |
|---|---|---|
| Chọn đúng tab, xem phần chỉnh chưa lưu | Blockbench MCP có giao diện | Làm trên bản đã lưu, ghi rõ chưa đọc được tab |
| Đếm cube, nhóm, clip, texture và slot | BBModel MCP đọc file hoặc Headless | `studio_inspect` |
| Dựng khối, sửa UV, xương, keyframe | bbmodel_edit rồi Headless khác hoặc Blockbench MCP có thao tác chỉnh sửa thật | `bbgen.py` trên bản riêng nếu phù hợp |
| Dựng hàng loạt, lặp theo góc và thời gian | Headless có render hoặc API Blockbench trên bản sao | `studio_preview`, CLI contact-sheet |
| Kiểm model và animation | Validator của MCP nếu có, đối chiếu linter độc lập | `studio_validate`, `studio_motion` |
| Chốt góc cầm, GUI, ánh sáng, hiển thị khi di chuyển | Display trong Blockbench rồi thử Minecraft | `display-sheet` mô phỏng, ghi rõ giới hạn |
| Xuất theo định dạng | Bộ xuất gốc đã cài và hỗ trợ đúng đích | `studio_build_item` với item đơn giản hoặc `export-geo` với hình học |
| Kiểm thư mục và tham chiếu | `studio_check_pack` hoặc CLI validate-pack | Kiểm thủ công từng liên kết, nêu phần chưa thử |

## Trình tự phối hợp

1. **Xác định bản chuẩn.** Khi có tab đang sửa, đọc tên project, đường dẫn, loại model và cờ thay đổi. Nếu không xác định được đúng tab, chỉ đọc file được chỉ định hoặc làm trên project mới. Không đóng tab, đè file hoặc nạp lại tab đang có thay đổi chưa lưu. GUI trên máy cá nhân và Cloud có thể dùng hai hệ tệp tách biệt. Dùng bản sao được chia sẻ theo cách người dùng cho phép.
2. **Tạo mốc so sánh.** Ghi tên, số khối, cây cha con, pivot chính, texture, độ phân giải UV, danh sách clip và slot. Chụp góc trước và góc nghiêng. Nếu Headless dùng engine mô phỏng, ghi đúng tên engine.
3. **Chỉnh theo lô nhỏ.** Khóa một người ghi cho mỗi tệp. Nhóm thao tác thành một lần Undo khi có hỗ trợ. Đọc lại số lượng và vị trí ngay sau mỗi lô. Nếu timeout, đọc trạng thái trước khi thử lại để tránh nhân đôi cube. Khi phải đổi backend, lưu bản sao có số phiên bản rồi mở chính bản đó ở backend kế tiếp.
4. **So sánh sau lưu.** Dùng MCP đọc lại tệp vừa lưu, kiểm số khối, tên, liên kết cha con, hướng UV, kích cỡ, texture, thời lượng và các slot đã chỉnh. UUID có thể đổi khi chuyển format, nhưng các liên kết phải còn đúng. Rà góc bị mất, đổi trục X, đổi giây thành tick và material bị thay. Chụp cùng góc, tỷ lệ và thời điểm để đối chiếu.
5. **Xử lý bất đồng.** Khi Python báo lỗi ngoài phạm vi hỗ trợ, dùng trình xuất gốc và ghi rõ giới hạn của linter. Nếu ảnh native và mô phỏng khác nhau, tra file đã xuất rồi thử đúng client và engine đích. Không coi kết quả đọc tên tool hoặc việc server khởi động là bằng chứng đã dùng được từng chức năng.

### Khi chỉ có Blockbench MCP hoặc Headless

Xác minh tool nào hỗ trợ tạo, đọc project, chọn node, sửa theo lô, gán texture, animation, native export và chụp ảnh. Chạy thử đọc trên bản nhỏ. Chỉ dùng tên và đối số mà host thực sự công bố. Không dùng lệnh thực thi JavaScript tùy ý để thay cho tool còn thiếu. Nếu thiếu một tính năng, dùng Python hoặc công cụ tương ứng cho riêng tính năng đó rồi tiếp tục.

## MCP cục bộ tùy chọn đi kèm

Chỉ đăng ký **một lần** từ một trong hai skill. Đây là Python xử lý tệp đã lưu qua stdio. Nó không mở hay điều khiển ứng dụng Blockbench. Không phải cài thêm nếu MCP hiện có đã làm đủ việc. CLI hoạt động riêng không cần thư viện mcp.

Từ thư mục skill, dùng Python 3.10+ trong môi trường riêng. Lệnh thử không thay đổi cấu hình MCP của người dùng.

```bash
python -m pip install -r requirements-mcp.txt
python scripts/test_mcp.py
```

Chọn một thư mục dự án riêng đã tồn tại. Dùng đường dẫn tuyệt đối tới Python của môi trường đó, script và thư mục dự án. Xem [mẫu JSON](../examples/mcp.example.json) cho client dùng mcpServers. Nếu host dùng định dạng TOML của Codex, cấu hình tương đương như sau.

```toml
[mcp_servers.rpg_studio]
command = "/absolute/venv/bin/python"
args = ["/absolute/skill/scripts/studio_mcp.py", "--root", "/absolute/project"]
```

Trên Windows có thể dùng dấu gạch xuôi như `C:/RPG/.venv/Scripts/python.exe`. Chỉ thay phần cấu hình tương ứng khi được yêu cầu. Không tự ghi đè danh sách server đã có hoặc dùng thư mục home làm gốc.

| Tool kèm theo | Đầu vào ví dụ | Đọc kết quả |
|---|---|---|
| studio_plan | `{"task":"convert","file":"src/tideglass.bbmodel","asset":"weapon","target":"java","tool_names":["bbmodel_info"]}` | Kế hoạch từ thư viện dự án và danh sách tên do host cung cấp, SHA-256 của tệp nếu có. Ví dụ chỉ minh họa một tên tool |
| studio_inspect | `{"file":"src/tideglass.bbmodel"}` | Tên, format, texture, clip, slot và số phần tử |
| studio_validate | `{"file":"src/tideglass.bbmodel","tier":"weapon_hd","target":"display"}` | Xem cả errors và warnings |
| studio_preview | `{"file":"src/tideglass.bbmodel","view":"hero45"}` | PNG trong bộ nhớ, có thể thêm clip, seconds và clay |
| studio_motion | `{"file":"src/boss.bbmodel","clip":"attack","ground":true}` | Các tick nghi tách khớp hoặc chìm sàn |
| studio_build_item | `{"file":"src/tideglass.bbmodel","output":"r01","item_id":"reef:tideglass","mc":"1.21.4","preset":"sword","itemsadder":"modern"}` | Tạo thư mục mới, trả đường dẫn, handoff và cảnh báo |
| studio_check_pack | `{"folder":"r01","profile":"item","mc":"1.21.4"}` | Kết quả kiểm tra tĩnh, chưa thử game |

Sáu tool lập kế hoạch, đọc và mô phỏng không ghi vào project. Chỉ `studio_build_item` tạo thư mục đầu ra. Dùng đường dẫn tương đối bên trong root, không dùng symlink. Nếu đổi tên hoặc cần thử lại, chọn `r02`. Kiểm cờ lỗi của giao thức cùng với danh sách lỗi trong báo cáo. Tệp lạ cần được đọc như dữ liệu, không được dùng làm mã để thực thi.
