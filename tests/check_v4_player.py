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
    assert "tm.sa_cd 6000" in fn("dp_boss/v4/arena/cleanup")
    claims = [p for p in dp.namelist() if p.startswith(base + "function/structure_boss/claim_")]
    assert len(claims) == 14
    assert all("tm.boss_uid = #uid" in dp.read(p).decode() for p in claims)
print("OK: 8 lineages, 5 pages, 60 skill nodes, 14 claims, watchdogs and cooldown")
