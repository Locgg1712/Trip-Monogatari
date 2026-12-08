# HƯỚNG DẪN TỔNG QUÁT: CHUYỂN MỘT MOD MINECRAFT SANG DATAPACK + RESOURCE PACK + PLUGIN

> Dùng được cho **mọi mod**, không gắn với dự án cụ thể. Đi từ phân loại mod → chọn lớp phù hợp → làm → cân bằng → kiểm thử → triển khai.
> Tick checkbox, điền bảng, dùng mục **9. Kiểm thử** để nghiệm thu.

---

## 0. Câu trả lời ngắn cho hai câu hỏi hay gặp

### "Có mod rồi thì chỉ cần chuyển sang datapack là xong?"
**Không.** Chỉ phần **dữ liệu (data-driven)** của mod chuyển được gần như trực tiếp. Phần **code Java** (item, block, mob, GUI, AI, cơ chế mới) thì datapack **không chạy được code**, nên phải *tái hiện lại* chứ không convert.

| Phần của mod | Chuyển sang datapack? |
|---|---|
| Recipe, loot table, tag, advancement (`data/<modid>/...`) | **Gần như trực tiếp**: copy sang `data/<namespace>/`, sửa namespace và các khóa theo phiên bản |
| Worldgen JSON (biome, structure, feature, dimension) | **Gần như trực tiếp** nếu mod dùng worldgen dạng datapack; phần worldgen viết bằng code thì không |
| Texture, model, âm thanh, lang (`assets/<modid>/...`) | Chuyển vào **resource pack** (client), không phải datapack |
| Item mới, block mới, mob mới đăng ký bằng Java | **Không convert được**: tái hiện bằng item component + resource pack, Oraxen, MythicMobs hoặc plugin |
| GUI riêng, HUD, keybind, shader, render mới | **Rất hạn chế / không làm được** ở phía vanilla |
| Máy móc, năng lượng, logic phức tạp | Plugin Java tự viết hoặc loại bỏ |

### "Làm boss bằng datapack có xịn hơn không?"
**Tùy tiêu chí — và phải qua bước duyệt model trước.** Datapack **không xịn hơn mặc định**, nhưng có điểm mạnh là chạy thuần vanilla không cần plugin.
- **Quy tắc chốt (Cổng duyệt Model Boss):** Dựng thử **1 model boss mẫu (prototype)** trên datapack (Blockbench + Animated Java / `item_display`) để xem thực tế trong game. **Chỉ khi phần model & chuyển động trên datapack đạt mức bạn chấp nhận được** mới làm boss bằng datapack; **nếu model không đạt kỳ vọng → chuyển hẳn phần boss sang plugin** (MythicMobs + BetterModel/ModelEngine, hoặc plugin Java).
- Ngoài yếu tố model, xem thêm so sánh chi tiết ở mục 6. Kết hợp **worldgen/loot/recipe ở datapack + boss ở plugin** là cách rất phổ biến và ổn định.

---

## 1. Nguyên tắc và giới hạn

Mod (Forge/Fabric/NeoForge) chạy **cả client lẫn server** và sửa được code game. Datapack, resource pack và plugin thì không. Vì vậy **không có "convert tự động"**: ta *tái hiện tính năng* bằng các lớp, mỗi lớp làm đúng phần nó giỏi.

### 1.1. Các lớp công cụ

| Lớp | Là gì | Chạy ở đâu | Làm tốt |
|---|---|---|---|
| **Datapack** | Dữ liệu + function (`.mcfunction`) | Server (vanilla, không cần plugin) | Worldgen, loot, recipe, advancement, tag, logic nhẹ bằng command |
| **Resource pack** | Texture, model, âm thanh, lang | Client (gửi từ server) | Hình ảnh, âm thanh, model item |
| **Plugin trọn gói** (ví dụ Oraxen, MythicMobs) | Cấu hình YAML trên plugin có sẵn | Server Paper/Spigot | Item/block tùy biến, mob/boss/skill, không cần tự code |
| **Plugin tự viết (Java)** | Code của bạn | Server Paper/Spigot | GUI, kinh tế, lưu dữ liệu, sự kiện, cân bằng, chống exploit |

Người chơi vào bằng **client vanilla** (không mod).

### 1.2. Chọn đường đi theo yêu cầu

| Bạn cần | Đường đi gọn nhất |
|---|---|
| Chạy được cả trên server không có plugin/singleplayer | Datapack + resource pack |
| Server Paper, muốn nhanh, ít code | Datapack + Oraxen + MythicMobs |
| Cần GUI, kinh tế, lưu tiến trình | Thêm plugin Java |
| Mod chủ yếu là worldgen | Chỉ datapack (và resource pack nếu có texture) |

### 1.3. Quy tắc vàng
1. **Một nguồn sự thật cho mỗi hệ thống** (ví dụ nhiệm vụ chỉ ở một nơi).
2. **Làm hết P1 → test → mới sang P2.** Đừng chuyển mọi thứ cùng lúc.
3. **Luôn test trên bản sao**, không update thẳng server thật.
4. **Chỉ lấy asset nếu giấy phép cho phép** (đọc `LICENSE`, trang mod, hoặc hỏi tác giả; với server cá nhân phi thương mại vẫn nên ưu tiên nguồn rõ ràng, không phân phối lại trái phép).
5. **Tận dụng đồ có sẵn hợp lý trước khi tự làm lại:**
   - **Datapack có sẵn trên mạng:** trước khi tự chuyển một mod (đặc biệt là worldgen, công trình, cơ chế sinh tồn, cải tiến Ender Dragon, nông trại/nấu ăn...), hãy **tìm kiếm và tải các datapack đã có sẵn trên mạng** (Modrinth, Planet Minecraft, CurseForge, Smithed...) nếu hợp lý, đúng phiên bản và không xung đột.
   - **Model 3D & hình dạng có sẵn:** tương tự với model boss, mob, vũ khí, vật phẩm, đồ trang trí — **có thể tìm kiếm và tải sẵn các model/resource pack hợp lý trên mạng** (hoặc trích xuất/tinh chỉnh từ asset có sẵn) rồi chỉnh lại cho khớp phong cách và đạt chuẩn kiểm thử, không bắt buộc tự dựng tay từ số 0.

> **Lưu ý phiên bản:** tên thư mục, khóa JSON datapack, cú pháp NBT/SNBT, khóa cấu hình Oraxen/MythicMobs **đổi theo phiên bản**. Mọi đoạn mẫu dưới đây là *mẫu cấu trúc*, không bảo đảm chạy nguyên xi. Luôn đối chiếu wiki/generator của đúng phiên bản bạn dùng.

---

## 2. Chuẩn bị môi trường & cấu trúc thư mục

- [ ] Server thử cùng phiên bản với server thật (Paper nếu dùng plugin)
- [ ] Plugin cần dùng đã cài (ví dụ MythicMobs, Oraxen)
- [ ] Một **client vanilla sạch** để test đúng như người chơi thật
- [ ] Git cho toàn bộ dự án, thư mục `backup/`
- [ ] Log đầy đủ, xem console sau mỗi lần reload
- [ ] Công cụ đo hiệu năng (ví dụ spark)

```
project/
├── mod-source/          # .jar mod gốc + assets giải nén (CHỈ ĐỌC)
├── inventory/           # bảng kiểm kê (mục 3)
├── datapack/            # → nén thành .zip
│   ├── pack.mcmeta
│   └── data/<namespace>/{function,advancement,loot_table,recipe,tags,worldgen,...}
├── resourcepack/        # texture, model, lang, sounds
├── plugin-config/       # cấu hình plugin trọn gói (Oraxen, MythicMobs...)
├── plugin-source/       # (nếu có) Java, Gradle
├── tools/               # build, validate
└── tests/               # script kiểm thử
```

---

## 3. Kiểm kê mod (làm đầu tiên)

Mở `.jar` của mod bằng công cụ giải nén và phân loại:

```
assets/<modid>/textures/        → resource pack
assets/<modid>/models/          → resource pack
assets/<modid>/lang/*.json      → resource pack (tên hiển thị)
assets/<modid>/sounds*          → resource pack
data/<modid>/recipe(s)/         → datapack
data/<modid>/loot_table(s)/     → datapack
data/<modid>/advancement(s)/    → datapack
data/<modid>/tags/              → datapack
data/<modid>/worldgen/          → datapack
(class Java)                    → phải tái hiện thủ công
```

### 3.1. Phân loại mod
Đếm nhanh để biết mức độ khó:

| Thành phần | Có trong mod? | Mức chuyển |
|---|---|---|
| `data/` có đủ recipe/loot/worldgen | ☐ | Dễ (copy + sửa) |
| Item mới (class Java) | ☐ | Trung bình (component + resource pack hoặc Oraxen) |
| Block mới | ☐ | Khó (số biến thể hữu hạn) |
| Mob/boss mới | ☐ | Khó (datapack/MythicMobs) |
| GUI/HUD/keybind | ☐ | Rất khó / loại |
| Máy móc/năng lượng | ☐ | Tự code / loại |

### 3.2. Bảng kiểm kê

**Items**
| ID mod | Tên | Loại | Chỉ số | Texture | Recipe | Giai đoạn | Ưu tiên |
|---|---|---|---|---|---|---|---|
| ruby_sword | Ruby Sword | tool | dmg `[ĐIỀN]`, độ bền `[ĐIỀN]` | ruby_sword.png | 2 ruby + 1 stick | Sớm | P1 |

**Blocks**
| ID | Tên | Độ cứng | Drop | Texture | Ưu tiên |
|---|---|---|---|---|---|
| ruby_ore | Ruby Ore | 3 | ruby | ruby_ore.png | P1 |

**Mobs / Boss**
| ID | Tên | Máu | Sát thương | Kỹ năng | Drop | Xuất hiện ở | Ưu tiên |
|---|---|---|---|---|---|---|---|
| ruby_golem | Ruby Golem | 200 | 12 | dậm đất gây choáng | ruby 1-3 | `[ĐIỀN]` | P2 |

**Worldgen**
| Thành phần | Loại | Làm bằng datapack được? | Ưu tiên |
|---|---|---|---|
| Ruby Caves | biome + feature | Có | P2 |

**Cơ chế đặc biệt**
| Cơ chế | Tái hiện được? | Cách giản lược | Lớp |
|---|---|---|---|
| Kiếm bắn tia sáng khi chuột phải | Có | Item custom + skill/function | Plugin/datapack |
| Dimension mới | Có, khó | Datapack dimension hoặc world riêng | Datapack |
| Máy phát điện | Không dễ | Bỏ / tự code | Plugin Java |

> **Quy tắc:** chốt phạm vi trước. Mọi thứ ở hàng "Rất khó / loại" nên bỏ hoặc làm bản đơn giản ở P2.

---

## 4. Datapack (lớp dữ liệu và logic nhẹ)

### 4.1. Khung
`datapack/pack.mcmeta`:
```json
{
  "pack": {
    "pack_format": 0,
    "description": "Mo ta datapack"
  }
}
```
- `pack_format` phải khớp phiên bản Minecraft (tra wiki *Pack format*). Giá trị `0` chỉ là chỗ trống; cách khai báo có thể khác ở bản mới.
- **Thư mục:** khoảng 1.21 trở đi dùng **số ít** (`recipe/`, `loot_table/`, `advancement/`, `function/`); bản cũ dùng **số nhiều**.
- Dùng **một namespace riêng** (ví dụ `mymod`) để tránh trùng.
- Đóng gói: nén sao cho `pack.mcmeta` nằm ở **gốc zip**, đặt vào `<world>/datapacks/`, kiểm tra `/datapack list`.

### 4.2. Chuyển dữ liệu trực tiếp từ mod
1. Copy `data/<modid>/...` sang `datapack/data/<namespace>/...`.
2. Đổi mọi tham chiếu `modid:` → `namespace:` trong file.
3. **Mọi tham chiếu tới item/block/mob của mod mà bạn chưa tái hiện** sẽ vỡ: thay bằng item vanilla, hoặc dùng item component (mục 4.4), hoặc bỏ.
4. Sửa các khóa theo phiên bản (đối chiếu generator), rồi `/reload` xem console.

### 4.3. Loot table, advancement, function
**Loot table** `data/mymod/loot_table/chests/example.json`:
```json
{
  "type": "minecraft:chest",
  "pools": [
    {
      "rolls": { "min": 1, "max": 3 },
      "entries": [
        { "type": "minecraft:item", "name": "minecraft:iron_ingot", "weight": 10 },
        { "type": "minecraft:item", "name": "minecraft:emerald",    "weight": 3 }
      ]
    }
  ]
}
```
- Muốn **ghi đè** loot vanilla/datapack khác: đặt cùng đường dẫn và để datapack của bạn ưu tiên cao hơn (thứ tự nạp trong `/datapack list`).

**Function** `data/mymod/function/hello.mcfunction`:
```mcfunction
tellraw @a {"text":"Hello","color":"gold"}
```
- Chạy khi nạp/mỗi tick bằng tag `#minecraft:load` / `#minecraft:tick` (đặt trong `data/minecraft/tags/function/`).
- **`tick` chạy mỗi tick → dùng tiết kiệm**, tránh quét entity toàn thế giới liên tục.

**Advancement** (hướng dẫn, mốc, thưởng nhỏ): gắn `rewards.function` để chạy function khi đạt. Khóa điều kiện (ví dụ `structures`/`structure`) khác nhau theo phiên bản.

### 4.4. Item tùy biến trong vanilla (item component)
Bản mới cho phép đặt trên **item vanilla** các component như tên, mô tả, thuộc tính (`attribute_modifiers`), `custom_model_data`/model riêng, độ bền... Nhờ đó tạo "item mới" không cần plugin, kết hợp resource pack cho hình ảnh. Cú pháp component thay đổi theo phiên bản, hãy tạo bằng generator rồi thử lệnh `/give` trong game.

Hạn chế: không tạo được **hành vi mới** (ví dụ chuột phải bắn tia) nếu không có function/plugin kích hoạt.

### 4.5. Recipe
Recipe datapack: nguyên liệu là **item vanilla**; kết quả có thể là item vanilla kèm component. Nguyên liệu custom → dùng plugin (Oraxen) hoặc cơ chế khác.

### 4.6. Worldgen & Dimension
Thành phần: `dimension_type`, `dimension`, `worldgen/biome`, `noise_settings`, `configured_feature`, `placed_feature`, `structure`, `structure_set`, `template_pool` và `.nbt` công trình.
- Dùng **generator online** (như Misode) thay vì viết tay.
- **World đã tạo:** worldgen mới **chỉ xuất hiện ở chunk chưa từng tạo**. Dimension mới thì sinh mới, không đụng world cũ.
- Tránh nhiều datapack cùng sửa một biome/structure set (dễ gây địa hình lỗi/phẳng).

### 4.7. Hệ sinh thái công cụ, thư viện & hỗ trợ AI cho Datapack
Dùng đúng công cụ giúp viết nhanh, bắt lỗi ngay trước khi `/reload` và dễ bảo trì khi dự án lớn:

**0. Tìm & tận dụng Datapack / Model có sẵn trên mạng (ưu tiên trước khi tự viết)**
- **Kho tìm Datapack sẵn có:** **Modrinth**, **Planet Minecraft**, **Smithed**, **CurseForge** — nhiều mod worldgen/công trình/cơ chế đã có sẵn bản Datapack chính chủ hoặc tương đương (chỉ cần kiểm tra đúng phiên bản, đo TPS không spam `tick`, và không xung đột worldgen).
- **Kho tìm Model 3D / Resource Pack sẵn có:** **Modrinth**, **Planet Minecraft**, cộng đồng **Blockbench**, **GitHub (CC0/MIT)**... — có thể tải model/hình dạng hợp lý về tinh chỉnh lại bằng Blockbench (`bbmodel`/`blockbench` MCP) thay vì tự dựng từ đầu.

**1. Viết file nhanh và ít sai**
- **Misode (`misode.dev`)**: bộ generator chạy trên web cho loot table, recipe, advancement, predicate, worldgen... Dựng bằng giao diện rồi tải về dùng ngay. **Nên dùng đầu tiên** khi chuyển dữ liệu từ mod vì sinh JSON đúng theo từng phiên bản (nhớ chọn đúng phiên bản Minecraft đang chạy).
- **Spyglass** (extension VS Code): kiểm tra lỗi cú pháp command (`.mcfunction`) và JSON datapack Java ngay khi gõ, bắt lỗi sớm mà không cần reload server.
- **Datapack Hub Text Editor** (trên `datapack.wiki/resources`): tạo nhanh `/tellraw` và text component.

**2. Tự động hóa build (khi dự án vừa/lớn)**
- **Beet**: bộ công cụ build pack bằng Python — tự theo dõi thay đổi file, liên kết với world thử và xuất pack dạng `.zip` hoặc thư mục.
- **Bolt / Mecha**: cho phép viết command kèm scripting lúc biên dịch (tập con Python gắn vào cú pháp command). Rất hợp để sinh hàng loạt skill boss hoặc biến thể thay vì viết tay từng file `.mcfunction`.
- **Template khởi tạo**: ví dụ `yo beet` (`generator-beet`) tạo sẵn khung datapack/resource pack, cùng các repo template trên GitHub.
- **Smithed Weld**: công cụ gộp nhiều datapack và resource pack, tự xử lý tương thích khi dự án dùng nhiều thư viện.

**3. Thư viện datapack có sẵn**
- **Bookshelf** (Gunivers): thư viện dạng module (toán, vector, raycast, điều khiển entity, block, máu...), chọn đúng module cần dùng — rất hợp làm skill boss hoặc cơ chế nâng cao.
- **Smithed**: vừa là cộng đồng chia sẻ vừa cung cấp chuẩn tương thích và bộ thư viện kỹ thuật.
- **Danh sách thư viện mở rộng**: xem tại `datapack.wiki/resources` (raycast Iris, Player Motion, GUI, logger...).

**4. Cộng đồng hỏi đáp & đối chiếu phiên bản**
- **Discord Datapack Hub**: hỏi về datapack, resource pack và command.
- **Discord Minecraft Commands**: hỏi về datapack/command Java.
- **Discord Blockbench**: hỗ trợ làm model 3D và rigging/animation.
- **`datapack.wiki`** & **công cụ so sánh (diff) file vanilla giữa hai phiên bản**: rất cần mỗi khi Minecraft đổi cú pháp JSON/command/item model.

**5. Hỗ trợ bằng AI (MCP)**
- **MineCode MCP** (`minecode-mcp` trên PyPI): server MCP cho datapack tích hợp wiki, Spyglass, Misode và Mojira (dùng với VS Code, Claude Desktop...), hỗ trợ kiểm tra cú pháp và cấu trúc datapack.
- **`minecraft-developing-mcp`** (`pickaid/mc-developing-mcp`): cho phép AI kiểm tra log, `.jar` và dữ liệu vanilla trước khi viết code (kèm skill tùy chọn). **Lưu ý bản quyền:** repo này dùng giấy phép **PolyForm Noncommercial** (chỉ dùng phi thương mại nếu không có thỏa thuận riêng).

---

## 5. Resource pack & plugin trọn gói (Oraxen, MythicMobs)

### 5.1. Resource pack từ asset mod
1. Copy `assets/<modid>/textures|models|sounds|lang` vào resource pack, **đổi namespace** trong model JSON (`modid:item/x` → namespace của bạn).
2. PNG kích thước lũy thừa của 2 (16/32/64), tên chữ thường, không dấu cách.
3. Gắn model vào item thông qua `custom_model_data`/model riêng (theo phiên bản).
4. Phát cho người chơi bằng `server.properties` hoặc plugin (Oraxen tự dựng và gửi pack).
5. Giữ pack **nhẹ**.

### 5.2. Oraxen (item, block, furniture, recipe)
`plugins/Oraxen/items/ten.yml` (mẫu cấu trúc):
```yaml
ruby_sword:
  displayname: "<red>Ruby Sword"
  material: DIAMOND_SWORD
  Pack:
    generate_model: true
    parent_model: "item/handheld"
    textures:
      - default/ruby_sword.png
  AttributeModifiers:
    - attribute: ATTACK_DAMAGE      # bản cũ dùng GENERIC_ATTACK_DAMAGE
      amount: 5
      operation: 0
      slot: HAND
  Mechanics:
    durability:
      value: 800
```
Recipe `plugins/Oraxen/recipes/shaped.yml`:
```yaml
ruby_sword:
  result:
    oraxen_item: ruby_sword
  shape:
    - " R "
    - " R "
    - " S "
  ingredients:
    R:
      oraxen_item: ruby
    S: STICK
```
- **Block:** dùng *noteblock/stringblock*, số biến thể hữu hạn, chỉ cho block thật cần.
- **Tên attribute/material đổi theo phiên bản**; kiểm tra console khi reload.
- **Material nền:** chọn nền ít gây nhầm; nếu nền vanilla dễ craft (ví dụ blaze rod) người chơi có thể dùng item custom làm nguyên liệu thường → chặn bằng plugin (mục 7.2).
- Dọn file item mẫu đi kèm plugin để tránh trùng ID.
- Build pack: `/oraxen reload all` → `/oraxen pack`.

### 5.3. MythicMobs (mob, boss, skill, drop)
`plugins/MythicMobs/Mobs/ten.yml`:
```yaml
RubyGolem:
  Type: IRON_GOLEM
  Display: '&cRuby Golem'
  Health: 200
  Damage: 12
  Armor: 6
  Options:
    MovementSpeed: 0.25
    KnockbackResistance: 0.6
    PreventOtherDrops: true
  BossBar:
    Enabled: true
    Title: '&cRuby Golem'
    Color: RED
    Style: SEGMENTED_10
    Range: 32
  Skills:
    - skill{s=RubySmash} @Self ~onTimer:160
  Drops:
    - RubyGolemDrops
```
Skill `plugins/MythicMobs/Skills/ten.yml`:
```yaml
RubySmash:
  Skills:
    - sound{s=entity.iron_golem.attack;v=1;p=0.6} @Self
    - effect:particlesphere{p=crit;amount=40;radius=4} @Self
    - delay 15
    - damage{amount=8} @PlayersInRadius{r=4}
    - potion{type=SLOWNESS;duration=60;level=1} @PlayersInRadius{r=4}
```
Drop `plugins/MythicMobs/DropTables/ten.yml`:
```yaml
RubyGolemDrops:
  Drops:
    - iron_ingot 2-5 1
    - exp 200 1
    - cmd{cmd="oraxen give <trigger.name> ruby 2"} 1
```
- Chỉ dùng mechanic có trong bản **Free**; khóa tham số đổi theo phiên bản.
- Rơi item của plugin khác (Oraxen): cách chắc chắn nhất là gọi lệnh `oraxen give`.
- **Server offline-mode:** không dùng `Type: PLAYER`/`Disguise: PLAYER`/`PlayerHead` theo tên tài khoản; dùng mob vanilla + scale + giáp màu + item Oraxen đội/cầm.
- Spawn: bản Free dùng spawner đặt tay hoặc `/mm mobs spawn <ID>`.

---

## 6. BOSS: DATAPACK hay PLUGIN? (Cổng duyệt Model Boss)

### 6.1. Cổng duyệt Model Boss (Làm trước khi chốt công nghệ)
> **Quy tắc bắt buộc:** Phần boss **chỉ làm bằng Datapack nếu model boss đạt mức chấp nhận được** khi xem và đánh thử thực tế trong game. Nếu **model không đạt → chuyển sang Plugin** (MythicMobs + BetterModel/ModelEngine, hoặc plugin Java). Không cố ép làm boss bằng datapack khi hình ảnh/chuyển động/hitbox chưa ổn.

**Quy trình duyệt mẫu nhanh (Model Prototype Gate):**
1. Chọn **1 boss tiêu biểu** (hoặc boss có hình dạng phức tạp nhất trong P1).
2. Dựng thử **hoặc tải sẵn 1 model/hình dạng hợp lý từ trên mạng** (Modrinth, Planet Minecraft, cộng đồng Blockbench/GitHub...) rồi chỉnh trên **Blockbench**, xuất sang **Datapack + Resource Pack** bằng plugin **Animated Java** (hoặc `item_display`/`block_display` + mob ẩn làm hitbox).
3. Vào server thử bằng **client vanilla sạch**, spawn boss, cho đi lại và chạy thử 1 animation tấn công.
4. Chấm theo **Checklist duyệt model** dưới đây:
   - [ ] **Ngoại hình & tỉ lệ:** cận cảnh và nhìn xa đúng ý, không bị nhấp nháy mặt khối (*z-fighting*), không lệch góc/tỉ lệ.
   - [ ] **Animation & độ mượt:** idle/walk/attack ở 20 TPS nhìn tự nhiên, không cảm giác quá giật hoặc trễ khó chịu.
   - [ ] **Hiển thị & ánh sáng (Culling / Lighting):** quay camera ở mép màn hình boss to không bị biến mất đột ngột (*frustum culling*); đi vào chỗ tối/góc tường model không bị tối đen bất thường.
   - [ ] **Hitbox khi chiến đấu:** chém/bắn vào thân boss trúng đúng chỗ nhìn thấy, không bị "đánh hụt ảo" do model vươn lệch xa hitbox gốc.
   - [ ] **Hiệu năng:** số xương (`item_display` = 1 entity/bone) ở mức hợp lý; spawn 2–3 con cùng lúc FPS client và TPS server (≥ 18) vẫn ổn.
5. **Chốt nhánh ngay sau khi chấm:**
   - **Tất cả mục quan trọng ĐẠT (bạn chấp nhận được)** → Làm boss bằng **Datapack** (dùng thêm **Bolt/Mecha** + **Bookshelf** để viết skill gọn hơn).
   - **KHÔNG ĐẠT** → Chuyển phần boss sang **Plugin**:
     - **MythicMobs + BetterModel** *(miễn phí, mã nguồn mở MIT)*: dùng packet `item_display` hiện đại, đọc thẳng `.bbmodel` của Blockbench, có IK/Molang, đồng bộ hitbox theo animation cả client lẫn server, chạy tốt Paper & Folia, không cần core shader.
     - **MythicMobs + ModelEngine** *(trả phí)*: hệ sinh thái lớn, 50+ mechanic MythicMobs sẵn, tương thích sẵn phần lớn pack boss trên chợ.
     - **Plugin Java tự viết**: khi cần AI/hitbox/cơ chế đặc thù vượt khung MythicMobs Free.

### 6.2. So sánh Datapack vs Plugin cho Boss
| Tiêu chí | Boss bằng **Datapack** | Boss bằng **Plugin (MythicMobs + BetterModel/ModelEngine / Java)** |
|---|---|---|
| Cần plugin | Không (vanilla thuần) | Có (Paper/Spigot/Folia) |
| Chạy singleplayer / server không plugin | Có | Không |
| Model 3D & animation | Mob vanilla + `item_display`/`block_display` (thủ công hoặc **Blockbench + Animated Java**). Mỗi bone = 1 entity; dễ gặp giới hạn culling, ánh sáng, lệch hitbox, đổi cú pháp item model (1.21.4+) | **BetterModel** (miễn phí, packet `item_display`, hitbox theo animation, đọc `.bbmodel`) hoặc **ModelEngine** (trả phí, nhiều mechanic sẵn); đồng bộ hitbox & mạng tốt hơn nhiều khi boss phức tạp |
| Kỹ năng/AI phức tạp, nhiều pha | Làm được (đỡ vất vả hơn nếu dùng **Bolt/Mecha** + **Bookshelf**), nhưng vẫn khó bảo trì AI phức tạp | Dễ hơn nhiều (skill, điều kiện, trigger, targeter sẵn trong MythicMobs hoặc tự viết Java) |
| Tùy biến nhanh, thử nghiệm | Trung bình–chậm (build Beet + `/reload`) | Nhanh (`/mm reload`, reload model) |
| Hiệu năng | Tốt với boss ít bone & ít quét tick; dễ nặng entity/packet nếu boss 30–50 bone và spawn nhiều con | Tối ưu tốt hơn cho model nhiều bone & nhiều boss đồng thời (đặc biệt BetterModel dạng packet) |
| Drop/bossbar/phần thưởng | Loot table + lệnh `bossbar` + function | Có sẵn trong cấu hình |
| Độ khó học | Cao (command, scoreboard, selector, Animated Java/Bolt) | Trung bình (YAML MythicMobs + Blockbench) hoặc cao nếu tự viết Java |

**Kết luận:** datapack không "xịn hơn" mặc định. Nó chỉ nên được chọn cho boss khi **vượt qua Cổng duyệt Model Boss (6.1)** và bạn ưu tiên thuần vanilla / không phụ thuộc plugin. Nếu model datapack không đạt hoặc boss nhiều pha phức tạp, dùng **Plugin** sẽ đẹp, khớp hitbox và dễ bảo trì hơn.

### 6.3. Khung boss bằng datapack (khi đã qua Cổng duyệt Model)
Các mảnh ghép:
1. **Model & Summon boss:** dùng mob gốc + tag/thuộc tính (`summon`, tạo cú pháp bằng Misode/generator theo đúng phiên bản) kết hợp model từ **Blockbench + Animated Java** (nếu dùng model 3D) hoặc display entity đơn giản.
2. **Đánh dấu** boss bằng tag (ví dụ `mymod_boss`).
3. **Thanh máu** bằng `bossbar`:
```mcfunction
bossbar add mymod:boss {"text":"Boss","color":"red"}
bossbar set mymod:boss players @a[distance=..40]
execute store result bossbar mymod:boss max run attribute @e[tag=mymod_boss,limit=1] minecraft:max_health get
execute store result bossbar mymod:boss value run data get entity @e[tag=mymod_boss,limit=1] Health
```
(chạy phần cập nhật `value` mỗi vài tick, không cần mỗi tick).
4. **Bộ đếm kỹ năng** bằng scoreboard (dự án nhiều boss/skill nên dùng **Bolt/Mecha** + **Bookshelf** thay vì viết tay lặp lại):
```mcfunction
# load
scoreboard objectives add mymod_timer dummy
# tick (hoặc function được gọi định kỳ)
execute as @e[tag=mymod_boss] run scoreboard players add @s mymod_timer 1
execute as @e[tag=mymod_boss,scores={mymod_timer=100..}] at @s run function mymod:boss/slam
```
5. **Skill** là function riêng (particle, sound, damage trong bán kính, hiệu ứng; có thể gọi module raycast/vector của **Bookshelf** cho skill bắn tia, đẩy lùi, vùng nổ):
```mcfunction
# mymod:boss/slam
scoreboard players set @s mymod_timer 0
playsound minecraft:entity.iron_golem.attack hostile @a ~ ~ ~ 1 0.6
particle minecraft:crit ~ ~1 ~ 2 0.5 2 0.1 40
execute as @a[distance=..4] run damage @s 8 minecraft:mob_attack
```
6. **Chuyển pha** theo máu: dùng `execute if entity @e[tag=mymod_boss,...]` kết hợp kiểm tra `Health`, đặt tag pha (`mymod_phase2`) để chạy skill khác và đổi animation model.
7. **Thưởng khi hạ:** loot table của entity hoặc advancement với trigger `minecraft:player_killed_entity` lọc theo tag/NBT của boss; kết thúc bằng function phát thưởng.
8. **Dọn dẹp:** khi boss chết hoặc không còn, xóa toàn bộ entity model (`item_display` con), xóa bossbar (`bossbar remove`), reset scoreboard.

### 6.4. Chốt chọn
- **Bước 1 (Model Gate):** Test prototype model boss trên Datapack (6.1). **Model không đạt → đi thẳng nhánh Plugin**, không cần cân nhắc tiếp datapack cho boss.
- **Model datapack ĐẠT + boss ít/vừa kỹ năng, muốn thuần vanilla** → Datapack (kết hợp Blockbench + Animated Java + Beet/Bolt + Bookshelf).
- **Model datapack KHÔNG ĐẠT, hoặc boss nhiều pha/AI phức tạp/cần lặp cân bằng nhanh** → Plugin (MythicMobs + **BetterModel** miễn phí hoặc **ModelEngine** trả phí; thêm plugin Java nếu cần cơ chế riêng).
- **Kiến trúc lai (khuyến nghị thực tế):** Worldgen/công trình/loot/advancement ở **Datapack**, còn Boss ở **Plugin** khi model datapack chưa đạt kỳ vọng.

---

## 7. Plugin tự viết (Java) — chỉ khi cần

Chỉ làm những gì các lớp trên không làm được:

| Việc | Ví dụ |
|---|---|
| GUI | Shop, lò rèn, ba lô |
| Lưu dữ liệu | Tiến trình, tiền tệ (SQLite) |
| Kinh tế | Vault, giá mua bán |
| Cân bằng & chống exploit | Chặn craft item custom, giới hạn sát thương |
| Cổng tiến trình (gating) | Khóa boss/vùng theo giai đoạn |
| Liên kết hệ thống | Kill boss → tiến độ nhiệm vụ |

### 7.1. Cấu trúc
```
plugin-source/
├── build.gradle.kts
├── gradle.properties   (version=...) ← khai báo phiên bản MỘT lần
└── src/main/{java, resources}
```
Dùng **Gradle Wrapper**, JDK đúng phiên bản Paper của bạn, không dùng đường dẫn cố định theo máy.

### 7.2. Ví dụ: chặn craft ra đồ vanilla từ item custom
```java
@EventHandler
public void onPrepareCraft(PrepareItemCraftEvent e) {
    for (ItemStack it : e.getInventory().getMatrix()) {
        if (it != null && isCustom(it)) {   // nhận diện bằng PersistentDataContainer hoặc API plugin
            e.getInventory().setResult(null);
            return;
        }
    }
}
```
- Item **đã phát** cho người chơi vẫn nằm trong túi họ; sửa cấu hình chỉ tác động item mới trừ khi bạn thu hồi/đổi.

### 7.3. Nguyên tắc code
- Ghi dữ liệu **không chặn main thread**.
- Mọi GUI chuyển item phải chống dupe (cancel đúng click/drag, xử lý đóng GUI giữa chừng).
- Logic thuần (sát thương, tỉ lệ, cây tiền quyết) viết **unit test**; MockBukkit cho phần cần giả lập server.
- Mỗi thay đổi cấu trúc dữ liệu có **số phiên bản schema + migrate**.

---

## 8. Cân bằng & cổng tiến trình

Mod cân bằng cho môi trường modpack; server vanilla-based thì khác. Lỗi hay gặp: **đồ đầu game quá mạnh** và **boss đánh một phát**.

### 8.1. Neo chỉ số vào vanilla
So với các bậc vanilla (gỗ → đá → sắt → kim cương → netherite; tra số liệu chính xác trên wiki của phiên bản):
- Vũ khí custom cùng giai đoạn nằm trong khoảng ± bậc vanilla tương ứng.
- Chỉ vượt bậc khi bù bằng điều kiện khó (boss, nguyên liệu hiếm).

| Item | Giai đoạn | Bậc vanilla so sánh | Sát thương mục tiêu | Độ bền | Cách có được |
|---|---|---|---|---|---|
| `[ĐIỀN]` | Sớm | Sắt | `[ĐIỀN]` | `[ĐIỀN]` | Craft |
| `[ĐIỀN]` | Giữa | Kim cương | `[ĐIỀN]` | `[ĐIỀN]` | Boss |
| `[ĐIỀN]` | Muộn | Netherite | `[ĐIỀN]` | `[ĐIỀN]` | Boss muộn |

### 8.2. Boss so với giáp
- Tính **sát thương boss sau giáp** với bộ giáp điển hình ở mỗi giai đoạn; người mặc đúng bậc chịu được **nhiều hơn một đòn**.
- Skill AOE nặng cần **báo hiệu** (delay + particle/âm thanh).
- Test 1 người rồi 3-5 người; chỉnh máu theo số người nếu cần.

### 8.3. Cổng tiến trình
| Giai đoạn | Điều kiện mở | Khóa bằng |
|---|---|---|
| Sớm | Mặc định | – |
| Giữa | Hạ boss giai đoạn sớm | Cờ tiến trình (plugin/scoreboard) + key item |
| Muộn | Hạ boss giai đoạn giữa | Cờ tiến trình + yêu cầu cấp |

### 8.4. Kinh tế
Drop thấp rồi tăng dần; tránh item "phá" nền kinh tế (vô hạn, dupe); giá mua cao hơn giá bán lại.

---

## 9. KIỂM THỬ

### 9.1. Kiểm tra tĩnh

`tests/validate.py` (mẫu; chỉnh đường dẫn theo dự án):

```python
#!/usr/bin/env python3
"""Kiểm tra tĩnh. Chạy tại gốc dự án: python tests/validate.py"""
import sys, re, json
from pathlib import Path
import yaml  # pip install pyyaml

ROOT = Path(".")
DP   = ROOT / "datapack"
CFG  = ROOT / "plugin-config"
errors = []

def load_yaml(p):
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as e:
        errors.append(f"[YAML] {p}: {e}")
        return {}

# ---------- DATAPACK ----------
if DP.exists():
    mcmeta = DP / "pack.mcmeta"
    if not mcmeta.exists():
        errors.append("[DP] thiếu pack.mcmeta")
    else:
        try:
            if "pack" not in json.loads(mcmeta.read_text(encoding="utf-8")):
                errors.append("[DP] pack.mcmeta thiếu khóa 'pack'")
        except Exception as e:
            errors.append(f"[DP] pack.mcmeta lỗi JSON: {e}")

    for p in DP.rglob("*.json"):
        if p.name == "pack.mcmeta": continue
        try: json.loads(p.read_text(encoding="utf-8"))
        except Exception as e: errors.append(f"[JSON] {p}: {e}")

    def fn_exists(ref):
        ns, _, path = ref.partition(":")
        return any((DP/"data"/ns/folder/f"{path}.mcfunction").exists()
                   for folder in ("function", "functions"))

    for p in DP.rglob("advancement*/**/*.json"):
        try: data = json.loads(p.read_text(encoding="utf-8"))
        except Exception: continue
        ref = (data.get("rewards") or {}).get("function")
        if ref and not fn_exists(ref):
            errors.append(f"[DP] {p}: function '{ref}' không tồn tại")

    # function gọi function khác phải tồn tại
    for p in DP.rglob("*.mcfunction"):
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for ref in re.findall(r"\bfunction\s+([a-z0-9_.\-]+:[a-z0-9_./\-]+)", line):
                if not ref.startswith("#") and not fn_exists(ref):
                    errors.append(f"[DP] {p}:{i}: function '{ref}' không tồn tại")

# ---------- ORAXEN ----------
OR = CFG / "Oraxen"
items = set()
if (OR / "items").exists():
    for f in (OR / "items").glob("*.yml"):
        for item_id, cfg in load_yaml(f).items():
            items.add(item_id)
            if not isinstance(cfg, dict) or "material" not in cfg:
                errors.append(f"[ORAXEN] {item_id}: thiếu 'material'"); continue
            for tex in ((cfg.get("Pack") or {}).get("textures") or []):
                p = OR/"pack"/"textures"/(tex if tex.endswith(".png") else tex + ".png")
                if not p.exists(): errors.append(f"[TEXTURE] {item_id}: không thấy {p}")

    PNG = b"\x89PNG\r\n\x1a\n"
    pow2 = lambda n: n > 0 and (n & (n - 1)) == 0
    for p in (OR/"pack"/"textures").rglob("*.png"):
        d = p.read_bytes()
        if d[:8] != PNG: errors.append(f"[PNG] header sai: {p}"); continue
        w = int.from_bytes(d[16:20], "big"); h = int.from_bytes(d[20:24], "big")
        if not (pow2(w) and pow2(h)): errors.append(f"[PNG] {w}x{h} không lũy thừa 2: {p}")

    def refs(n):
        if isinstance(n, dict):
            if "oraxen_item" in n: yield n["oraxen_item"]
            for v in n.values(): yield from refs(v)
        elif isinstance(n, list):
            for v in n: yield from refs(v)

    if (OR / "recipes").exists():
        for f in (OR / "recipes").glob("*.yml"):
            for rid, cfg in load_yaml(f).items():
                for r in refs(cfg):
                    if r not in items: errors.append(f"[RECIPE] {rid}: item '{r}' không tồn tại")

# ---------- MYTHICMOBS ----------
MM = CFG / "MythicMobs"
mobs, skills = set(), set()
if (MM / "Mobs").exists():
    for f in (MM/"Mobs").rglob("*.yml"):   mobs   |= set(load_yaml(f).keys())
    for f in (MM/"Skills").rglob("*.yml"): skills |= set(load_yaml(f).keys())
    for f in (MM/"Mobs").rglob("*.yml"):
        txt = f.read_text(encoding="utf-8")
        for i, line in enumerate(txt.splitlines(), 1):
            if re.search(r"(Type|Disguise)\s*:\s*PLAYER\b", line, re.I):
                errors.append(f"[CẤM] {f}:{i}: {line.strip()}")
        for s in set(re.findall(r"skill\{s=([A-Za-z0-9_]+)", txt)):
            if s not in skills: errors.append(f"[MOB] {f.name}: skill '{s}' không tồn tại")
    for sub in ("DropTables", "Drops"):
        d = MM / sub
        if d.exists():
            for f in d.rglob("*.yml"):
                if re.search(r"cmd\{c=", f.read_text(encoding="utf-8")):
                    errors.append(f"[DROP] {f}: dùng 'c=' thay vì 'cmd='")

# tên cũ không dùng cho bản mới (chỉnh theo phiên bản)
for f in CFG.rglob("*.yml"):
    if "GENERIC_ATTACK_DAMAGE" in f.read_text(encoding="utf-8"):
        errors.append(f"[TÊN CŨ] {f}: GENERIC_ATTACK_DAMAGE")

print(f"Oraxen item: {len(items)} | Mob: {len(mobs)} | Skill: {len(skills)}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("OK: không có lỗi.")
```
Chạy thêm `yamllint` cho thư mục cấu hình. Script thoát mã ≠ 0 khi có lỗi để gắn vào CI.

### 9.2. Kiểm thử Datapack
- [ ] `/datapack list` thấy datapack ở trạng thái bật
- [ ] `/reload` **không lỗi** JSON/function trong console
- [ ] `/function <ns>:<hàm>` chạy đúng
- [ ] `/advancement grant @s only <ns>:<id>` → thưởng chạy; điều kiện kích hoạt hoạt động đúng
- [ ] `/loot give @s loot <ns>:<bảng>` ra đúng; mở 30-50 rương kiểm tra tỉ lệ
- [ ] Worldgen: `/locate structure|biome <id>` tìm thấy; thử ở **chunk mới**
- [ ] Không xung đột datapack khác (địa hình không phẳng, công trình không đè)
- [ ] Hàm `tick` không làm tụt TPS (đo bằng spark)
- [ ] **Boss datapack (chỉ khi đã qua Cổng duyệt Model 6.1):** summon được; model không z-fighting/không biến mất khi nhìn mép màn hình (frustum culling); hitbox khớp khi đánh; bossbar đúng và dọn sạch entity `item_display`/bossbar/scoreboard khi boss chết; skill chạy theo timer; chuyển pha & thưởng đúng

### 9.3. Kiểm thử Resource pack, Oraxen, MythicMobs
**A. Khởi động**
- [ ] Console không `ERROR`/`Exception` khi start
- [ ] `/oraxen reload all`, `/mm reload` không báo lỗi
- [ ] Client sạch chấp nhận resource pack, không báo lỗi tải

**B. Item** (lặp từng item)
- [ ] Nhận được item; texture/model đúng ở tay, inventory, item rơi, item frame
- [ ] Tên, lore đúng; chỉ số (damage, độ bền) đúng khi đánh thử
- [ ] Anvil/enchant không đổi item bất ngờ (kiểm tra có chủ ý)
- [ ] **Không craft được đồ vanilla bằng item custom**

**C. Recipe**
- [ ] Craft đúng item, đúng số lượng; nguyên liệu sai không ra kết quả; recipe book đúng (nếu bật)

**D. Block**
- [ ] Đặt đúng texture; phá đúng công cụ/thời gian/drop; silk touch, fortune đúng
- [ ] Không đổi hình khi có redstone/note block bên cạnh; restart vẫn đúng

**E. Mob & boss**
- [ ] Spawn được; máu, sát thương, tên, bossbar đúng
- [ ] Model 3D (BetterModel/ModelEngine nếu dùng): animation mượt, hitbox khớp khi đánh, tải pack sạch trên client vanilla
- [ ] Skill đúng điều kiện; hạt/âm thanh không spam
- [ ] Giết 50-100 lần: drop đúng tỉ lệ
- [ ] Không crash khi chết/chunk unload; không file nào dùng `Type: PLAYER`

### 9.4. Kiểm thử tích hợp & cân bằng
- [ ] Datapack ↔ plugin không lặp hoặc mâu thuẫn (một nguồn sự thật mỗi hệ thống)
- [ ] **Cổng tiến trình:** chưa đủ điều kiện không vào được; đủ thì vào được
- [ ] **Sát thương boss:** bộ giáp đúng giai đoạn chịu ≥ số đòn mục tiêu (mục 8.2)
- [ ] **Vũ khí:** sát thương nằm trong khung (mục 8.1), không có item sớm vượt bậc
- [ ] Đi hết chuỗi tân thủ → giữa game bằng tài khoản mới, ghi chỗ kẹt/nhàm
- [ ] Kinh tế: mua/bán đúng, số dư không âm

### 9.5. Độ bền & an ninh
- [ ] Restart giữa chừng: item, block, dữ liệu giữ nguyên
- [ ] Thử dupe: thả item + thoát, chết + thoát, shift-click, kéo thả, số phím, hopper, đóng GUI giữa chừng, thoát khi GUI mở
- [ ] Người thường không dùng được lệnh admin (kiểm bằng tài khoản không OP)
- [ ] Server offline-mode: có lớp đăng nhập; không cấp OP theo tên; người chưa đăng nhập không di chuyển/gõ lệnh/mở GUI
- [ ] Client khác phiên bản (nếu dùng ViaVersion): pack vẫn hiển thị

### 9.6. Hiệu năng
- [ ] Spawn 5+ boss / 20+ mob cùng lúc: đo TPS (spark/timings), mục tiêu **≥ 18**, ghi TPS thấp nhất `[ĐIỀN]`
- [ ] Skill `~onTimer`/tick function không quá dày; số hạt hợp lý
- [ ] Resource pack nhẹ, tải nhanh
- [ ] Ghi dữ liệu không chặn main thread
- [ ] 2-5 người chơi cùng thao tác không xung đột dữ liệu

### 9.7. Ma trận nghiệm thu
| Hạng mục | Số lượng | Pass | Fail | Ghi chú |
|---|---|---|---|---|
| Datapack: function/advancement/loot | | | | |
| Datapack: worldgen | | | | |
| Resource pack | | | | |
| Item | | | | |
| Recipe | | | | |
| Block | | | | |
| Mob/Boss | | | | |
| Skill | | | | |
| Plugin Java (nếu có) | | | | |
| Cân bằng & tiến trình | | | | |
| Hiệu năng | | | | |
| Bảo mật | | | | |

**Tiêu chí hoàn thành P1:** 100% item/recipe/function pass, không lỗi console, TPS ≥ 18, pack nhận được trên client sạch, không dupe, người thường không dùng được lệnh admin.

### 9.8. Hồi quy
Sau mỗi thay đổi: chạy `validate.py` → reload xem console → test lại mục liên quan + phần vừa sửa → commit Git kèm ghi chú đã test gì.

---

## 10. TRIỂN KHAI

### 10.1. Trước khi triển khai
- [ ] Backup: world, dữ liệu plugin, cấu hình plugin, datapack
- [ ] Triển khai thử trên **bản sao server**
- [ ] Ghi bản backup + phiên bản vào `CHANGELOG.md`
- [ ] Ghi **bảng phiên bản** đã test (Minecraft, Paper, từng plugin, từng datapack)

### 10.2. Nếu server đã có người chơi
- **Map đã tạo không đổi được:** worldgen datapack mới chỉ ở chunk mới.
- **Item đã phát tồn tại vĩnh viễn trong túi:** muốn đổi chỉ số thì sửa định nghĩa (nếu item đọc chỉ số từ cấu hình) hoặc thêm cơ chế thu hồi/đổi.
- Thông báo trước khi có thay đổi cân bằng lớn.
- Thay đổi cấu trúc dữ liệu phải có migrate, test bằng bản sao dữ liệu thật.

### 10.3. Trình tự nạp lại
```text
/reload            (hoặc restart nếu đổi worldgen)
/oraxen reload all (nếu dùng)
/mm reload         (nếu dùng)
/<lenh-plugin> reload (nếu có)
```
Xem console sau mỗi lệnh; dừng nếu có `ERROR`.

### 10.4. Upload qua web panel
Nén `.zip` → upload đúng thư mục → Unarchive → xóa `.zip`. Không kéo thả hàng chục file lẻ.

### 10.5. Rollback
Dừng server → khôi phục backup → khởi động lại → ghi nguyên nhân vào `CHANGELOG.md`.

---

## 11. XỬ LÝ SỰ CỐ THƯỜNG GẶP

| Triệu chứng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| Datapack không nạp | Sai `pack.mcmeta`, `pack_format`, zip lồng thư mục | `/datapack list`, xem console; `pack.mcmeta` ở gốc zip |
| Function/advancement lỗi | Sai đường dẫn hoặc tên thư mục số ít/số nhiều | Đối chiếu quy ước theo phiên bản |
| Dữ liệu copy từ mod bị vỡ | Tham chiếu `modid:` chưa đổi/item mod chưa tái hiện | Đổi namespace, thay bằng item vanilla/component |
| Worldgen mới không thấy | Chunk đã tạo từ trước | Ra chunk mới hoặc dùng world/dimension mới |
| Địa hình phẳng/lạ | Xung đột nhiều datapack worldgen | Gỡ bớt datapack trùng chức năng, tạo world thử |
| Item hộp tím-đen | Sai đường dẫn texture/model, pack chưa tải | Kiểm tra namespace, `/oraxen pack`, xóa cache pack client |
| Item không có texture | Thiếu `Pack`, trùng `custom_model_data` | Kiểm tra `Pack`, không trùng ID |
| Reload báo tên attribute/material lạ | Tên đổi theo phiên bản | Đổi sang tên của phiên bản đang chạy |
| Recipe không craft | Sai ký tự ingredient, item chưa load | Xem console, so shape với ingredients |
| Block đổi hình lạ | Trùng `custom_variation` | Mỗi block một variation |
| Skill MythicMobs không chạy | Sai cú pháp/trigger | `/mm reload`, xem log, `/mm test` |
| Mob không drop item Oraxen | Sai lệnh/placeholder | Test `oraxen give` bằng console trước |
| Boss datapack để lại bossbar/scoreboard/model | Không dọn khi chết | Thêm bước dọn dẹp entity `item_display`, bossbar, scoreboard (6.3 mục 8) |
| Boss datapack biến mất ở mép màn hình / đánh hụt hitbox / lag vì nhiều bone | Frustum culling, lệch hitbox gốc, quá nhiều `item_display` | Giảm số bone, chỉnh tâm gốc/bounding box, hoặc **chuyển boss sang Plugin** (BetterModel/ModelEngine theo 6.1) |
| Lag khi nhiều mob | Skill/tick function dày, hạt nhiều | Giảm tần suất, giảm số hạt |
| Craft ra đồ lạ từ item custom | Nền vanilla dễ trùng recipe | Chặn craft bằng plugin (7.2), đổi material nền |
| Boss đánh một phát | Sát thương/giáp không cân | Chỉnh theo 8.2, thêm delay báo hiệu cho skill |

---

## 12. DANH SÁCH VIỆC CẦN LÀM (TODO)

**Chuẩn bị**
- [ ] Kiểm tra giấy phép mod/asset (và công cụ AI nếu dùng, lưu ý PolyForm Noncommercial)
- [ ] Kiểm kê mod (mục 3), phân loại mức khó
- [ ] **Tra & tận dụng sẵn có trên mạng:** tìm Datapack đã có sẵn (Modrinth, Planet Minecraft, Smithed...) cho các mod/tính năng tương đương, và tìm Model 3D / Resource Pack hợp lý nếu dùng lại được trước khi tự làm
- [ ] Chốt phạm vi P1/P2, loại cơ chế không làm được
- [ ] Chọn bộ công cụ hỗ trợ (Misode, Spyglass; dự án lớn thêm Beet/Bolt/Bookshelf/Smithed Weld — mục 4.7)
- [ ] Dựng server thử + Git
- [ ] **Cổng duyệt Model Boss (mục 6.1):** dựng 1 prototype model boss trên Datapack để kiểm tra thực tế; **đạt → làm boss bằng datapack; không đạt → chốt nhánh Plugin** (MythicMobs + BetterModel/ModelEngine hoặc Plugin Java)

**P1**
- [ ] Copy dữ liệu trực tiếp được (recipe/loot/worldgen) → datapack
- [ ] Asset → resource pack
- [ ] Item/recipe P1 (component hoặc Oraxen)
- [ ] Mob/boss P1 (theo kết quả Cổng duyệt Model Boss ở mục 6.1)
- [ ] Plugin Java cho phần cần thiết (GUI/dữ liệu/chống craft/gating)
- [ ] Chạy `validate.py` + checklist 9.2-9.6
- [ ] Sửa lỗi, cân bằng (mục 8)

**P2**
- [ ] Worldgen/dimension, block, furniture, boss thêm
- [ ] Unit test cho logic plugin

**Phát hành**
- [ ] Backup + triển khai thử → triển khai thật (mục 10)
- [ ] README, bảng phiên bản, đánh dấu phiên bản

---

*Gợi ý:* gửi danh sách item/mob/worldgen của mod cụ thể (hoặc bảng kiểm kê đã điền), mình sẽ sinh sẵn `datapack/`, cấu hình Oraxen/MythicMobs tương ứng.
