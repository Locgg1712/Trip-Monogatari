# Từ thiết kế đến VFX đọc được trong trận

## Hình khối và tỷ lệ

Đánh dấu trục chính, các mốc theo chiều dài và khoảng trống. Chọn độ dài bằng cách so vật cầm với tay người chơi. Tọa độ ảnh có phối cảnh chỉ cho tỷ lệ gần đúng. Khi có bản nguồn, ưu tiên đo trên model. Đặt ảnh so sánh cạnh nhau, giữ nguyên tỷ lệ và góc, thêm lề nếu cần. Với vũ khí xem [công thức dựng và Display](weapon_modeling_majestica.md).

Tạo bảng nhỏ cho mỗi kỹ năng trước khi dựng. Chốt hướng lực, thời điểm báo hiệu, điểm neo, phạm vi ảnh hưởng, nhịp va chạm, màu chủ đạo và điều kiện dọn hiệu ứng. Ví dụ nội bộ dưới đây dùng tick kể từ khi bắt đầu.

| Tick | Chuyển động | Gameplay | Âm nếu cần |
|---|---|---|---|
| 0–2 | Thu vệt sát tay, giữ trống vùng mục tiêu | Báo trước, cho phép hủy | Lấy đà |
| 3 | Mở nhanh theo cung | Chụp hướng ra đòn | Vung |
| 4–5 | Vệt rõ nhất tại điểm va chạm | Kiểm va chạm ở tick 4, mỗi mục tiêu một lần | Phát tiếng chạm nếu trúng |
| 6–11 | Co mỏng dọc theo hướng lực | Kết thúc sát thương | Đuôi âm ngắn |
| 12 | Dọn phần dư | Hủy tác vụ và entity | Dừng loop nếu có |

## Hình theo chức năng

- **Chém** · Vệt lưỡi liềm thu cả hai đầu. Thử một mảng có alpha trước, sau đó tăng số đoạn nếu cận cảnh thấy góc gãy. Khi cần uốn theo xương thử 8–16 đoạn rồi giảm tới mức giữ được hình. Đầu sáng đi trước, đuôi rơi sau tay.
- **Đâm** · Trục dài theo hướng đánh, mũi nhọn là điểm mạnh nhất. Vòng xung kích xuất hiện tại điểm chạm. Giữ đường đi dễ đọc từ góc người bị nhắm.
- **Vùng mặt đất** · Mép ngoài xác định bán kính, tâm nhẹ hơn để nhìn được chân và đường thoát. Kiểm cả từ trên cao và ngang tầm mắt.
- **Phép duy trì** · Một vòng lặp tiết chế, có thời lượng tối đa và đường dọn khi người chơi đổi vật hoặc mất kết nối.

Với phong cách anime, thử biên tối có màu, thân chuyển sắc theo hướng và lõi sáng hẹp khoảng 5–8% bề rộng. Giữ alpha liên tục nếu engine thực sự hỗ trợ, kiểm từ hai phía và thử nền sáng lẫn tối. Chỉ tăng độ phân giải lên 256 hoặc 512 khi ảnh cận cho thấy cần. Không tăng bloom để bù hình khối kém rõ. Đọc [Nano Banana 3 và UV](ai_concept_to_bbmodel.md) cho phần tạo vật liệu. Không dùng bộ lọc cutout cho hiệu ứng mờ dần.

## Lấy pose và kiểm tra

Dùng [bbmodel MCP](mcp.md) để kiểm tên và lấy pose từ clip thật. Thời điểm giây bằng tick chia 20. Một clip dài 12 tick tương đương 0.60 s. Thử giữ đỉnh bằng hai key bằng nhau, kiểm xem đường cong có vượt mức giữa hai key không. Thử linear hoặc step khi cần. Nếu phần mềm không hỗ trợ thay đổi alpha, cân nhắc co bề rộng hoặc dùng frame texture theo engine.

```bash
python scripts/bbmodel_studio.py validate sweep.bbmodel --tier vfx --target bettermodel --vfx --strict-rig
python scripts/bbmodel_studio.py contact-sheet sweep.bbmodel --anim sweep --times 0.1,0.15,0.2,0.25,0.4,0.55 --out qa/sweep.png
```

Dùng đúng tên clip và thời lượng thực tế. So tick báo hiệu, đỉnh, giữ và tan với gameplay. Mô phỏng có thể tự căn lại từng khung, cần xem ở camera cố định để kết luận về chuyển động và khoảng cách. Hiệu ứng Bedrock đi qua cặp công cụ particle riêng. Không dùng tệp này cho BetterModel Java.
