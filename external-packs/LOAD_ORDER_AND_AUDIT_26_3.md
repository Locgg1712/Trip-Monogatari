# BƯỚC 1 — BÁO CÁO BỘ DATAPACK, RESOURCE PACK & PLUGIN NỀN 26.3

> **Phiên bản đích:** Paper **26.3** (Datapack format `121` · Resource Pack format `97.1`)  
> **Tổng số gói sẵn sàng:** **25 Datapacks** (24 Modrinth + 1 bản vá tương thích `Stellarity × Nullscape`) · **2 Companion RPs** (+ `ServerPack.zip`) · **1 Model Engine Plugin (`bettermodel-3.8.0-paper.jar`)**

## 1. Xử lý Xung đột đã Kiểm chứng (0 xung đột tồn đọng)

| Xung đột phát hiện | Gói liên quan | Cách xử lý sạch |
|---|---|---|
| **The End Dimension / Noise / Material Rule / End Cities** | `Stellarity-6.0.1.zip` vs `Nullscape_v2.0.1+26.3.zip` | Tạo gói cầu nối **`zzz_trip_stellarity_nullscape_compat_26_3.zip`** nạp **SAU CÙNG**: gộp đủ **20 biome Stellarity + 4 biome Nullscape** (`crystal_peaks`, `infestation`, `shadowlands`, `void_barrens`) + gộp `material_rule/end.json` cả 2 bên + giữ nguyên chiều cao `384`, đảo Rồng Ender & `stellarity:village` của Stellarity |
| **Stronghold Structure Overhaul** | `DnT Stronghold Overhaul 3.0.1.zip` vs `Stellarity-6.0.1.zip` | Chuyển `DnT Stronghold Overhaul 3.0.1.zip` sang `_disabled_conflicts/` vì Stellarity có **38 file logic/loot/mob** phụ thuộc vào Stronghold riêng của nó; giữ nguyên toàn bộ 8 gói DnT Overhaul còn lại |
| **5 Công thức Redstone (Dispenser/Dropper/Lever/Observer/Piston)** | `Incendium` vs `Stellarity` | Hợp nhất danh sách nguyên liệu đá của cả 2 gói ngay trong `zzz_trip_stellarity_nullscape_compat_26_3.zip` |
| **Font `assets/minecraft/font/default.json` & Shader cũ** | `Stellarity-6.0.1-RP.zip` vs `ServerPack.zip` vs `CropAndKettle RP` | Đánh dấu gộp mảng `providers` font & kiểm lọc shader OpenGL trong **Bước 2** khi dựng Resource Pack thống nhất |

## 2. Thứ tự Nạp Datapack chuẩn trên Server Paper 26.3 (`<world>/datapacks/`)

1. **Worldgen nền:** `Terralith_v2.6.5+26.3.zip`, `Incendium_Legacy_v5.5.4+26.3.zip`, `Nullscape_v2.0.1+26.3.zip`, `Stellarity-6.0.1.zip`
2. **Công trình & Hầm ngục:** `Dungeons and Taverns v6.2.0.zip` + 8 gói `DnT * Overhaul` (trừ Stronghold) + `t_and_t-datapack-26.3.zip`, `tidal_towns_2.0_1.20-26.3.zip`, 3 gói `hopobetter*`, `Structory_v1.3.18+26.3.zip`, `Structory_Towers_v1.0.19+26.3.zip`, `Explorify v1.6.6.dp.zip`, `Katters Structures v2.9.zip`
3. **Nông nghiệp & QoL:** `CropAndKettle-v1.4-Data-Pack.zip`, `Timber-v8.1.1.zip` *(Fast Leaf Decay nhẹ 0-lag sẽ tích hợp thẳng vào `trip_monogatari` ở Bước 2 để khỏi thêm 1 pack lẻ)*
4. **Nạp SAU CÙNG (Priority cao nhất):** `zzz_trip_stellarity_nullscape_compat_26_3.zip` → và sau đó là `trip_monogatari.zip` (từ Bước 2 trở đi).

## 3. Danh sách File đã Tải & Xác thực SHA-512

### Datapacks (`external-packs/datapacks-26.3/`)
- `CropAndKettle-v1.4-Data-Pack.zip` (1,423.0 KB)
- `DnT Ancient City Overhaul v4.zip` (684.5 KB)
- `DnT Desert Temple Overhaul v2.2.zip` (213.7 KB)
- `DnT Jungle Temple Overhaul v2.2.zip` (139.9 KB)
- `DnT Nether Fortress Overhaul 3.2.1.zip` (348.2 KB)
- `DnT Ocean Monument Overhaul v2.3.zip` (950.7 KB)
- `DnT Pillager Outpost Overhaul 3.4.2.zip` (172.1 KB)
- `DnT Swamp Hut Overhaul v3.zip` (122.8 KB)
- `DnT Woodland Mansion Overhaul 2.2.1.zip` (3,074.7 KB)
- `Dungeons and Taverns v6.2.0.zip` (21,409.2 KB)
- `Explorify v1.6.6.dp.zip` (789.3 KB)
- `hopobettermineshaft-26-3-1-3-8.zip` (5,896.7 KB)
- `hopobetterruinedportals-26-3-1-5-2.zip` (426.0 KB)
- `hopobetterunderwaterruins-26-3-1-2-9.zip` (723.7 KB)
- `Incendium_Legacy_v5.5.4+26.3.zip` (3,988.4 KB)
- `Katters Structures v2.9.zip` (5,392.2 KB)
- `Nullscape_v2.0.1+26.3.zip` (250.1 KB)
- `Stellarity-6.0.1.zip` (5,560.7 KB)
- `Structory_Towers_v1.0.19+26.3.zip` (469.4 KB)
- `Structory_v1.3.18+26.3.zip` (1,229.4 KB)
- `t_and_t-datapack-26.3.zip` (3,158.6 KB)
- `Terralith_v2.6.5+26.3.zip` (2,915.8 KB)
- `tidal_towns_2.0_1.20-26.3.zip` (326.2 KB)
- `Timber-v8.1.1.zip` (111.8 KB)
- `zzz_trip_stellarity_nullscape_compat_26_3.zip` (7.1 KB)

### Companion Resource Packs (`external-packs/resourcepacks-26.3/`)
- `CropAndKettle-v1.4-Resource-Pack.zip` (10,206.2 KB)
- `Stellarity-6.0.1-RP.zip` (5,518.4 KB)

### Plugin mới tải (`server-plugins/`)
- `bettermodel-3.8.0-paper.jar` (Paper 26.3 — MIT, đọc trực tiếp 20 `.bbmodel` của Trip Monogatari cho `MythicMobs 5.14.0`)

### Gói đã vô hiệu hóa tránh xung đột (`external-packs/datapacks-26.3/_disabled_conflicts/`)
- `DnT Stronghold Overhaul 3.0.1.zip` (đã thay bằng Stronghold của `Stellarity 6.0.1`)
