# DANH MỤC CÔNG CỤ & HẠ TẦNG — TRIP MONOGATARI

> Tài liệu tổng kê toàn bộ **công cụ phát triển, thư viện, MCP AI và plugin server dùng chung** đang sẵn có cho dự án mới **Trip Monogatari** (không kế thừa nội dung/cốt truyện của dự án cũ).
> Xem quy trình chuyển mod & quy tắc **Cổng duyệt Model Boss** tại [`specs/HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md`](specs/HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md).

---

## 1. Công cụ Datapack, Resource Pack & Model 3D (đã cài trên máy)

| Công cụ | Phiên bản | Vị trí / Cách gọi | Công dụng chính |
|---|---|---|---|
| **Beet** | `v0.122.0` | `beet` (`C:\Users\Admin\.local\bin\beet.exe`) | Build datapack & resource pack bằng Python, watch file, liên kết world thử, xuất `.zip` hoặc thư mục |
| **Bolt / Mecha** | `bolt 0.53.0` · `mecha 0.107.0` | Cài sẵn trong môi trường `beet` | Viết `.mcfunction` kèm scripting Python lúc biên dịch — rất hợp để sinh hàng loạt skill boss/biến thể |
| **Smithed Weld** | `smithed 0.22.1` | `weld` (`C:\Users\Admin\.local\bin\weld.exe`) | Gộp nhiều datapack và resource pack (kèm thư viện) vào một gói sạch xung đột |
| **Spyglass (VS Code)** | `v4.15.3` (+ syntax `.mcfunction` `v1.0.1`) | Extension `SPGoding.datapack-language-server` trong VS Code | Kiểm tra lỗi cú pháp command, SNBT, JSON datapack ngay khi gõ không cần `/reload` |
| **Template `yo beet`** | `yo 8.1.0` + `generator-beet` | `yo.cmd beet` (PowerShell) hoặc `yo beet` (CMD) | Tạo nhanh khung thư mục dự án Beet (datapack + resource pack) |
| **Blockbench** | `v5.2.4` | `C:\Users\Admin\AppData\Local\Programs\Blockbench\Blockbench.exe` | Dựng & làm animation model 3D (item, boss). *Ghi chú: cài thêm plugin nội bộ **Animated Java** trong Blockbench (`File → Plugins`) để test Cổng duyệt Model Boss nhánh Datapack* |

---

## 2. Hỗ trợ AI / MCP (đã kết nối sẵn trong Antigravity)

| MCP Server | Phiên bản / Đường dẫn | Trạng thái | Công dụng |
|---|---|---|---|
| **MineCode MCP** (`minecode`) | `minecode-mcp 0.6.0` + `datapack-emulator 0.5.0` (`C:\Users\Admin\.local\bin\minecode.exe`) | **Đã cài & đang hoạt động** (`C:\Users\Admin\.gemini\config\mcp_config.json`) | Tra cứu Minecraft Wiki, Spyglass registries/commands/block states, Misode presets/generators, Mojira; kiểm tra cú pháp/phiên bản/cấu trúc pack; chạy giả lập kiểm thử datapack (`emulator_check`, `emulator_run`, `emulator_test`) |
| **`minecraft-developing-mcp`** (`minecraft-developing`) | `v0.1.15` (`C:\Program Files\nodejs\node.exe` → `...\minecraft-developing-mcp\dist\stdio.js`) + skill `mc-develop-first` | **Đã cài & đang hoạt động** (`C:\Users\Admin\.gemini\config\mcp_config.json` & `C:\Users\Admin\.gemini\config\skills\mc-develop-first\`) | Kiểm tra log crash, file `.jar` mod, Gradle, datapack, resource pack và dữ liệu vanilla trước khi viết code. *(Giấy phép **PolyForm Noncommercial** — hợp lệ cho server cá nhân phi thương mại)* |
| **Blockbench MCP — Headless** (`bbmodel`) | `blockbench-mcp` `v1.10.1` (`C:\Users\Admin\.local\blockbench-mcp-plugin\bin\blockbench-mcp-headless.mjs`, `--root` trỏ vào `Trip Monogatari`) | **Đã cài & đăng ký MCP** (`C:\Users\Admin\.gemini\config\mcp_config.json`) | Tạo, chỉnh sửa, kiểm tra hình học/animation, chuyển đổi Java/Bedrock và render PNG trực tiếp cho file `.bbmodel` (24 tool) **không cần mở Blockbench**, kèm `blockbench_launch` |
| **Blockbench MCP — Desktop** (`blockbench`) | Streamable HTTP `http://localhost:3000/bb-mcp` (`jasonjgardner/blockbench-mcp-plugin`) | **Đã đăng ký MCP** *(cần nạp URL plugin 1 lần trong app Blockbench)* | Điều khiển trực tiếp ứng dụng Blockbench Desktop theo thời gian thực khi app đang mở *(File → Plugins → Load Plugin from URL: `https://jasonjgardner.github.io/blockbench-mcp-plugin/mcp.js`)* |

---

## 3. Công cụ & Plugin JAR dùng chung trong thư mục dự án

> Các file dưới đây đã được copy sẵn từ kho công cụ của dự án `EndlessTraveler` (chỉ lấy công cụ & plugin nền tảng, **không** lấy mã nguồn/nội dung cũ và **không** lấy file cấu hình bí mật).

### 3.1. Công cụ phân tích Mod (`tools/`)
| File | Dung lượng | Công dụng |
|---|---|---|
| `tools/vineflower-1.12.0.jar` *(gitignored `tools/*.jar`)* | ~1.6 MB | Trình dịch ngược Java (decompiler) dùng cục bộ để đọc file `.class` trong `.jar` mod gốc khi kiểm kê chỉ số, công thức, AI boss và cơ chế Java |

### 3.2. Bộ Plugin Server Paper (`server-plugins/`)
| File | Phiên bản | Công dụng trong dự án mới | Lưu ý |
|---|---|---|---|
| `server-plugins/oraxen-1.221.0.jar` | `1.221.0` *(Không dùng)* | Kho công cụ nền tham khảo; **dự án chốt KHÔNG dùng Oraxen** (toàn bộ item & RP chạy trực tiếp bằng Datapack + Unified RP) | — |
| [`server-plugins/MythicMobs-5.14.0.jar`](server-plugins/MythicMobs-5.14.0.jar) | `5.14.0` (Free) | Tạo mob, boss, skill, bảng drop (dùng cho nhánh Boss Plugin nếu model datapack không đạt chuẩn) | Chỉ dùng mechanic của bản Free; tránh `Type: PLAYER` trên offline-mode |
| [`server-plugins/VaultUnlocked-2.20.3.jar`](server-plugins/VaultUnlocked-2.20.3.jar) | `2.20.3` | API tiền tệ / kinh tế / quyền dùng chung giữa các plugin | |
| [`server-plugins/EssentialsX-2.22.0.jar`](server-plugins/EssentialsX-2.22.0.jar) | `2.22.0` | Hệ thống lệnh sinh tồn, home/warp, kinh tế nền cho server | |
| [`server-plugins/PlaceholderAPI-2.12.3.jar`](server-plugins/PlaceholderAPI-2.12.3.jar) | `2.12.3` | Cung cấp placeholder cho HUD, scoreboard, tab, chat | |
| [`server-plugins/multiverse-core-5.8.2.jar`](server-plugins/multiverse-core-5.8.2.jar) | `5.8.2` | Quản lý nhiều world (nếu cần tách thế giới / thay thế dimension mod) | |
| [`server-plugins/Chunky-Paper-1.5.66.jar`](server-plugins/Chunky-Paper-1.5.66.jar) | `1.5.66` | Tạo trước chunk (pre-generate) để tránh lag khi khám phá worldgen mới | |
| [`server-plugins/bettermodel-3.8.0-paper.jar`](server-plugins/bettermodel-3.8.0-paper.jar) | `3.8.0` (MIT) | Engine render trực tiếp 22 file `.bbmodel` thành model 3D không cần OptiFine cho `MythicMobs` | |
| [`server-plugins/GravesX-2026.4.9.3.jar`](server-plugins/GravesX-2026.4.9.3.jar) | `2026.4.9.3` | Bia Mộ 3D giữ 100% đồ & 75% EXP trong 120 phút kèm Hologram, bảo vệ chủ mộ & La bàn chỉ đường (`/graves`) | |
| [`server-plugins/SkinsRestorer.jar`](server-plugins/SkinsRestorer.jar) | Sẵn có | Hiển thị skin đầy đủ cho người chơi trên server `online-mode=false` | |

> **Lưu ý tương thích phiên bản:** Nền tảng đích đã chốt là **Paper 26.3 (Java 25 LTS)**. Bộ `.jar` plugin trong `server-plugins/` đã được chọn lọc đồng bộ cho Paper 26.3.

---

## 4. Công cụ Web, Nguồn Tải Sẵn (Datapack & Model 3D) & Cộng đồng

- **Nguyên tắc tận dụng tài nguyên sẵn có trên mạng (khi hợp lý):**
  - **Datapack có sẵn:** ưu tiên tìm & tải trên **Modrinth**, **Planet Minecraft**, **Smithed**, **CurseForge** cho các mod worldgen, công trình, cơ chế sinh tồn, nấu ăn/nông trại... đã có bản datapack tương đương đúng phiên bản (tránh viết lại từ đầu; luôn kiểm tra xung đột & TPS).
  - **Model 3D & hình dạng có sẵn:** tương tự với boss, mob, vũ khí, vật phẩm, đồ trang trí — có thể tìm & tải model/resource pack hợp lý trên mạng rồi tinh chỉnh lại bằng **Blockbench** / **`bbmodel` MCP** cho đồng bộ phong cách và đạt chuẩn **Cổng duyệt Model Boss**.
- **Sinh JSON & Text chuẩn phiên bản:**
  - **Misode** (`https://misode.dev`) — generator loot table, recipe, advancement, predicate, worldgen... (ưu tiên dùng đầu tiên khi chuyển dữ liệu từ mod).
  - **Datapack Hub Text Editor** (`https://datapack.wiki/resources`) — tạo nhanh `/tellraw` và text component.
  - **`datapack.wiki` & công cụ diff vanilla** — đối chiếu thay đổi cú pháp giữa các phiên bản Minecraft.
- **Thư viện Datapack (nạp vào khi dựng dự án):**
  - **Bookshelf** (Gunivers) — thư viện dạng module (toán, vector, raycast, entity, block, máu...) cho skill boss & cơ chế nâng cao.
  - **Smithed** — chuẩn tương thích & bộ thư viện kỹ thuật.
  - Danh sách thư viện khác trên `https://datapack.wiki/resources` (Iris raycast, Player Motion, GUI, logger...).
- **Cộng đồng hỏi đáp (bạn dùng trực tiếp qua Discord cá nhân):**
  - Discord **Datapack Hub** (datapack, resource pack, command)
  - Discord **Minecraft Commands** (datapack/command Java)
  - Discord **Blockbench** (model 3D, rigging, animation)

---

## 5. Nền tảng hệ thống đang có trên máy

| Thành phần | Phiên bản hiện có | Ghi chú |
|---|---|---|
| **Python + `uv` + `pip`** | Python `3.14` · `uv 0.13.8` | Đủ chạy Beet, Bolt, Mecha, Weld, MineCode MCP, script `validate.py` |
| **Node.js + `npm`** | Node.js LTS `v26.14.0` | Đủ chạy `yo.cmd beet` (trên PowerShell dùng `.cmd` do ExecutionPolicy chặn `.ps1`) |
| **Git & VS Code** | Có sẵn | Quản lý mã nguồn + chỉnh sửa datapack kèm Spyglass |
| **Java** | `JDK 17` (Adoptium) | Đủ chạy `vineflower-1.12.0.jar`. *Nếu chạy server Paper / build plugin Java cho MC 1.21+ hoặc 26.x, cần cài thêm **JDK 21** hoặc **JDK 25** tương ứng* |

---

## 6. Những thứ nên bổ sung khi bắt đầu dựng server & test Boss

- [x] **Server core đích:** Đã chốt **Paper 26.3 (Java 25 LTS)** (`100% Vanilla Client 26.3`).
- [x] **Nhánh Model 3D Boss:** Đã **chốt nhánh Plugin (`BetterModel 3.8` + `MythicMobs 5.14`)** cho 22 `.bbmodel` và **`REJECTED` nhánh Datapack `Animated Java`** (không cần cài Animated Java).
- [x] **Engine Model 3D Boss nhánh Plugin (`BetterModel 3.8.0` MIT):** Đã tải về `server-plugins/bettermodel-3.8.0-paper.jar` và chuẩn hóa 22 `.bbmodel` vào `plugin-config/BetterModel/models/`.
- [ ] **Vận hành & bảo mật server (khi deploy thật):** Bổ sung `spark` (đo TPS/CPU), `LuckPerms` (phân quyền lệnh/admin), và **bắt buộc** cài `AuthMeReloaded` / `nLogin` nếu server chạy `online-mode=false`.

---

## 7. Lệnh dùng nhanh

```powershell
# 1. Dịch ngược .jar mod gốc để kiểm kê cơ chế / chỉ số
java -jar tools\vineflower-1.12.0.jar mod-source\<ten-mod>.jar mod-source\decompiled

# 2. Tạo khung dự án datapack/resource pack bằng Yeoman + Beet (dùng .cmd trên PowerShell)
yo.cmd beet

# 3. Build / theo dõi thay đổi datapack bằng Beet (+ Bolt/Mecha)
beet build
beet watch

# 4. Gộp nhiều datapack / resource pack bằng Smithed Weld
weld pack1.zip pack2.zip -o merged.zip
```
