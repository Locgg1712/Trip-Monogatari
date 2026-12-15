# TRIP MONOGATARI TEST SUITE

## Hướng dẫn sử dụng, hệ thống log và phân tích bằng AI

**Tài liệu:** `TRIP_MONOGATARI_TEST_SUITE_GUIDE_V1.md`\
**Phiên bản tài liệu:** 1.0\
**Mục tiêu triển khai:** Paper 26.3 · Java 25 · Vanilla Client\
**Plugin:** `TripMonogatariTestSuite`

------------------------------------------------------------------------

# 1. Mục đích tài liệu

Tài liệu này mô tả cách sử dụng và triển khai hệ thống kiểm thử
`TripMonogatariTestSuite`, bao gồm:

1.  Giao diện Written Book + Inventory GUI.
2.  Kiểm thử thủ công và kiểm thử tự động.
3.  Quản lý phiên kiểm thử (Test Session).
4.  Ghi log chi tiết, có cấu trúc và có thể đọc bằng AI.
5.  Xuất báo cáo sau mỗi lần kiểm thử.
6.  Quy trình đưa log cho AI để phân tích lỗi.
7.  Quy tắc an toàn để tránh ảnh hưởng server và dữ liệu gameplay thật.

`TripMonogatariTestSuite` là plugin công cụ dành cho Developer/QA.
Plugin không phải plugin gameplay và không được tự ý thay đổi cơ chế, dữ
liệu hoặc cấu hình của `TripMonogatariCore`, MythicMobs, BetterModel hay
Datapack.

## 1.1. Nguyên tắc trạng thái

Không được nhầm lẫn giữa việc đã có code và việc đã kiểm thử thành công.

  Trạng thái       Ý nghĩa
  ---------------- --------------------------------------------------
  `PROPOSED`       Mới đề xuất
  `APPROVED`       Đã duyệt thiết kế
  `IMPLEMENTING`   Đang triển khai
  `IMPLEMENTED`    Đã có code/cấu hình, chưa chứng minh live test
  `TESTING`        Đang kiểm thử
  `TESTED`         Đã vượt qua tiêu chí kiểm thử đã định nghĩa
  `FAILED`         Có assertion thất bại
  `BLOCKED`        Không thể kiểm thử do thiếu dependency/điều kiện
  `SKIPPED`        Chủ động bỏ qua

AI không được tự nâng trạng thái `IMPLEMENTED` thành `TESTED` chỉ dựa
trên việc plugin khởi động hoặc không có lỗi console.

------------------------------------------------------------------------

# 2. Tổng quan hệ thống

## 2.1. Các nhóm chức năng

  -----------------------------------------------------------------------
  Module                              Phạm vi
  ----------------------------------- -----------------------------------
  Dashboard                           Trạng thái TestSuite, dependency,
                                      session

  Location                            Teleport, waypoint, dimension, khu
                                      vực test

  Boss                                Spawn, inspect, HP, phase,
                                      mechanics, loot

  Mob                                 MythicMob, Add, Dummy, AI, aggro

  Skill Laboratory                    Registry và kiểm tra MythicMobs
                                      Skills

  Item & Equipment                    Custom item, model, attribute,
                                      recipe, Curios

  Race & Element                      8 Race, 9 Element, cooldown,
                                      persistence

  Datapack & World                    Function, loot, recipe,
                                      advancement, portal, fishing

  Player                              Profile, backpack, Waystone,
                                      GravesX, survival extensions

  Party                               Scaling, contribution, PvP/PvE

  Visual Inspection                   BetterModel, animation, hitbox, VFX

  Diagnostics                         TPS/MSPT, RAM, entities, chunks,
                                      dependencies

  Scenario Engine                     Chạy test case tự động

  Reports & AI Logs                   Lưu kết quả, xuất dữ liệu và phân
                                      tích
  -----------------------------------------------------------------------

Các con số danh mục phải được đồng bộ với `STATUS.md` và repository tại
thời điểm chạy. Không hardcode số lượng nếu registry thực tế có thể thay
đổi.

## 2.2. Giao diện Hybrid

-   Written Book: trang chủ và điều hướng nhanh.
-   Inventory GUI: chọn đối tượng, cấu hình test, xác nhận thao tác.
-   Command: điều khiển nhanh và hỗ trợ automation.

Lệnh gốc dự kiến:

``` text
/tmtest book
/tmtest gui
/tmtest status
/tmtest location
/tmtest boss
/tmtest mob
/tmtest skill
/tmtest item
/tmtest player
/tmtest scenario
/tmtest session
/tmtest report
/tmtest diagnostics
/tmtest cleanup
```

Tên lệnh và subcommand là command contract của thiết kế; cần đối chiếu
`plugin.yml` khi triển khai thực tế.

------------------------------------------------------------------------

# 3. Quy trình sử dụng cơ bản

## 3.1. Bắt đầu một phiên kiểm thử

1.  Developer đăng nhập server.
2.  Mở sách bằng `/tmtest book` hoặc GUI bằng `/tmtest gui`.
3.  Mở Dashboard và kiểm tra dependency.
4.  Chọn `Create Test Session`.
5.  Chọn chế độ:
    -   `SAFE`: chỉ quan sát, không thay đổi gameplay.
    -   `CONTROLLED`: tạo tài nguyên test tạm có ownership.
    -   `DESTRUCTIVE`: thao tác có nguy cơ thay đổi world hoặc dữ liệu;
        cần quyền riêng và xác nhận.
6.  Chọn module hoặc Scenario.
7.  Chạy test.
8.  Xem kết quả và kiểm tra cleanup.
9.  Đóng session.
10. Xuất report.

Không cho phép chạy test nguy hiểm nếu session chưa có ID hoặc không có
owner.

## 3.2. Chạy kiểm thử thủ công

Ví dụ quy trình Boss:

1.  Mở Boss Testing.
2.  Chọn Boss ID.
3.  Chọn `Spawn`.
4.  Plugin ghi entity vào registry của session.
5.  Chọn `Inspect` để đọc trạng thái.
6.  Chạy từng bài kiểm tra: HP, phase, skill, recovery, parry,
    interrupt, drop.
7.  Ghi nhận kết quả từng assertion.
8.  Chọn `Cleanup Session Entities`.
9.  Xuất report.

Direct HP Test và Combat Gate Test phải là hai test case riêng: - Direct
HP Test đặt HP tại ngưỡng để quan sát trạng thái. - Combat Gate Test gây
sát thương thật để kiểm tra Phase Gate chặn burst.

## 3.3. Chạy Scenario tự động

1.  Mở Scenario Browser.
2.  Chọn Scenario.
3.  Xem dependency và preconditions.
4.  Chọn session và safety mode.
5.  Xác nhận bắt đầu.
6.  Theo dõi step hiện tại.
7.  Khi hoàn tất, xem assertion summary.
8.  Kiểm tra cleanup status.
9.  Xuất report.

Scenario phải có timeout, cancel, pause/resume nếu được hỗ trợ, và
rollback theo khả năng đã xác minh. Không được tuyên bố rollback thành
công nếu chỉ mới gửi lệnh cleanup.

------------------------------------------------------------------------

# 4. AI-Readable Test Logs

## 4.1. Mục tiêu

Log phải phục vụ đồng thời ba đối tượng:

-   Developer: đọc nhanh lỗi và hành động đã xảy ra.
-   QA: xác định test case, expected result, actual result và bằng
    chứng.
-   AI: đọc dữ liệu máy có cấu trúc, nối sự kiện theo session, phân tích
    lỗi và đề xuất bước tái hiện.

Không chỉ ghi một dòng như `Boss test failed`. Log phải chứa đủ ngữ cảnh
để biết: - Test nào chạy? - Phiên nào chạy? - Ai chạy? - Server và
plugin version nào? - Điều kiện đầu vào là gì? - Hành động nào đã được
thực hiện? - Kết quả mong đợi và thực tế? - Assertion nào thất bại? - Có
stack trace hoặc exception không? - Cleanup có hoàn tất không?

## 4.2. Bộ file đầu ra đề xuất

Mỗi session tạo một thư mục riêng:

``` text
plugins/TripMonogatariTestSuite/
└── reports/
    └── 2026/
        └── 12/
            └── TMTS-20261215-0001/
                ├── manifest.json
                ├── summary.md
                ├── events.jsonl
                ├── assertions.jsonl
                ├── errors.jsonl
                ├── environment.json
                ├── metrics.csv
                ├── cleanup.json
                └── ai-analysis-input.md
```

Ý nghĩa:

  ----------------------------------------------------------------------------
  File                     Nội dung                    Dùng cho AI
  ------------------------ --------------------------- -----------------------
  `manifest.json`          Metadata session, versions, Rất cần
                           thời gian                   

  `summary.md`             Tóm tắt dễ đọc              Rất cần

  `events.jsonl`           Chuỗi sự kiện có cấu trúc   Rất cần

  `assertions.jsonl`       Expected/actual/pass/fail   Rất cần

  `errors.jsonl`           Exception, stack trace,     Khi có lỗi
                           error context               

  `environment.json`       Server, Java, plugin,       Rất cần
                           datapack info               

  `metrics.csv`            TPS/MSPT/RAM/entity/chunk   Khi đo hiệu năng
                           samples                     

  `cleanup.json`           Tài nguyên đã tạo và kết    Rất cần
                           quả cleanup                 

  `ai-analysis-input.md`   Prompt/context đóng gói để  Rất tiện
                           đưa cho AI                  
  ----------------------------------------------------------------------------

Các file được tạo theo cấu hình. Không cần tạo file rỗng nếu module
không sử dụng loại dữ liệu đó.

## 4.3. Quy tắc JSONL

`events.jsonl`, `assertions.jsonl` và `errors.jsonl` dùng JSON Lines: -
Mỗi dòng là một JSON object độc lập. - UTF-8. - Không ghi comment trong
JSON. - Timestamp ISO-8601 UTC. - Có `session_id` trên mọi record. - Có
`event_id` duy nhất. - Không ghi thông tin nhạy cảm.

Ví dụ `events.jsonl`:

``` json
{"schema_version":1,"event_id":"evt-000001","timestamp":"2026-12-15T04:10:00.120Z","session_id":"TMTS-20261215-0001","level":"INFO","module":"BOSS","event":"SESSION_STARTED","actor_uuid":"00000000-0000-0000-0000-000000000000","world":"world","message":"Boss test session started"}
{"schema_version":1,"event_id":"evt-000002","timestamp":"2026-12-15T04:10:02.100Z","session_id":"TMTS-20261215-0001","level":"INFO","module":"BOSS","event":"ENTITY_SPAWNED","entity_uuid":"00000000-0000-0000-0000-000000000001","mob_id":"TRIP_BOSS_TREMORZILLA","ownership":"SESSION"}
{"schema_version":1,"event_id":"evt-000003","timestamp":"2026-12-15T04:10:03.100Z","session_id":"TMTS-20261215-0001","level":"INFO","module":"BOSS","event":"BOSS_INSPECTED","mob_id":"TRIP_BOSS_TREMORZILLA","health":1000.0,"max_health":1000.0}
```

UUID trong ví dụ chỉ là dữ liệu minh họa, không phải UUID của người chơi
hoặc server thật.

## 4.4. Assertion record

Mỗi assertion phải có: - `test_id` - `step_id` - `assertion_id` -
`expected` - `actual` - `status` - `evidence` - `duration_ms`

Ví dụ:

``` json
{"schema_version":1,"session_id":"TMTS-20261215-0001","test_id":"BOSS_PHASE_GATE","step_id":"phase-65","assertion_id":"boss-health-gate","expected":{"health_floor_percent":65},"actual":{"health_percent":65.0,"phase_transition_started":true},"status":"PASS","evidence":["evt-000021","evt-000022"],"duration_ms":12}
```

Không ghi `PASS` nếu không có dữ liệu actual hoặc assertion không thực
sự được thực thi. Khi không thể quan sát kết quả, dùng `INCONCLUSIVE`
hoặc `BLOCKED`.

## 4.5. Error record

Ví dụ:

``` json
{
  "schema_version": 1,
  "session_id": "TMTS-20261215-0001",
  "error_id": "err-000004",
  "timestamp": "2026-12-15T04:10:05.000Z",
  "module": "MYTHICMOBS",
  "operation": "SKILL_EXECUTION",
  "target_id": "ExampleSkill",
  "exception_class": "java.lang.IllegalStateException",
  "message": "Illustrative error message",
  "stack_trace": ["com.example.TestClass.run(TestClass.java:42)"],
  "related_event_ids": ["evt-000010"],
  "severity": "ERROR",
  "reproducible": "UNKNOWN"
}
```

Stack trace phải được lưu đầy đủ trong file nội bộ khi có thể. Bản chia
sẻ AI có thể giới hạn độ dài nhưng phải ghi rõ đã bị rút gọn.

## 4.6. Environment manifest

`environment.json` cần ghi: - Minecraft version. - Paper
build/version. - Java runtime version. - Operating system. - Plugin
name/version/enabled state. - MythicMobs version. - BetterModel
version. - TripMonogatariCore version. - Datapack enabled list và pack
status nếu đọc được. - Resource pack build/version nếu có dữ liệu. -
TestSuite version. - Scenario version. - Config hash hoặc config
revision, không cần dump secret.

Nếu không đọc được một giá trị, ghi `null` hoặc `UNKNOWN`, không đoán.

## 4.7. Metrics

`metrics.csv` có thể dùng các cột:

``` csv
timestamp,session_id,tps_1m,mspt_avg,mspt_p95,heap_used_mb,heap_max_mb,entities,loaded_chunks,active_test_tasks
```

Quy định: - Ghi timestamp cho mỗi sample. - Ghi đơn vị rõ ràng. - Không
giả lập dữ liệu thiếu. - Ghi `NA` nếu một metric không khả dụng. - Ghi
interval lấy mẫu vào manifest. - Không tuyên bố spark integration có sẵn
nếu chưa xác minh API.

## 4.8. Cleanup report

`cleanup.json` cần ghi: - Entity session-owned đã tạo. - Entity đã
xóa. - Entity đã mất trước cleanup. - Task đã hủy. - Temporary marker đã
xóa. - Temporary inventory/state đã khôi phục. - World/block changes nếu
có. - Lỗi cleanup. - Trạng thái cuối: `CLEAN`, `PARTIAL`, `FAILED`.

Không được dùng lệnh xóa hàng loạt entity để thay thế ownership
registry.

------------------------------------------------------------------------

# 5. AI Analysis Workflow

## 5.1. Cách đưa log cho AI

Quy trình thủ công:

1.  Mở thư mục report của session.
2.  Kiểm tra `summary.md`.
3.  Chọn các file `manifest.json`, `summary.md`, `events.jsonl`,
    `assertions.jsonl`, `errors.jsonl`, `environment.json`.
4.  Đính kèm các file cho AI.
5.  Dùng prompt mẫu ở phần 5.3.
6.  Yêu cầu AI chỉ ra bằng chứng bằng `event_id`, `assertion_id` hoặc
    `error_id`.
7.  Developer xác minh đề xuất trước khi sửa code/config.

Nếu file log lớn: - Gửi `summary.md` và `manifest.json` trước. - Gửi
riêng `errors.jsonl`. - Gửi các event quanh thời điểm lỗi. - Gửi metrics
nếu lỗi liên quan hiệu năng. - Không cắt bỏ các dòng liên quan mà không
ghi rõ phạm vi bị lược bỏ.

## 5.2. AI không được làm gì

AI phải tuân thủ:

1.  Không bịa event, stack trace, version hoặc kết quả.
2.  Không tự kết luận nguyên nhân gốc khi chỉ có tương quan.
3.  Phân biệt `OBSERVED`, `INFERRED` và `UNKNOWN`.
4.  Không biến `INCONCLUSIVE` thành `PASS`.
5.  Không kết luận một plugin khác bị lỗi nếu log chưa chứng minh.
6.  Không tự ý sửa file hoặc chạy lệnh server.
7.  Không đề xuất xóa world, database hoặc dữ liệu người chơi như bước
    xử lý đầu tiên.
8.  Không coi log thiếu dữ liệu là bằng chứng hệ thống hoạt động tốt.
9.  Luôn chỉ ra dữ liệu còn thiếu cần thu thập.
10. Đề xuất cách tái hiện lỗi trước khi đưa ra giải pháp lớn.

## 5.3. Prompt chuẩn cho AI

Sao chép prompt sau khi đính kèm các file report:

``` text
Bạn là QA Analyst chuyên phân tích log Minecraft Paper, Java,
MythicMobs, BetterModel, Datapack và plugin Trip Monogatari.

Hãy phân tích các file log được đính kèm.

QUY TẮC:
1. Chỉ kết luận từ dữ liệu có trong file.
2. Không bịa thông tin, event, stack trace hoặc version.
3. Phân biệt rõ OBSERVED, INFERRED và UNKNOWN.
4. Mọi phát hiện phải trích event_id, assertion_id hoặc error_id.
5. Nếu thiếu dữ liệu, nói rõ cần log nào.
6. Không tự đề xuất xóa world/database/player data.
7. Không khẳng định lỗi thuộc plugin nào nếu chưa đủ bằng chứng.
8. Phân biệt lỗi code, lỗi cấu hình, thiếu dependency,
   sai điều kiện test và lỗi môi trường.

HÃY TRẢ KẾT QUẢ THEO CẤU TRÚC:

A. EXECUTIVE SUMMARY
- Session ID
- Scenario/Test ID
- Tổng số PASS/FAIL/BLOCKED/INCONCLUSIVE
- Mức độ nghiêm trọng
- Kết luận tổng quan

B. ENVIRONMENT
- Paper/Minecraft version
- Java version
- Plugin dependencies
- Các thành phần UNKNOWN

C. FAILURE ANALYSIS
Với mỗi lỗi:
- Failure ID
- Module
- Mô tả
- Bằng chứng (event_id/assertion_id/error_id)
- Expected vs Actual
- Mức độ tin cậy
- Nguyên nhân có thể
- Dữ liệu còn thiếu

D. ROOT CAUSE HYPOTHESES
Xếp giả thuyết theo mức độ bằng chứng:
- Confirmed
- Strongly supported
- Possible
- Unknown

E. REPRODUCTION STEPS
Viết các bước tái hiện dựa trên log.
Nếu thiếu dữ liệu thì đánh dấu bước chưa xác minh.

F. RECOMMENDED FIXES
Với mỗi đề xuất:
- File/class/config có khả năng liên quan
- Thay đổi đề xuất
- Rủi ro
- Cách kiểm chứng sau khi sửa
Không giả định tên file/class không xuất hiện trong nguồn.

G. REGRESSION TESTS
Đề xuất test cần chạy lại sau khi sửa.

H. DATA QUALITY
- Log thiếu gì?
- Có timestamp/event bị lệch không?
- Có event trùng không?
- Có assertion không có evidence không?
- Cleanup có hoàn tất không?

I. FINAL VERDICT
PASS / FAIL / BLOCKED / INCONCLUSIVE.
Giải thích rõ lý do và không nâng cấp trạng thái nếu thiếu bằng chứng.
```

## 5.4. AI Output Format

AI nên trả kết quả có thể lưu lại:

``` text
ai-review/
└── TMTS-20261215-0001/
    ├── analysis.md
    ├── findings.json
    └── recommended-regression-tests.md
```

`findings.json` có thể dùng schema:

``` json
{
  "session_id": "TMTS-20261215-0001",
  "verdict": "INCONCLUSIVE",
  "findings": [
    {
      "id": "F-001",
      "severity": "HIGH",
      "classification": "POSSIBLE",
      "module": "BOSS",
      "description": "Illustrative finding",
      "evidence_ids": ["evt-000021"],
      "recommended_action": "Collect additional evidence",
      "verification_test": "BOSS_PHASE_GATE"
    }
  ]
}
```

Đây chỉ là ví dụ định dạng, không phải kết quả kiểm thử thật.

------------------------------------------------------------------------

# 6. Phân loại lỗi và mức độ ưu tiên

  -----------------------------------------------------------------------
  Severity                Ý nghĩa                 Ví dụ
  ----------------------- ----------------------- -----------------------
  `CRITICAL`              Có nguy cơ mất dữ liệu  Cleanup xóa
                          hoặc ảnh hưởng nghiêm   entity/world không
                          trọng server            thuộc session

  `HIGH`                  Chức năng cốt lõi không Boss Phase Gate sai
                          hoạt động               

  `MEDIUM`                Một phần chức năng lỗi  Skill phụ không kích
                                                  hoạt

  `LOW`                   Lỗi hiển thị hoặc thông GUI lore sai
                          tin                     

  `INFO`                  Thông tin, không phải   Session bắt đầu
                          lỗi                     
  -----------------------------------------------------------------------

Phân loại nguyên nhân:

-   `CODE`
-   `CONFIG`
-   `DEPENDENCY`
-   `DATAPACK`
-   `RESOURCE_PACK`
-   `ENVIRONMENT`
-   `TEST_SETUP`
-   `PERMISSION`
-   `PERFORMANCE`
-   `UNKNOWN`

Không gán loại nguyên nhân nếu chưa có đủ bằng chứng.

------------------------------------------------------------------------

# 7. Bảo mật và quyền riêng tư của log

Log có thể chứa UUID, tên người chơi, vị trí trong world, nội dung cấu
hình và stack trace.

Yêu cầu: - Dùng UUID thay cho tên người chơi trong dữ liệu nội bộ khi
phù hợp. - Có chế độ redact trước khi chia sẻ. - Không ghi password,
token, API key hoặc thông tin đăng nhập. - Không tự động upload log ra
dịch vụ bên ngoài. - AI analysis mặc định là quy trình Developer chủ
động tải file lên. - Cho phép cấu hình thời gian lưu report. - Ghi audit
khi report bị xóa hoặc export. - Không ghi chat người chơi mặc định. -
Không ghi nội dung inventory đầy đủ của người chơi thật nếu không cần
cho test.

Cấu hình đề xuất:

``` yaml
logging:
  enabled: true
  format:
    - JSONL
    - MARKDOWN
  include_stack_traces: true
  include_metrics: true
  metrics_interval_seconds: 5

  privacy:
    redact_player_names: true
    redact_chat: true
    redact_secrets: true
    export_requires_confirmation: true

  retention:
    days: 30
    max_sessions: 500

ai:
  generate_analysis_bundle: true
  auto_upload: false
  include_environment: true
  include_events: true
  include_assertions: true
  include_errors: true
```

`auto_upload` phải mặc định `false`. Plugin chỉ tạo file local, không tự
gửi dữ liệu ra ngoài.

------------------------------------------------------------------------

# 8. Scenario mẫu và báo cáo

## 8.1. Ví dụ Scenario Boss

``` yaml
id: BOSS_TREMORZILLA_FULL
name: Tremorzilla Full Encounter
version: 1

requirements:
  plugins:
    - MythicMobs
    - BetterModel
    - TripMonogatariCore

session:
  safety_mode: CONTROLLED
  timeout_seconds: 300

steps:
  - id: check_dependencies
    action: system.check_dependencies

  - id: teleport
    action: location.teleport
    target: tremorzilla_arena

  - id: summon
    action: boss.summon
    mob_id: TRIP_BOSS_TREMORZILLA

  - id: inspect
    action: boss.inspect
    assertions:
      - entity_exists
      - health_valid

  - id: phase_gate
    action: boss.combat_gate_test
    thresholds:
      - 65
      - 45
      - 35

  - id: skill_checks
    action: boss.skill_smoke_test

  - id: cleanup
    action: session.cleanup

report:
  include_events: true
  include_assertions: true
  include_metrics: true
  generate_ai_bundle: true
```

Các action và assertion trong YAML là tên giao kèo thiết kế. Khi triển
khai phải có registry xác nhận action tồn tại, tham số hợp lệ và adapter
khả dụng. Không được chạy action chưa đăng ký.

## 8.2. Ví dụ Summary Markdown

``` markdown
# Test Session Summary

- Session: TMTS-20261215-0001
- Scenario: BOSS_TREMORZILLA_FULL
- Status: FAILED
- Started: 2026-12-15T04:10:00Z
- Ended: 2026-12-15T04:12:30Z

## Results

| Status | Count |
|---|---:|
| PASS | 12 |
| FAIL | 1 |
| BLOCKED | 0 |
| INCONCLUSIVE | 1 |

## Failures

### F-001: Phase gate assertion

- Expected: HP floor 65%
- Actual: 61%
- Evidence: assertion-0007
- Severity: HIGH
- Classification: UNKNOWN

## Cleanup

- Session entities created: 1
- Removed: 1
- Remaining: 0
- Cleanup status: CLEAN

## Verdict

FAILED

AI review is required. Root cause is not confirmed.
```

Ví dụ trên chỉ minh họa cấu trúc report.

------------------------------------------------------------------------

# 9. Quy trình QA chính thức cho Trip Monogatari

1.  Kiểm tra `STATUS.md` để xác định trạng thái hiện tại.
2.  Kiểm tra Paper, Java và plugin dependencies.
3.  Chạy static validation hiện có, ví dụ `python tests/validate.py`.
4.  Chạy build/unit tests của `TripMonogatariCore` khi cần, trên JDK 25.
5.  Khởi động server test.
6.  Chạy `SERVER_SMOKE_TEST`.
7.  Chạy các Scenario theo module.
8.  Kiểm tra report và cleanup.
9.  Đưa log cho AI phân tích nếu có lỗi hoặc kết quả bất thường.
10. Developer xem xét đề xuất, sửa code/config.
11. Chạy regression tests.
12. Chỉ đánh dấu `TESTED` khi tiêu chí nghiệm thu đã đạt và có bằng
    chứng.

Không dùng TestSuite để thay thế các công cụ static validation hiện có.
TestSuite bổ sung runtime testing và report tập trung.

------------------------------------------------------------------------

# 10. Checklist nghiệm thu AI Logging

## Logging Core

-   [ ] Mỗi session có thư mục report riêng.
-   [ ] Mọi record có session ID.
-   [ ] Timestamp dùng ISO-8601 UTC.
-   [ ] JSONL parse được.
-   [ ] Event ID không trùng trong session.
-   [ ] Assertion có expected và actual.
-   [ ] Error có exception context.
-   [ ] Environment manifest có version.
-   [ ] Cleanup report được tạo.
-   [ ] Log không chứa secret.

## AI Readability

-   [ ] AI có thể đọc summary.
-   [ ] AI có thể nối event theo session.
-   [ ] Assertion dẫn tới evidence ID.
-   [ ] Error dẫn tới related event ID.
-   [ ] Metrics có đơn vị và timestamp.
-   [ ] Log thiếu dữ liệu được đánh dấu.
-   [ ] AI prompt yêu cầu trích dẫn evidence.
-   [ ] AI không tự nâng verdict.
-   [ ] Report có thể tái sử dụng cho regression review.

## Safety

-   [ ] Không auto-upload.
-   [ ] Có redact.
-   [ ] Có retention.
-   [ ] Export có permission.
-   [ ] Cleanup chỉ xử lý tài nguyên session-owned.

------------------------------------------------------------------------

# 11. Definition of Done cho AI Logging

AI Logging chỉ được coi là hoàn thành khi:

1.  Một session thủ công sinh đủ manifest, summary, events, assertions
    và cleanup report.
2.  Một Scenario tự động sinh report tương tự.
3.  Một lỗi giả lập được ghi thành error record có liên kết event.
4.  JSONL và JSON parse hợp lệ.
5.  Có thể đưa bundle cho AI và AI xác định đúng session/test/failure.
6.  Các kết luận AI có evidence reference.
7.  Không có dữ liệu nhạy cảm ngoài chính sách.
8.  Không có cơ chế tự động upload.
9.  Report vẫn đọc được sau khi server restart.
10. Cleanup và trạng thái session được phản ánh chính xác.

**Nguyên tắc cuối:** AI là trợ lý phân tích QA, không phải nguồn sự thật
thay thế runtime. Log là bằng chứng; AI diễn giải bằng chứng; Developer
xác minh và quyết định sửa đổi.
