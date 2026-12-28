# Thiết kế âm thanh kỹ năng RPG

Chỉ dùng khi brief yêu cầu âm thanh. Chọn một hoặc nhiều lớp theo chuyển động. Pha lấy đà giúp báo trước, tiếng vung định hướng, tiếng trúng chỉ phát khi có va chạm và đuôi âm tạo chất liệu. Đồng bộ theo tick thật. Không phát cả bản mix full và từng lớp cùng lúc. Chỉ dùng nguồn âm có quyền dùng và không đóng gói âm của tác giả khác.

Các ví dụ bên dưới cần đối chiếu cú pháp đúng plugin. mxVfx phụ thuộc cầu nối của dự án. Kiểm tra âm trong game với nhiều người chơi và khi liên tục tung đòn. Script synth-sfx là lựa chọn tổng hợp hiệu ứng cục bộ nếu được yêu cầu. Dùng thư mục mới và ghép sự kiện cẩn thận vào pack cuối.

## 1. The 4-Layer Sonic Architecture

| Layer | Timing (relative to hit) | Frequency Focus | Role |
| :--- | :--- | :--- | :--- |
| **1. Windup / Charge** | `-4` to `-1` ticks (`-200ms..-50ms`) | Mid-high rising sweep (`300 → 1800 Hz`) | Builds tension and telegraphs the snap frame |
| **2. Transient / Slash** | `0` ticks (swing peak) | High airy metallic slice (`1800–9500 Hz`) | Delivers **razor sharpness** and blade speed |
| **3. Sub-Bass Impact** | `0` to `+1` tick (contact/hitstop) | Sub-drop (`115 → 34 Hz`) + crack | Delivers **physical weight** and punch |
| **4. Tail / Resonance** | `+1` to `+12` ticks (`+50..600ms`) | Shimmering harmonics / reverb crackle | Gives elemental identity (crystal, flame, void, steel) |

---

## 2. Workflow A — Custom `.ogg` + `sounds.json` via `sfx_synth.py`

Generate all 4 individual layers + a pre-mixed `full` event using the bundled studio CLI:

```bash
python scripts/bbmodel_studio.py synth-sfx \
  --namespace my_class \
  --out packs/my_class/resourcepack \
  --skills slash,lance,tempest,ultimate \
  --theme crystal   # crystal | flame | void | steel
```

- **Output:** `resourcepack/assets/<ns>/sounds/skills/<skill>_{windup,slash,impact,shatter,full}.ogg` and `resourcepack/assets/<ns>/sounds.json`.
- **Encoder behavior:** Emits Minecraft-ready **`.ogg` Vorbis** automatically when `soundfile`, `ffmpeg`, or `oggenc` is installed. If none are installed, it writes **`.wav`** files and prints a warning; `validate-pack` flags `.wav` fallbacks so you never ship unplayable audio accidentally.
- **Convert `.wav` → `.ogg` locally (if needed):**
  ```bash
  ffmpeg -i input.wav -c:a libvorbis -q:a 5 output.ogg
  ```

### Staggered MythicMobs Skill Wiring (Custom Events)
```yaml
MyClass_HeavySlash:
  Skills:
  - sound{s=my_class:skill.slash.windup;v=0.85;p=1.0} @self
  - delay 3
  - mxVfx{model=my_class_vfx_slash;anim=slash_horizontal;duration=10;scale=1.2;forward=1.3;up=0.4} @self
  - sound{s=my_class:skill.slash.slash;v=1.0;p=1.05} @self
  - delay 1
  - sound{s=my_class:skill.slash.impact;v=1.1;p=0.95} @target
  - sound{s=my_class:skill.slash.shatter;v=0.8;p=1.0} @target
```

---

## 3. Workflow B — Zero-Asset Layered Vanilla Recipes

When a server cannot distribute custom `.ogg` audio, replicate the 4-layer envelope by stacking vanilla sounds at staggered ticks and contrasting pitches:

### Razor Crystal / Amethyst Slash
```yaml
- sound{s=block.beacon.power_select;v=0.55;p=1.85} @self     # Windup
- delay 2
- sound{s=entity.player.attack.sweep;v=1.0;p=1.55} @self     # Sharp slash
- sound{s=item.trident.throw;v=0.75;p=1.45} @self            # Air slice layer
- delay 1
- sound{s=entity.warden.sonic_boom;v=0.45;p=0.65} @self      # Sub-bass punch
- sound{s=block.amethyst_cluster.break;v=1.1;p=1.35} @target # Shimmer tail
```

### Heavy Flame / Volcanic Cleave
```yaml
- sound{s=item.firecharge.use;v=0.85;p=0.75} @self
- delay 3
- sound{s=entity.player.attack.strong;v=1.0;p=0.85} @self
- sound{s=entity.blaze.shoot;v=0.9;p=1.25} @self
- delay 1
- sound{s=entity.generic.explode;v=0.85;p=0.65} @target
- sound{s=block.basalt.break;v=1.0;p=0.8} @target
```

### Void / Abyssal Thrust
```yaml
- sound{s=entity.enderman.teleport;v=0.65;p=1.5} @self
- delay 2
- sound{s=entity.breeze.wind_burst;v=0.9;p=1.65} @self
- delay 1
- sound{s=entity.warden.attack_impact;v=0.9;p=0.6} @target
- sound{s=block.respawn_anchor.deplete;v=0.7;p=0.85} @target
```

### Sharp Steel / Katana Draw (Iaijutsu)
```yaml
- sound{s=block.grindstone.use;v=0.5;p=1.9} @self
- delay 3
- sound{s=entity.player.attack.crit;v=1.0;p=1.45} @self
- sound{s=entity.player.attack.sweep;v=1.0;p=1.75} @self
- delay 1
- sound{s=block.anvil.place;v=0.45;p=1.65} @target
```

---

## 4. Audio QA Checklist
- Vary pitch slightly (`±0.05–0.12`) across rapid combo hits so sound never feels robotic.
- Keep `volume` balanced (`0.5–1.1`, never spam `v=3.0` on multi-hit ticks).
- Validate `sounds.json` with `python scripts/bbmodel_studio.py validate-pack <pack_dir>` (`0 errors`, convert any WAV fallback and recheck the Vorbis header).
