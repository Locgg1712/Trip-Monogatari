# Trip Monogatari · Model boss V4

Mở [models/bosses](../models/bosses) để chỉnh 22 model trong Blockbench. [Shogun](../models/bosses/master_samurai.bbmodel) có sẵn texture và các clip V4 trong Animate. Xem [hướng dẫn dựng và kiểm tra](BOSS_V4.md).

Các bản màu, chuyển động nghỉ và bản dựng trung gian V1–V3 được lưu trong [lịch sử trước khi dọn](https://github.com/Locgg1712/Trip-Monogatari/tree/c3e1b5e/boss_studio). Các ảnh cũ chỉ dùng để đối chiếu.

## Thiết kế V5

[100 chiêu và phân công dev, model](v5/README.md) gồm 45 mã mới và 6 mẫu đạo cụ Lux. Bản này chưa gắn vào server.

## Trên máy Windows

Từ thư mục dự án chạy `./tools/check_boss_local.ps1`. Script ưu tiên Temurin 25 trong thư mục .jdks và khôi phục biến môi trường khi xong. Chạy thử thật cần Paper 26.3, Java 25 và Vanilla Client 26.3. Cấu hình Prism có Fabric chưa đủ để ghi TESTED.

## Cấu hình dự kiến cho Codex Cloud

Chọn kho Locgg1712/Trip-Monogatari và nhánh đã đồng bộ. Dùng Python 3.12 trở lên. Lệnh cài trong giai đoạn thiết lập môi trường

```sh
python -m pip install -r boss_studio/requirements.txt
```

Kiểm tra từ gốc kho sau khi nhận mã

```sh
python tests/check_boss_studio.py
python tests/validate.py
python .agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py --dp datapack/trip_monogatari --rp resourcepack/trip_monogatari --target 26.3
```

Các phép thử này không mở Blockbench và không thay thế kiểm thử trong game. Không đưa thông tin đăng nhập, thư mục thế giới hay cấu hình MCP cá nhân vào Git. Khi có kết quả trên GitHub, kiểm tra nhánh và thay đổi chưa lưu trong Antigravity trước khi đồng bộ. Không ghi đè thay đổi cục bộ nếu hai nơi cùng sửa một tệp.

## Cập nhật chuyển động

Sau khi sửa mốc thời gian trong mã, chạy `python tools/build_boss_v4.py --local`. Đối chiếu các tệp tương ứng trong `out/boss_v4_local/models/` và `models/bosses/`, cập nhật những clip vừa đổi rồi chạy `python tests/check_boss_studio.py`. Chỉ thư mục `models/bosses/` chứa nguồn được theo dõi trong Git.
