"""Player-facing additions for the V4 package."""
import json
import re

NS = "trip_monogatari:"
RACES = ("Tiên", "Người lùn", "Nhân loại", "Quỷ", "Thiên nhân", "Ngư nhân", "Long nhân", "Thú nhân")


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def button(name, cmd):
    return {"label": {"text": name}, "action": {"type": "minecraft:run_command", "command": "trigger " + cmd}}


def message(text):
    return [{"type": "minecraft:plain_message", "contents": {"text": text}}]


def build(data):
    fn = data / "function"
    dialogs = data / "dialog"

    def append(key, *lines):
        with (fn / (key + ".mcfunction")).open("a") as out:
            print("", *lines, sep="\n", file=out)

    def edit(key, title, body):
        path = dialogs / (key + ".json")
        obj = json.loads(path.read_text())
        obj.update(title={"text": title}, body=message(body))
        return obj

    main = edit("main", "Hành trình", "Chọn một mục. Nhấn L để xem tiến độ nghề.")
    main["actions"] = [button(name, f"tm_dialog set {code}") for name, code in (
        ("Nhiệm vụ", 70), ("Bốn nguyên tố", 90), ("Chức nghiệp", 92), ("Cổng End", 30),
        ("Boss và bàn tế", 40), ("Rèn đồ", 50), ("Nâng bàn tế", 95), ("Câu cá", 60), ("Túi phụ kiện", 85))]
    main["actions"] += [button("Tộc", "tm_lineage set 9"), button("Kỹ năng", "tm_skill_cfg set 1")]
    write(dialogs / "main.json", main)
    for key, title, body, labels in (
        ("class_hub", "Chọn nghề", "Chọn một nghề. Học bằng điểm SP. Nhấn L để xem cây nghề.",
         ("Kiếm sĩ", "Pháp sư", "Cung thủ", "Hộ vệ", "Thích khách", "Học kỹ năng", "Hồ sơ", "Tẩy điểm, đổi nghề", "Quay lại")),
        ("spirit_journal", "Bốn nguyên tố", "Hỏa · Thủy · Phong · Thổ\nGặp tinh linh, vượt 5 chặng rồi trở về đền để liên kết.",
         ("Tiến độ", "Kỹ năng", "Khôi phục linh hồn", "Đặt lại / về thế giới")),
    ):
        menu = edit(key, title, body)
        for action, label in zip(menu["actions"], labels, strict=True):
            action["label"]["text"] = label
        write(dialogs / (key + ".json"), menu)
    skills = edit("element_skill_config", "Kỹ năng", "Giữ Shift và cuộn để chọn chiêu. Shift+F dùng chiêu đã chọn. F đổi tay.")
    write(dialogs / "element_skill_config.json", skills)

    write(dialogs / "lineage.json", {
        "type": "minecraft:multi_action", "title": {"text": "Chọn tộc"}, "columns": 2,
        "body": message("Chọn một lần. Tộc là danh tính, không cộng chỉ số hay giới hạn nghề."),
        "actions": [button(name, f"tm_lineage set {i}") for i, name in enumerate(RACES, 1)]})
    append("init", "scoreboard objectives add tm_lineage trigger", "scoreboard objectives add tm.lineage dummy")
    append("main", "execute as @a[scores={tm_lineage=1..}] run function trip_monogatari:guide/lineage",
           "execute if score #tick tm.clock matches 0 run scoreboard players enable @a tm_lineage")
    append("guide/lineage",
           "execute unless score @s tm.lineage matches 1..8 if score @s tm_lineage matches 1..8 run scoreboard players operation @s tm.lineage = @s tm_lineage",
           "execute unless score @s tm.lineage matches 1..8 run dialog show @s trip_monogatari:lineage",
           *(f'execute if score @s tm.lineage matches {i} run tellraw @s {{"text":"Tộc của bạn là {name}."}}' for i, name in enumerate(RACES, 1)),
           "scoreboard players set @s tm_lineage 0", "scoreboard players enable @s tm_lineage")
    starter = fn / "guide/give_starter_book.mcfunction"
    starter.write_text("\n".join(x for x in starter.read_text().splitlines() if x.startswith("loot give")) + "\n")
    append("guide/give_starter_book", "scoreboard players enable @s tm_lineage",
           "execute unless score @s tm.lineage matches 1..8 run dialog show @s trip_monogatari:lineage")
    book = data / "loot_table/item/boss_guide_book.json"
    obj = json.loads(book.read_text())
    components = obj["pools"][0]["entries"][0]["modifier"][0]["components"]
    components["minecraft:item_name"] = {"text": "Sổ tay lữ khách"}
    content = components["minecraft:written_book_content"]
    content["title"] = {"raw": "Sổ tay lữ khách"}
    content["pages"] = [[{"text": page, "font": NS + "notice"}] for page in (
        "Bắt đầu\n\n/trigger tm_dialog\nMở menu.\n\n/trigger tm_class\nChọn nghề.\n\nNhấn L để xem cây nghề.",
        "Phụ kiện\n\nChuột phải túi. Shift + nhấp cổ vật để đeo. Lấy món cũ ra trước khi đổi. Đóng túi để áp dụng.",
        "Linh giới\n\nGặp người vẽ bản đồ. Tìm 3 mảnh ở di tích. Mở cổng, gặp tinh linh và vượt thử thách.",
        "Kỹ năng\n\nGiữ Shift và cuộn để chọn.\nShift+F dùng chiêu.\nF đổi tay.",
        "Săn boss\n\nMở menu, chọn Boss và bàn tế. Đặt lễ vật đúng loại. Sau chiến thắng, chờ 5 phút ở khu vực đó.",
    )]
    write(book, obj)

    cart = fn / "spirit_realm/cartographer/spawn.mcfunction"
    hit = next(x for x in cart.read_text().splitlines() if x.startswith("summon minecraft:interaction"))
    cart.write_text(hit + "\nfunction trip_monogatari:spirit_realm/cartographer/body\n")
    append("spirit_realm/cartographer/body",
           "kill @e[type=item_display,tag=tm.spirit_cartographer_vis,distance=..2]",
           "execute positioned ~ ~2.4 ~ run kill @e[type=text_display,tag=tm.spirit_vis,distance=..0.2]",
           'summon minecraft:villager ~ ~ ~ {Tags:["tm.spirit_vis","tm.cart_body","smithed.entity"],NoAI:1b,Invulnerable:1b,Silent:1b,PersistenceRequired:1b,VillagerData:{type:"minecraft:plains",profession:"minecraft:cartographer",level:3},CustomName:{text:"Người vẽ bản đồ"}}')
    append("spirit_realm/tick_1s", "execute as @e[type=interaction,tag=tm.spirit_cartographer_interact] at @s unless entity @e[type=villager,tag=tm.cart_body,distance=..1] run function trip_monogatari:spirit_realm/cartographer/body")

    # Mirror purchased nodes into a read-only advancement tree. Tags remain authoritative.
    root = data / "advancement/profession"
    def node(key, parent, title, desc, icon):
        display = dict(icon={"id": "minecraft:" + icon}, title={"text": title}, description={"text": desc},
                       show_toast=False, announce_to_chat=False)
        obj = {"display": display, "criteria": {"earned": {"trigger": "minecraft:impossible"}}}
        if parent:
            obj["parent"] = NS + "profession/" + parent
        else:
            display["background"] = "minecraft:block/deepslate_tiles"
        write(root / (key + ".json"), obj)

    node("root", None, "Chức nghiệp", "Mở /trigger tm_class để học.", "book")
    mapping = dict(re.findall(r'matches (\d+) run function trip_monogatari:classes/nodes/(\w+)', (fn / "classes/handle_trigger.mcfunction").read_text()))
    sync = ["advancement grant @s only trip_monogatari:profession/root"]
    for i, (job, icon) in enumerate(zip(("warrior", "mage", "ranger", "paladin", "assassin"),
                                       ("iron_sword", "amethyst_shard", "bow", "shield", "flint")), 1):
        path = dialogs / f"class_{job}.json"
        name = json.loads(path.read_text())["title"]["text"].split(":")[-1].strip()
        menu = edit("class_" + job, name, "Mỗi cột là một nhánh. Rê chuột xem hiệu ứng. Bậc 4 chỉ chọn một.")
        node(job, "root", name, "Chọn nghề để bắt đầu.", icon)
        grant = "advancement grant @s only trip_monogatari:profession/" + job
        sync.append(f"execute if score @s tm.class_id matches {i} run " + grant)
        append("classes/select_" + job, grant)
        for action, label in zip(menu["actions"][-3:], ("Điểm đã dùng", "Tẩy điểm", "Về chọn nghề")):
            action["label"]["text"] = label
        for action in menu["actions"]:
            key = mapping.get(action["action"].get("command", "").split()[-1])
            if not key:
                continue
            tier = int(key[-1])
            label = action["label"]["text"]
            desc = action["tooltip"]["text"]
            node(key, job if tier == 1 else key[:-1]+str(tier-1), label, desc, icon)
            action["tooltip"]["text"] = label + "\n" + desc
            action["label"]["text"] = label.split(" (")[0].replace(f"[T{tier}·", "[")
            grant = "advancement grant @s only trip_monogatari:profession/" + key
            sync.append(f"execute if entity @s[tag=tm.cn.{key}] run " + grant)
            append("classes/nodes/" + key, grant)
        write(path, menu)
    append("classes/respec", "advancement revoke @s from trip_monogatari:profession/root",
           "advancement grant @s only trip_monogatari:profession/root")
    append("classes/sync_tree", *sync, "tag @s add tm.tree_synced")
    append("classes/tick_1s", "execute as @a[tag=!tm.tree_synced] run function trip_monogatari:classes/sync_tree")

    # Keep custom glyphs and button hit areas intact. Shrink literal prose only.
    for path in dialogs.glob("*.json"):
        dialog = json.loads(path.read_text())
        for part in dialog.get("body", []):
            if not isinstance(part, dict):
                continue
            text = part.get("contents")
            if isinstance(text, dict) and "text" in text:
                text.setdefault("font", NS + "notice")
        for action in dialog.get("actions", []):
            label = action.get("label")
            if isinstance(label, dict) and "text" in label:
                label.setdefault("font", NS + "notice")
                # Gray text blends into the vanilla button background.
                if label.get("color") == "gray":
                    label["color"] = "white"
        write(path, dialog)
