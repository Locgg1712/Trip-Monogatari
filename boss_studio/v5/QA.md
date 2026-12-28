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

## V5 · Bản thử Luxtructosaurus (8 chiêu · 7 đạo cụ Zero-Shader)

**IMPLEMENTED · đã kiểm tra ngoại tuyến.** Gói thử tách biệt nằm trong `out/boss_v5_lux/` (không sửa `datapack/`, `resourcepack/`, `dist/` hay file nguồn `models/bosses/luxtructosaurus.bbmodel`).

- **Biên dịch:** `18` bộ phận thân Lux (`luxtructosaurus_v5.bbmodel`), `7` đạo cụ VFX (`v5_lux_atlas.png` `64×64` RGBA, Zero-Shader), **`718` hàm** `dp_boss/v5/lux/*`, dialog điều khiển `dialog/v5_lux_control.json` (`force/*` cho 8 chiêu + `luxmeteorstomp_dual`, `mode_auto`/`mode_manual`, `debug_on`/`debug_off`, `spawn_shelter`, `abort`).
- **Cơ chế chiến đấu cốt lõi (`DEV.md`):**
  - `LuxMeteorStomp`: khóa điểm `P`, đo trần `≥ 10.2b` (từ chối trước telegraph nếu thấp), parabol động `H = 8/12/15`, vòng `lux_warning` `×4` (`3.5b`), `12 HP` tâm / `7 HP` vành / `0` sau đá nguội, bản P3 `dual` trễ `12t` chung giới hạn `1` hit/người/lượt.
  - `LuxVolcanicEruption`: 3 miệng phun riêng (`t12/24/36`, `animate_local` theo đồng hồ từng miệng, xóa cục bộ `distance=..3`), phun `t32/44/56` (`10 HP`), nguội thành tối đa `3` đá `lux_shelter` (`240t`, giữ `tm.v5.shelter_hold`, tan `12t` sau khi hết khóa).
  - `LuxExtinctionCataclysm`: chốt khe `50°` (`lux_uplift`, khi có đá) hoặc `70°` (`lux_uplift_wide`, khi thiếu đá) qua `mark_safe_50`/`mark_safe_70` chừa tâm `r ≤ 2` nguy hiểm; quét liên tục `t40..54` (`5 HP`, nâng nếu đủ trần hoặc làm chậm nếu trần thấp), `slow_falling` gỡ riêng sau khi chạm đất, luồng nhiệt `t68` (`9 HP` loại trừ với sóng nâng ⇒ tối đa `9 HP`/người).
  - Chiêu 4–8 (`LuxBasaltJaw`, `LuxTailKiln`, `LuxAshLung`, `LuxObsidianRain`, `LuxHeartFracture` kèm nút khóa `tm.v5.heart_lock` phá trước `t32` để hủy đợt 2) đã nối đúng `contact_tick`, `cooldown_s`, `damage_cap_hp`.
- **Kiểm định ngoại tuyến (`tests/check_boss_v5_lux.py`):**
  - Khớp `8/8` mục `boss_studio/v5/skills.json`.
  - Monte Carlo AI (`30` lượt × `5` nhóm máu × `1`/`3` người): **`8/8` ID đều tới được**, `10/10` cặp chạy có đa dạng ngẫu nhiên, giữ cổng pha khi hồi máu, chặn U/CC liền kề và `air_lock`, từ chối 100% thiên thạch khi trần `< 10.2b`.
  - Bất biến hình học, 8/8 clip thân tiếp đất ở 20 TPS (`LuxMeteorStomp` thấp nhất `−0.017`, `LuxHeartFracture` `0.000`, 6 clip còn lại `0.000`), 7/7 đạo cụ đúng biên `[-16, 32]`, và `dp_lint.py --target 26.3` **`0` lỗi, `0` cảnh báo mới** trong `dp_boss/v5/`.
- **Kiểm tra thị giác ngoại tuyến (không hạt, 320px, sau khi sửa ngược dấu trục `X` trên rig `-Z` + chống đuôi `tail_base` ở Cataclysm):**

![Ba dáng trụ Lux V5 sau khi chỉnh dấu trục X và chống đuôi ở Y >= 0](lux_v5_poses.png)

  - **Readability:** **`8/10`** — phân biệt rõ 3 dáng ngay khi tắt tiếng/hạt (Núi Lửa cúi thấp về trước; Thiên Thạch nhấc chân phải + ngẩng cổ nhìn trời; Đại Họa dựng thẳng người mở ngực + đuôi chống sàn + gục đầu hồi phục).
  - **Art:** **`7/10`** — giữ nhịp sống lưng bazan nóng chảy và lộ rõ lõi ngực; điểm trừ còn lại: miệng `lower_jaw` hơi kín ở góc 3/4 và 7 đạo cụ mới render riêng ở `props.png`, chưa ghép chung trong game.
- **Còn chờ kiểm chứng thật (`TESTED`):**
  - [ ] Chạy trực tiếp trên Paper 26.3 + Vanilla Client 26.3 (1 người, tổ đội, trần thấp, hủy lượt, dỡ chunk, 2 Lux cạnh nhau, sát thương sau giáp, MSPT/`spark` và góc nhìn sát đất).
  - [ ] Xác minh `check_entity_atlas.py` trên bản `boss_v4_unified.zip` / `boss_v5_lux_unified.zip` đầy đủ (bản `--local` giữ 4 ảnh cũ có dấu cách/chữ hoa trong `textures/item/bom/`).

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
python tools/build_boss_v5_lux.py --local
python tests/check_boss_v5_lux.py
python tests/check_spirit_models.py
python tests/check_entity_atlas.py
python tests/validate.py
```
