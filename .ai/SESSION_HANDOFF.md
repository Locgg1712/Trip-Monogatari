# SESSION_HANDOFF.md — Trip Monogatari (Latest Snapshot)

**Bàn tế và địa hình V4** · Đọc và cập nhật [checklist địa hình](../boss_studio/Tien-do-ban-te-va-dia-hinh-V4.md) sau mỗi đợt. Dùng builder V4 và [hướng dẫn kiểm tra](../boss_studio/BOSS_V4.md). Giữ các mục chưa chơi thử ở trạng thái mở. Theo yêu cầu của chủ repo, cuối lượt có thay đổi cho đợt này thì commit và đẩy lên `codex/boss-remaster-v4`, không gộp vào main.

**Khi làm Boss V4**, đọc [tiến độ 55 chiêu](../boss_studio/Tien-do-55-chieu-boss-V4.md) trước khi tiếp tục. Sau mỗi phần việc, cập nhật ngay dòng tương ứng, kết quả kiểm tra và việc tiếp theo trong cùng file. Commit cùng thay đổi liên quan.

**Nhánh codex/boss-remaster-v4** · Đọc [BOSS_V4.md](../boss_studio/BOSS_V4.md) trước khi tiếp tục. Bản thử 22 rig / 20 trận dùng tools/build_boss_v4.py và tests/check_boss_v4.py. Chưa xác minh Paper + Vanilla. Số liệu 345 part bên dưới mô tả bản phát hành cũ.

> Use this file to start a fresh chat session with zero wasted context.

## 1. Current Verified State
- **Architecture Locked (Pure Datapack Boss Engine):** `BetterModel 3.8`, `MythicMobs 5.14`, and `Oraxen` are **permanently removed**. All 22 boss 3D rigs (`345` part models `item_display` + `32` `interaction` hitboxes) run 100% in Datapack (`dp_boss/*` + minimal `BossHitboxBridgeListener`). Do NOT re-add them.
- **Legacy System Removed (`REMOVED / SUPERSEDED`):** **8 Tộc & 9 Nguyên Tố** (`function/character/*`, `dialog/{character,race_select,element_awaken}.json`, `advancement/event/race_on_hit.json`, `predicate/character/*`, `loot_table/item/character/*`, `tm_char`/`tm_skill`/`tm.race_id`/`tm.cand1..3`/`tm.awaken_t`) has been completely removed from Datapack and docs. Replaced officially by **Four Elements V3.0 (Linh Giới)** & **5 Independent Classes**. `config.yml` keeps `race-element.enabled: false` and SQLite migration `9→4` stays safe for legacy DBs.
- **Art & 3D Renders Updated:**
  - **13 Nano Banana 16×16 RGBA Jappa-style icons** (`out/item_audit/sheets/redraw_*.jpg` → `tools/slice_nano_banana_redraws.py`): 3 Protective Totems (`totem_of_void`, `totem_of_inferno`, `totem_of_gale`), 4 Special Arrows (`frost`, `lightning`, `blaze`, `piercing`), 6 Boss Summon Relics (`abyssal_pearl_summon`, `amber_curiosity_summon`, `coven_chalice_summon`, `hemolymph_sac`, `mysterious_worm`, `nuclear_core_summon`). Guarded `tools/build_mod_wave1.py` against overwriting.
  - **22 real 3D model renders** (`bbmodel_render` studio icon preset, transparent PNG) into `wiki/public/assets/{spirits,wildlife,backpacks}/` + **140 mirrored custom RP icons** via `tools/mirror_wiki_assets.py`.
  - **2 bespoke Wiki icons** (`waystone_lodestone.png`, `biome_variants.png`) replacing the last symbolic placeholders.
- **Wiki Rebuilt & Restored:** Astro 5 + TypeScript + Content Collections (Zod) + MDX + Pagefind with the original **Dark Fantasy Wiki.gg aesthetic** (`#0d0c10` void + `backdrop.jpg`, burgundy `#632536`/`#782237`, antique gold `#8c703c`/`#cfa95e`/`#e4c583`, default dark mode + Warm Parchment light mode). Deployed via `.github/workflows/deploy-wiki.yml` → `https://locgg1712.github.io/Trip-Monogatari/`.
- **Latest Verified Release Artifacts & Checks:**
  - `dist/datapacks/`: `31` zips (`core=1,330,403 B`)
  - `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip`: `5,837` files · `20.49 MB` · SHA-1 `e8293a65df25a76cf0513e7913e28f4ff92a6a78`
  - `tests/validate.py`: **ALL CHECKS PASSED** (`0 errors, 0 warnings` · `752 JSON, 1,284 mcfunctions, 187 custom items`)
  - `TripMonogatariCore` (JDK 25 + Gradle 9.9.3 `--offline --no-daemon`): **BUILD SUCCESSFUL**
  - Wiki (`typecheck` / `vitest` / `validate-*` / `astro build` / `pagefind`): **200 HTML pages, 177 indexed**

## 2. Next Work Options
- **Live Paper 26.3 + Vanilla Client 26.3 Smoke Test (6 GB RAM / 400% CPU, 2–5 players):** Promote `IMPLEMENTED` → `TESTED` after verifying `WHQ V2`, `Mod Wave 1 & 2`, `Quirky Wildlife & Ribbits`, `dp_boss` hitboxes/`spark` MSPT, and `Four Elements V3.0`.
- **Verify GitHub Pages deploy:** Confirm Actions job `deploy-wiki.yml` succeeds on GitHub.

## 3. Windows Toolchain & MC 26.3 Gotchas
- **Python:** `& "C:\Users\Admin\AppData\Local\Python\bin\python.exe"`
- **JDK 25 LTS:** `$env:JAVA_HOME = "C:\Users\Admin\.jdks\temurin-25"`
- **Gradle 9.9.3:** `& "C:\Users\Admin\.gradle\portable-9.9.3\bin\gradle.bat" ... --offline --no-daemon`
- **Node/npm:** Always use `npm.cmd` / `npx.cmd` in PowerShell.
- **Always run** `tests/validate.py` after Datapack/RP edits and `python tools/build_wiki.py` before Wiki build.
