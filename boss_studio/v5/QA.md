# Kiểm tra model và hoạt ảnh

**IMPLEMENTED · đã kiểm tra ngoại tuyến.** Mốc đối chiếu là `be884ac`. Bản thử V4 dùng nguồn trong [models/bosses](../../models/bosses). Bảy mẫu Lux V5 nằm riêng trong [models/vfx/lux](../../models/vfx/lux) và chưa tham gia trận đánh. Lần sửa này giữ nguyên ID, nhịp gây sát thương và AI.

## V4 · Tiếp đất

Bộ quét ban đầu ghi nhận 22 chiêu trên cạn có điểm thấp nhất dưới −0,5 đơn vị Blockbench. Sau khi chỉnh, cả 51 chiêu áp dụng kiểm tra mặt đất đều đạt ngưỡng này ở 20 mẫu/giây. Sai số cho phép là 1/32 khối. Ba chiêu bơi của Hullbreaker và `ImmortalBurrowAmbush` được phép đi qua mặt phẳng nền. Cả 55 chiêu đều được kiểm tra biến đổi xương.

| Mốc | Y thấp nhất trước | Sau | Thay đổi |
|---|---:|---:|---|
| MarrowPlagueNova t10 | −18,85 | +0,17 | Giảm độ cúi của thân, chuyển lực sang cổ và đuôi |
| MarrowBlightCleave t16 | −16,47 | −0,41 | Giữ hông gần ngang khi vặn thân, đặt lại chân trụ |
| TremorNuclearMeltdown t24 | −8,36 | 0,00 | Giảm góc gập cộng dồn trên tám đốt đuôi |

![So sánh cùng tick với đường ngang ở Y bằng 0](ground.png)

- [x] Chỉnh chân, móng, cánh, vũ khí, vạt áo hoặc đuôi của 12 boss. Tách tên xương chân và cánh Warped Mosco, thêm tiền tố đốt cho giáp Void Worm. Giữ UUID xương.
- [x] Kiểm tra cấu trúc và ảnh nhúng của 22 boss, 8 tinh linh và 8 động vật. Trình kiểm tra một atlas chỉ nhận bản sao trong bộ nhớ sau khi xác nhận các mặt không tham chiếu ảnh phụ.
- [x] Dựng bản thử 22 rig, 375 bộ phận, kiểm tra 55 clip, liên kết pose, hồi chiêu, AI, atlas và nguồn chuẩn. Bộ kiểm tra dự án qua, dp_lint còn ba cảnh báo ngoài phần sửa ở hai lệnh chuyển chiều trong `enter_realm` và advancement `give_starter_book`.
- [ ] Thử trên Paper 26.3 và client vanilla. Bắt đầu với các mốc ở bảng trên, tiếp đến kiểm tra đổi pha, ngắt chiêu, góc nhìn thấp, nền dốc và độ lệch khi nội suy giữa hai lần cập nhật. Bản dựng local chỉ có tài nguyên Trip.

## V5 · Đạo cụ Lux

Cả 7 mẫu qua kiểm tra hình học Java của profile display. Sáu cảnh báo khoảng cách trục xoay còn lại nằm ở `corona`, `rune`, `wave` của hai mẫu, `rim` và `clock`. Những bộ phận này bao quanh tâm rỗng nên gốc đặt ở tâm. Vòng, dấu cộng, khe sóng, mảnh lửa và tinh thể rời có thể được công cụ báo là các cụm tách biệt. Xem [tỉ lệ gốc và mốc thời gian](MODEL.md) trước khi ghép.

![Bảy mẫu Lux cùng hai boss đổi tên xương, khung đầu dùng màu đất sét](props.png)

Tự đánh giá bản dựng không hạt ở góc xiên đạt 7/10 về độ dễ đọc và 7/10 về tạo hình. Có thể nhận ra khe và dấu tâm, nhưng cần kiểm tra góc nhìn sát đất, nền tuyết, độ tương phản khi tắt hạt và nhịp cảnh báo trong game. Chưa có đánh giá độc lập từ người chơi.

## Công cụ và cách chạy lại

Nguồn [MythicExpansion tại dba9156](https://github.com/Locgg1712/MythicExpansion/tree/dba9156c988348cc42566a184b34373155b78569/.agents/skills) trên nhánh `feat/mc-art-direction-skill-and-env`. Ba skill trong `.agents/skills` gồm `minecraft-rpg-3d-modeling`, `mc-combat-vfx-art-direction` và `mc-classpack-recreation`. Cài trong phạm vi repo. Máy chủ MCP được kiểm tra qua stdio cục bộ, không yêu cầu plugin trên Paper.

Từ gốc repo, dùng Python 3.12 trong môi trường ảo. Dùng `requirements.txt` nếu chỉ cần kiểm tra file và bỏ qua bước MCP.

```sh
studio=.agents/skills/minecraft-rpg-3d-modeling
python -m pip install -r "$studio/requirements-mcp.txt"
(cd "$studio/scripts" && python -m unittest test_router test_pipeline)
python "$studio/scripts/test_mcp.py"
python boss_studio/v5/build_props.py
python tests/check_art_models.py
python tools/build_boss_v4.py --local
python tests/check_skill_clips.py --local
python tests/check_v4_ai.py
python tests/check_boss_studio.py
python tests/check_spirit_models.py
python tests/check_entity_atlas.py
python tests/validate.py
```
