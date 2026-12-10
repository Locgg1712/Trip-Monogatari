# AI Concept-to-Blockbench Pipeline (Nano Banana 3 → `bbmodel` MCP)

> Quy trình chuẩn sản xuất Boss/Mob/Vũ khí 3D lấy cảm hứng từ chuẩn kiểm chứng **`abyssal_overlord`**: dùng **Nano Banana 3** sinh bộ **2 Production Sheet chuẩn Blockbench** (Sheet 1: *Model Sheet có lưới voxel đo block* + Sheet 2: *Unfolded Cross-Net UV Atlas + Emissive Glow Pass + Hierarchy Guide*), sau đó chuyển bằng **`img2atlas.py` + `bbgen.py` + `bbmodel` MCP**, kiểm định **5 cổng QA chống lỗi tuyệt đối** và xuất đầy đủ animation + thư mục bàn giao.

---

## 1. Khi nào nên dùng quy trình này?

- **NÊN DÙNG:** Mọi Boss (Mini / Dungeon / Raid / World Boss), nhân vật nguyên bản (OC), vũ khí huyền thoại, hoặc remaster model cũ.
- **KHÔNG BẮT BUỘC:** Mob nhỏ đơn giản hoặc prop khối cơ bản (dùng thẳng `bbgen.py` + `mc_look_cookbook.md`).

---

## 2. Nguồn sinh ảnh (ưu tiên theo thứ tự)

1. **Nano Banana 3 trên Web (mặc định của dự án — qua `browser` subagent):**
   - URL: `https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-3`
   - **Bắt buộc tạo cả 2 Sheet trong CÙNG 1 phiên chat** để giữ nhất quán 100% hình dáng, bảng màu và hoa văn.
   - Nếu trang yêu cầu đăng nhập Google / xác minh, `browser` subagent dừng lại để người dùng đăng nhập trực tiếp 1 lần, sau đó tiếp tục qua `send_message`.
   - Lưu ảnh vào `out/<name>/concept/`:
     - `sheet1_model_sheet.jpg` (Model Sheet 4 góc có lưới voxel + chi tiết đầu & phụ kiện)
     - `sheet2_uv_atlas_emissive.jpg` (Unfolded Cross-Net Albedo Atlas + Emissive Glow Pass + Hierarchy & Material Specs)
2. **Gemini API CLI (`gemini-api image` — khi đã cài CLI + `GEMINI_API_KEY`):**
   - Chạy Sheet 1 bằng `gemini-api image ... --aspect-ratio 16:9 --image-size 2K`, nối tiếp Sheet 2 bằng `-i sheet1_model_sheet.jpg --previous-interaction-id <id>`.
3. **Subagent `image-generator` (fallback nhanh không cần mở Chrome).**

---

## 3. Luật vàng tránh lỗi khi dựng từ Nano Banana 3 vào Blockbench 5.x

1. **KHÔNG dán nguyên ảnh AI làm file texture Atlas thô:** Ảnh AI độ phân giải lớn (2K–4K) có anti-aliasing/mixel và tọa độ UV không trùng tuyệt đối với file `.bbmodel`.
   - **Cách làm đúng:** Dựng khung `.bbmodel` + cấp phát UV 1:1 sạch trước → dùng `scripts/img2atlas.py` (`paste_cross_net` cho khối 6 mặt trải chữ thập từ Sheet 2, `paste_ai_region` cho mặt phẳng/cánh cutout, `project_emissive_guide` cho bản đồ Emissive nền đen) để **snap đúng lưới pixel 1:1 + quantize về bảng màu ramp Minecraft + tự tách `_emissive.png` / `_e.png`**.
2. **Tư thế cầm vũ khí chuẩn Minecraft (`ri`/`li`):** Model Sheet thường vẽ vũ khí dựng đứng hoặc tách rời ở cột chi tiết; khi dựng 3D trong Blockbench, **gắn cán vũ khí xuyên thẳng qua nắm tay (`hand_l`/`hand_r`) và chĩa đầu mũi/lưỡi ra phía trước (`-Z`)** với mặt lưỡi/chĩa đặt dọc (`+Y/-Y`) giống người chơi Minecraft thực tế.
3. **Bắt buộc đủ 6 mặt trên MỌI cube/plane (chống lỗi mất cánh/đuôi trong Blockbench 5.0):** Mọi phần tử cube (kể cả plane cánh mỏng `0px`) đều phải khai báo đủ cả 6 key `north`, `east`, `south`, `west`, `up`, `down` (các mặt ẩn gán `{"uv": [0, 0, 0, 0], "texture": null}`). Đã tự động hóa trong `bbgen.py` và kiểm chặn ERROR trong `mc_lint.py`.
4. **Phân tách rõ Cube-only vs Bedrock/GeckoLib:**
   - Target `BetterModel` / `Animated Java` (`display`): cube-only, xoay đơn trục bội `22.5°` trong `±45°`, ưu tiên 1:1 texel density (`16 px/block`).
   - Target `Bedrock` / `GeckoLib` (`geckolib`): cho phép góc xoay tự do và `box_uv` / `_mer.png` nếu cần PBR.
5. **Cánh 3 tầng vuốt nhọn sắc lẹm (BẮT BUỘC cho mọi Boss có cánh — TUYỆT ĐỐI KHÔNG để mép cánh cắt thẳng cụt!):**
   - Luôn dựng cánh theo 3 tầng: `wing_*_in` (xương cánh trong vút lên + móng cánh) → `wing_*_out` (xương cánh giữa + xương nan xòe) → **phần chót cánh nhọn (`wing_*_spar_tip` thu nhỏ 1×1 + màng cánh ngoài chạy `enforce_pointed_wingtip` vát chéo nhọn tận đầu mũi — 0 mép đứng cắt cụt!)**.
6. **Thẩm mỹ Dark-Fantasy Đáng Sợ & Uy Hiếp (KHÔNG dễ thương / KHÔNG vuông cụt kiểu đồ chơi):**
   - Mắt phát sáng đặt **lùi sâu dưới gờ mày 3D nhô ra** (tạo hốc mắt sâu âm u), hàm răng nanh mở được, sừng/vuốt/gai vuốt nhọn đa đoạn, dáng gù săn mồi, giáp sứt sẹo chiến trận và bảng màu tương phản lạnh/tối kịch tính.

---

## 4. Bộ Prompt Chuẩn 2-Sheet Blockbench Production Kit cho Nano Banana 3

Thay các biến `[BOSS_NAME]`, `[ARCHETYPE_AND_THEME]`, `[SIGNATURE_FEATURE]`, `[HEIGHT_BLOCKS]`, `[HEIGHT_VOXELS]`, `[LENGTH_BLOCKS]`, `[PALETTE_RAMPS]`, `[EMISSIVE_ACCENT]`, `[BODY_PARTS_LIST]`, `[TEX_RES]` (`128x128` hoặc `256x256`) rồi gửi **lần lượt 2 prompt trong CÙNG 1 chat**.

### Sheet 1 — `MINECRAFT BOSS MODEL SHEET (BLOCKBENCH PRODUCTION ASSET)` *(Bắt buộc)*

```text
Act as a senior Dark-Fantasy Minecraft 3D Boss Artist and Blockbench Technical Model Designer (L_Ender's Cataclysm / Mowzie's Mobs / Warden / Dark Souls-meets-Minecraft boss quality).
Create Sheet 1: "[BOSS_NAME] - MINECRAFT BOSS MODEL SHEET (BLOCKBENCH PRODUCTION ASSET)".

CONCEPT, MENACE & SILHOUETTE:
- Theme & terrifying anatomy: [ARCHETYPE_AND_THEME]
- Signature terrifying silhouette feature: [SIGNATURE_FEATURE]
- Aesthetic mood: GENUINELY TERRIFYING, ANCIENT, PREDATORY, AND INTIMIDATING dark-fantasy RPG boss — NEVER cute, NEVER chibi, NEVER stubby or toy-like! Use menacing tall/gaunt or hulking hunched proportions, deep shadowed recessed eye sockets with piercing sinister glowing eyes beneath heavy overhanging brow ridges, jagged asymmetric battle-scarred armor/scales, sharp multi-segmented curving horns, menacing fanged jaws, and razor-sharp elongated claws.
- WING RULE (if winged): Enormous dramatic sweeping bat/dragon wings whose outer tips MUST taper into LONG RAZOR-SHARP POINTED TALON TIPS with curved wing-finger spikes and deeply scalloped tattered trailing edges — NEVER blunt, square, or chopped-off rectangular wingtips!
- Exact Minecraft dimensions: Height [HEIGHT_BLOCKS] blocks / [HEIGHT_VOXELS] voxels, Length [LENGTH_BLOCKS] blocks (1 block = 16 Blockbench voxels).
- Color palette (strict 60-30-10 split, grim dark-fantasy 4-tone Minecraft ramps): [PALETTE_RAMPS], with piercing [EMISSIVE_ACCENT] emissive accents ONLY in deep-set eyes, core fissures, runes, or weapon edges (<= 10% surface).
- Clearly articulated body parts: [BODY_PARTS_LIST]

STRICT BLOCKBENCH DESIGN RULES:
- 100% authentic Blockbench cube-only construction (rectangular boxes rotated cleanly in 22.5-degree increments + thin flat alpha-cutout planes for razor-pointed wings/tattered capes). ZERO smooth organic meshes, ZERO curved non-voxel shapes, ZERO noisy micro-voxels.
- Clean joint separation at neck, jaw, shoulders, elbows, waist, hips, knees, 3-stage wing joints, and segmented tail so every part animates cleanly on pivots without clipping.
- Rich grim hand-painted Minecraft pixel-art textures (16 px/block): deep shadowed crevices, battle scars, cracked obsidian/basalt/bone, oxidized metal rivets, tattered ragged edges, flat unlit albedo with hard crisp pixel edges (NO glossy photorealism, NO blurry anti-aliasing).

EXACT SHEET LAYOUT (clean cool-gray studio background, horizontal 16:9 infographic layout):
- Top banner header: "[BOSS_NAME] - MINECRAFT BOSS MODEL SHEET (BLOCKBENCH PRODUCTION ASSET)"
- Left & center (4 aligned orthographic turnaround panels, each backed by a faint 1-block square Blockbench measurement grid, identical scale and baseline):
  1. FRONT VIEW (with vertical height ruler on far left: "Height: [HEIGHT_BLOCKS] blocks / [HEIGHT_VOXELS] voxels")
  2. BACK VIEW
  3. LEFT SIDE VIEW (with horizontal length ruler underneath: "Length: [LENGTH_BLOCKS] blocks")
  4. RIGHT SIDE VIEW
- Right detail sidebar (2 stacked callout sections):
  - Top right: "HEAD DETAIL" showing terrifying Front + Side orthographic close-ups of the shadowed brow ridge, piercing glowing eyes, jagged fanged jaw, and sweeping curved horns.
  - Bottom right: "WINGTIP, ARMOR & WEAPON DETAIL" showing crisp close-ups of the razor-pointed outer wingtip silhouette (if winged), battle-scarred armor/claws, and signature weapon.

True orthographic projection on all 4 turnaround views, ZERO perspective distortion, neutral menacing combat-ready A-pose, NO cropped wingtips/horns/tail, razor-sharp Minecraft pixel edges.
```

### Sheet 2 — `MINECRAFT TEXTURE ATLAS & UV MAP (BLOCKBENCH ASSET PRODUCTION KIT)` *(Gửi tiếp trong CÙNG 1 chat)*

```text
Using the EXACT same Minecraft boss design, blocky anatomy, proportions, and color ramps from Sheet 1, create Sheet 2: "[BOSS_NAME] - MINECRAFT TEXTURE ATLAS & UV MAP (BLOCKBENCH ASSET PRODUCTION KIT)".

EXACT 16:9 PRODUCTION BOARD LAYOUT (dark slate technical UI background #232C38 with crisp white headers and clean framed panels, strictly 2D orthographic pixel-art, ZERO perspective distortion, ZERO baked shadows, hard crisp pixel edges):

- Top Banner: "[BOSS_NAME] - MINECRAFT TEXTURE ATLAS & UV MAP (BLOCKBENCH ASSET PRODUCTION KIT)"

- Top-Left Large Panel — "ALBEDO / BASE COLOR TEXTURE ATLAS ([TEX_RES] px)":
  Show cleanly separated, non-overlapping UNFOLDED 6-FACE CROSS-NET BOX UVs in true Minecraft pixel-art style (16 px/block, hard pixel edges, flat unlit albedo) for each body part:
  1. HEAD & JAWS (unfolded 6-face cross net: top, left, front face with fierce eyes & jaw/fangs, right, back, bottom)
  2. TORSO & CHEST (unfolded 6-face cross net: front chestplate/ribcage/core, sides, back armor/spine, top, bottom)
  3. HORNS / CROWN (unfolded cross nets for segmented horns or headgear)
  4. LIMBS & CLAWS (unfolded box nets for armored arms, pauldrons, gauntlets, legs, hooves/claws)
  5. SIGNATURE ACCESSORY / WINGS / CRYSTALS / WEAPON (unfolded cross net or flat alpha-cutout silhouette)
  6. SEGMENTED TAIL (tapered segmented tail strip with dorsal spikes)
  7. Compact "PALETTE" color swatch legend in the bottom-right corner of the panel.

- Top-Right Large Panel — "EMISSIVE MAP / GLOW PASS ([TEX_RES] px)":
  Pure solid black (#000000) square canvas showing ONLY the exact matching glowing [EMISSIVE_ACCENT] pixels (eyes, core/ribs, glowing runes, crystals, wing ember veins, weapon glow) aligned to the same layout as the Albedo panel.

- Bottom-Left Panel — "UV MAPPING & HIERARCHY GUIDE":
  Clean schematic wireframe of the UV zones + color-coded Blockbench cube face orientation key (North, South, East, West, Up, Down).

- Bottom-Right Panel — "MATERIAL SWATCHES & RENDER SPECS":
  4 crisp square pixel-art material swatches (primary armor/stone, secondary hide/scales, trim/horn/bone, emissive crystal/energy) + technical spec list ("Resolution: [TEX_RES] px", "Format: PNG", "Color Depth: 8-bit RGBA", "Texel Density: ~16 px/block", "Emission: Separate Glow Mask").

Prioritize clean UV readability, consistent color palette, hard pixel-perfect edges, and direct usability for cropping into Blockbench.
```

---

## 5. Quy trình Dựng, Animation & Kiểm Định 5 Cổng QA (Không Bỏ Sót Lỗi!)

### Bước 1 — Vision Intake & Blueprint
- Đọc cả `sheet1_model_sheet.jpg` và `sheet2_uv_atlas_emissive.jpg` bằng `read_file`.
- Đếm trực tiếp số block/voxel từ lưới vuông trên Sheet 1 → chốt:
  - Cây xương đầy đủ (`root`, `body`, `h_head`, `r_arm/l_arm`, `r_forearm/l_forearm`, `ri`/`li`, `r_leg/l_leg`, `wing_*`, `tail_*`, + 1–3 locator `vfx_*` như `vfx_mouth`, `vfx_core`, `vfx_weapon`).
  - Ngân sách cube & kích thước atlas đúng bảng `SKILL.md` (`64×64` / `128×128` / `256×256`).
  - Bảng màu `<= 5` ramp 4 tông (khớp swatch ở Sheet 2) + 1 ramp emissive.

### Bước 2 — Dựng Geometry + Chiếu Texture từ Unfolded Cross-Nets (`img2atlas.py`)
- Viết `out/<name>/build_<name>.py` dùng `bbgen.py` (luôn đủ 6 mặt/cube chuẩn Blockbench 5.0!).
- Với các khối có **cross-net 6 mặt trên Sheet 2**, gọi `paste_cross_net(...)` từ `scripts/img2atlas.py` để tự cắt & snap cả 6 mặt (`up`, `down`, `north`, `south`, `east`, `west`) xuống đúng pixel UV `1:1` + quantize màu ramp!
- Với cánh/áo choàng cutout hoặc mặt phẳng đơn lẻ, gọi `paste_ai_region(...)`; với bản đồ phát sáng nền đen bên phải Sheet 2, gọi `project_emissive_guide(...)` để tự sinh `<name>_emissive.png` / `_e.png`.
- **Vũ khí cầm tay (`ri`/`li`):** gắn cán xuyên qua nắm tay, chĩa mũi ra phía trước (`-Z`), mặt lưỡi/chĩa đặt dọc (`+Y/-Y`).

### Bước 3 — Đủ Bộ Animation + Calibration
- Bắt buộc đủ **10 clip** (`idle`, `walk`, `run`, `attack`, `hurt`, `death`, `spawn`, `phase_enrage`, `skill_1`, `skill_2`) + **`fly`** nếu có cánh.
- Giữ nguyên tắc: anticipation (40–50%) → snap (10–15%) → follow-through (35–45%), đuôi/cánh ngoài trễ `0.10–0.20s`, `death` ngã sấp có kiểm soát (`root rot Z = 0`, không chìm sàn).

### Bước 4 — Cổng Kiểm Định 5 Bước (Bắt buộc PASS 100% trước khi bàn giao!)
1. **`mc_lint.py`:** `0 ERROR`, `0 WARN` (đã gồm kiểm tra **đủ 6 mặt Blockbench 5.0** trên mọi cube/plane, palette, noise, texel density, ground contact, danh sách clip).
2. **`bbmodel_validate`:** `0 Errors`, `0 Floating`, `0 Degenerate`, `0 Mirror warnings`.
3. **`bbmodel_validate_animations`:** `0 Errors`, **`0 Warnings`** trên TẤT CẢ clip (0 `detachment`, 0 `ground_sink`).
4. **Visual Inspection Loop (`bbmodel_contact_sheet`):** Render đủ `front`, `right`, `back`, `three-quarter`, cộng thêm peak `skill_1`, `attack`/`roar`, `death`, và **mở xem từng ảnh bằng Vision** để soi:
   - Cả 2 cánh / đuôi / giáp lưng có hiện đủ từ góc sau không?
   - Vũ khí có cầm gọn trong tay và chĩa về trước không?
   - Có mảng nào bị cắt xuyên khối hay lệch góc xoay không?
5. **Xuất link kiểm tra thực tế (`bbmodel_web_url`):** Luôn cung cấp link mở trực tiếp trong **Blockbench Web App** (hoặc `blockbench_launch`) để người dùng xoay 3D & test animation ngay.

---

## 6. Cấu Trúc Thư Mục Bàn Giao Chuẩn (theo mẫu `abyssal_overlord/`)

Mỗi Boss/Mob test hoàn chỉnh xuất ra thư mục riêng `out/<name>/` (chỉ chép đè vào `plugin-config/BetterModel/models/` sau khi người dùng duyệt):

```text
out/<name>/
├── <name>.bbmodel              # Model Blockbench 5.0 hoàn chỉnh (nhúng texture + đủ animation)
├── build_<name>.py             # Script dựng tái lập 100%
├── concept/
│   ├── sheet1_model_sheet.jpg        # Sheet 1: 4-view grid turnaround + detail sidebar
│   └── sheet2_uv_atlas_emissive.jpg  # Sheet 2: Unfolded Cross-Net UV + Emissive Pass
├── textures/
│   ├── <name>.png              # Albedo pixel-perfect 1:1
│   └── <name>_emissive.png     # Emissive glow map (_e.png)
├── renders/
│   ├── front.png / right.png / back.png / three_quarter.png
│   ├── showcase_rest.png / showcase_attack.png / showcase_roar.png
│   └── comparison_before_after.png   # (nếu là bản remaster)
├── particles/                  # (tùy chọn) Bedrock/VFX particle JSON từ bbmodel_particle_effect
└── exports/                    # (tùy chọn) .geo.json / .animation.json / Java model khi cần
```
