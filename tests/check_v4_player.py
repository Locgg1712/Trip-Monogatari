"""Regression checks against the actual files shipped to Paper."""
import json
from pathlib import Path
from zipfile import ZipFile

out = Path(__file__).resolve().parents[1] / "out/boss_v4"
base = "data/trip_monogatari/"
with ZipFile(out / "boss_v4_unified.zip") as rp, ZipFile(out / "zzzz_trip_monogatari_26_3.zip") as dp:
    assert "assets/trip_monogatari/font/notice.json" in rp.namelist()

    def read(path):
        return dp.read(base + path).decode()

    def fn(path):
        return read("function/" + path + ".mcfunction")

    for path in dp.namelist():
        if path.startswith(base + "dialog/") and path.endswith(".json"):
            for button in json.loads(dp.read(path)).get("actions", []):
                label = button.get("label")
                if isinstance(label, dict) and label.get("text"):
                    assert label.get("color") != "gray", (path, label)
    skills = json.loads(read("dialog/element_skill_config.json"))
    colors = {b["action"].get("command"): b["label"].get("color") for b in skills["actions"]}
    for mode in (31, 50):
        assert colors[f"trigger tm_skill_cfg set {mode}"] == "white"

    landing = fn("spirit_realm/gate/enter_realm")
    assert "positioned over world_surface" in landing
    assert all(line.endswith(" keep") for line in landing.splitlines() if "run fill " in line)
    home = fn("spirit_realm/gate/return_overworld")
    assert home.startswith("execute unless dimension trip_monogatari:spirit_realm run return ")
    assert "run function trip_monogatari:spirit_realm/gate/return_macro" in home

    cart = fn("spirit_realm/cartographer/on_interact")
    grants = [line for line in cart.splitlines() if "run loot give" in line]
    assert len(grants) == 1
    for slot in ("container.*", "weapon.offhand"):
        assert f"unless items entity @s {slot} minecraft:carrot_on_a_stick" in grants[0]
    assert grants[0].count('"trip_monogatari:item":"torn_spirit_map"') == 2
    assert "để trống một ô" in cart
    assert "dialog show @s trip_monogatari:spirit_journal" in cart

    pouch = json.loads(read("loot_table/item/curios_pouch.json"))["pools"][0]["entries"][0]
    starter = pouch["modifier"][0]["components"]
    crafted = json.loads(read("recipe/curios_pouch.json"))["result"]["components"]
    for key in ("minecraft:lore", "minecraft:custom_data", "minecraft:item_model"):
        assert starter[key] == crafted[key], key
    assert any("Shift" in line["text"] for line in starter["minecraft:lore"])

    water = fn("ability/validation/water_source_nearby")
    for x in range(-6, 7):
        for z in range(-6, 7):
            if x*x + z*z <= 36:
                for y in range(-2, 2):
                    assert f"if block ~{x} ~{y} ~{z} #trip_monogatari:water_sources run return run" in water
    for skill, steps in (("water/tidal_push", 6), ("air/repelling_gust", 7), ("air/air_shield_tick", 3)):
        push = next(line for line in fn("ability/" + skill).splitlines() if "run tp @s" in line)
        assert "rotated ~ 0" in push
        for i in range(1, steps + 1):
            for height in (0, 1):
                assert f"if block ^ ^{height} ^-{i * 0.4:.1f} #trip_monogatari:bending_replaceable" in push

    for element in ("fire", "water", "air", "earth"):
        finish = fn("spirit_realm/ritual/finish_" + element)
        assert "Giữ Shift" in finish and "bấm F" in finish and "Shift hai lần" not in finish

    menu = read("dialog/main.json")
    assert "9 Nguyên Tố" not in menu and "Bốn nguyên tố" in menu
    assert len(json.loads(read("dialog/lineage.json"))["actions"]) == 8
    assert "dialog show @s trip_monogatari:lineage" in fn("guide/give_starter_book")
    book = json.loads(read("loot_table/item/boss_guide_book.json"))
    components = book["pools"][0]["entries"][0]["modifier"][0]["components"]
    pages = components["minecraft:written_book_content"]["pages"]
    assert len(pages) == 5
    assert all(len(page[0]["text"]) < 150 and page[0]["font"] == "trip_monogatari:notice" for page in pages)
    nodes = [p for p in dp.namelist() if p.startswith(base + "function/classes/nodes/")]
    assert len(nodes) == 60
    for path in nodes:
        key = Path(path).stem
        assert f"advancement grant @s only trip_monogatari:profession/{key}" in dp.read(path).decode()
        parent = json.loads(read(f"advancement/profession/{key}.json"))["parent"].split(":")[1]
        assert base + "advancement/" + parent + ".json" in dp.namelist()
    for key in ("sync_anchor", "watchdog_part"):
        assert "tm.clock matches 10.." in fn("dp_boss/" + key)
    death = fn("dp_boss/handle_anchor_death")
    cooldown = "execute unless entity @s[tag=tm.dp_despawning] run function trip_monogatari:dp_boss/v4/arena/start_cooldown"
    assert cooldown in death.splitlines()
    assert death.index(cooldown) < death.index("return run function trip_monogatari:dp_boss/v4/fall")
    start = fn("dp_boss/v4/arena/start_cooldown")
    assert "if score @s tm.boss_uid = #defeated tm.boss_uid run scoreboard players set @s tm.sa_cd 6000" in start
    claims = [p for p in dp.namelist() if p.startswith(base + "function/structure_boss/claim_")]
    assert len(claims) == 14
    assert all("tm.boss_uid = #uid" in dp.read(p).decode() for p in claims)
print("OK: 8 lineages, 5 pages, 60 skill nodes, 14 claims, watchdogs and cooldown")

# New bindings work with a full inventory. Keep old gem recognition for existing saves.
java = out.parents[1] / "plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core"
for source in ("spirit/SpiritProfileManager.java", "spirit/SpiritSoulListener.java", "command/TripCommand.java"):
    code = (java / source).read_text(encoding="utf-8")
    for legacy in ("item/bending/", "grantBendingSkillGems(", "recoverMissingBendingSkillGems(", "missingGems("):
        assert legacy not in code, (source, legacy)
with ZipFile(out / "zzzz_trip_monogatari_26_3.zip") as dp:
    config = json.loads(read("dialog/element_skill_config.json"))
    commands = {button["action"].get("command") for button in config["actions"]}
    assert {f"trigger tm_skill_cfg set {slot}" for slot in (11, 12, 13)} <= commands
print("OK: HUD commands for all three slots, no automatic skill items or gem capacity gate")

with ZipFile(out / "zzzz_trip_monogatari_26_3.zip") as dp:
    scale = fn("boss_system/scaling/update_one")
    apply = fn("boss_system/scaling/apply_macro")
    assert "#old_max tm.misc run attribute @s minecraft:max_health get 1" in scale
    assert "data get entity @s Health 10000" in scale
    assert apply.index("base set $(max)") < apply.index("minecraft:max_health get 1") < apply.index("Health float 0.0001")
