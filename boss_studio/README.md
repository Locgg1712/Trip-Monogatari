# Trip Monogatari · Bàn giao bản thử boss

**Bản thử mới trên nhánh V4** · [22 rig và gameplay 20 trận](BOSS_V4.md) · [Ảnh 21 model tiếp theo](remaster_v3/lineup.png). Các ghi chú bên dưới mô tả đợt Shogun trước đó.

Nhánh cục bộ `codex/boss-remaster-v4`. [Đề xuất V4](../specs/DE_XUAT_BOSS_DATAPACK_V4.md) đang ở trạng thái PROPOSED. Mở [Shogun V3.1](shogun_v3/shogun_muramasa_v3_1.bbmodel) trong Blockbench, chọn Animate rồi chọn blade_storm. Bản V3 dùng để đối chiếu. Hai clip đã đổi là blade_storm và skill_2. Bản thử chưa được đưa vào resource pack.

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

## Tái tạo tài sản khi cần

Các lệnh bên dưới ghi đè bản thử tương ứng. Giữ bản chỉnh tay riêng trước khi chạy. Model gốc nằm trong models/bosses.

1. `python tools/boss_studio.py` dựng màu V1 và ảnh so sánh.
2. `python tools/boss_gaze.py` lấy V1 để tạo chuyển động nghỉ V2.
3. `python tools/build_shogun_v3.py` lấy model gốc để tạo Shogun V3.1. Giữ lại V3 làm mẫu so sánh.
