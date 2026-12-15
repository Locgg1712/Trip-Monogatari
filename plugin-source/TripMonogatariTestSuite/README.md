# TripMonogatariTestSuite (Paper 26.3 · Java 25 LTS)

Plugin công cụ kiểm thử QA & xuất log có cấu trúc đọc bằng AI cho **Trip Monogatari**, triển khai theo [`TRIP_MONOGATARI_TEST_SUITE_GUIDE_V1.md`](../../TRIP_MONOGATARI_TEST_SUITE_GUIDE_V1.md).

> **Nguyên tắc an toàn:** Đây là plugin Developer/QA thuần túy — **không** sửa cơ chế gameplay hay dữ liệu của `TripMonogatariCore`, `MythicMobs`, `BetterModel`, `GravesX` hay Datapack. Mặc định **local-only (`auto_upload: false`)**, có chế độ redact secret/tên người chơi và chỉ cleanup tài nguyên thuộc ownership của phiên test hiện tại.

## Build & Test (JDK 25 LTS)

```powershell
$env:JAVA_HOME = "C:\Users\Admin\.jdks\temurin-25"
gradle clean test build --no-daemon
```

File đầu ra: `build/libs/TripMonogatariTestSuite-1.0.0.jar`.

## Lệnh gốc (`/tmtest`, alias `/tmts`)

- `/tmtest book` — Mở Written Book điều hướng nhanh (không làm bẩn túi đồ).
- `/tmtest gui` — Mở Inventory GUI Dashboard, Boss Browser động, Scenario Browser.
- `/tmtest status` — Kiểm tra dependency, registry động & phiên hiện tại.
- `/tmtest session <create <SAFE|CONTROLLED|DESTRUCTIVE>|confirm <token>|info|close>`
- `/tmtest location <list|set <name>|tp <name>>`
- `/tmtest boss <list|spawn <id>|inspect|directhp <pct>|combatgate [pct]|cleanup>`
- `/tmtest mob <list|spawn <id>|dummy>`
- `/tmtest skill <list|search <query>|cast <skill_id>>`
- `/tmtest item inspect` · `/tmtest player inspect [player]`
- `/tmtest scenario <list|run <id>|status|pause|resume|cancel>`
- `/tmtest report <export|list|ai-prompt>`
- `/tmtest diagnostics` · `/tmtest cleanup`

## Thư mục Report đầu ra

```text
plugins/TripMonogatariTestSuite/reports/<YYYY>/<MM>/TMTS-YYYYMMDD-NNNN/
├── manifest.json
├── summary.md
├── events.jsonl
├── assertions.jsonl
├── errors.jsonl          (chỉ tạo khi có lỗi)
├── environment.json
├── metrics.csv           (chỉ tạo khi có sample)
├── cleanup.json
└── ai-analysis-input.md  (kèm sẵn prompt QA chuẩn §5.3)
```
