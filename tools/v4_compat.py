"""Adapt inherited core entries only in the isolated Boss V4 build."""

import json

from build_shogun_trial import write


def upgrade_registry_entries(data):
    """Normalize legacy entries in the temporary V4 copy only.

    In 26.3 item_used_on_block takes one loot predicate, and random number
    providers need a type. Keep the original tool check and inclusive bounds.
    """
    for element in ("fire", "earth", "air", "water"):
        path = data / f"advancement/event/bending_use_{element}.json"
        entry = json.loads(path.read_bytes())
        conditions = entry["criteria"]["use_block"]["conditions"]
        location = conditions["location"]
        if isinstance(location, list):
            (conditions["location"],) = location
            write(path, [json.dumps(entry, ensure_ascii=False, indent=2)])

    tables = data / "loot_table"
    for pattern in (
        "entities/mod_wave2/*.json",
        "mod_wave2/abyssal_salvage.json",
        "fishing_v2/crate_*_rewards.json",
    ):
        for path in tables.glob(pattern):
            table = json.loads(path.read_bytes())
            changed = False
            for pool in table["pools"]:
                for entry in pool["entries"]:
                    for modifier in entry.get("modifier", []):
                        for key in ("count", "levels"):
                            value = modifier.get(key)
                            if isinstance(value, dict) and value.keys() == {"min", "max"}:
                                value["type"] = "minecraft:uniform"
                                changed = True
            if changed:
                write(path, [json.dumps(table, ensure_ascii=False, indent=2)])

    # The HUD dispatches the catalyst as a carrot on a stick (not the old
    # migration builder's warped fungus). The unified RP already has its icon.
    focus = tables / "item/element_focus.json"
    if not focus.exists():
        components = {
            "minecraft:item_name": {"text": "Ấn Thức Tỉnh Nguyên Tố", "color": "#38BDF8", "bold": True},
            "minecraft:item_model": "trip_monogatari:element_focus",
            "minecraft:custom_data": {
                "trip_monogatari:item": "element_focus",
                "trip_monogatari:is_element_focus": True,
            },
        }
        entry = {
            "type": "minecraft:item",
            "name": "minecraft:carrot_on_a_stick",
            "modifier": [{"type": "minecraft:set_components", "components": components}],
        }
        write(
            focus, [json.dumps({"pools": [{"rolls": 1, "entries": [entry]}]}, ensure_ascii=False, indent=2)]
        )

    def patch(key, before, after):
        path = data / f"function/{key}.mcfunction"
        source = path.read_text(encoding="utf8")
        if before in source:
            path.write_text(source.replace(before, after), encoding="utf8")

    patch(
        "boss_engine/vfx_showcase",
        "$title @a[distance=..64] subtitle ",
        "title @a[distance=..64] subtitle ",
    )
    patch(
        "mod_wave1/hit_lightning", "particle minecraft:flash ", "particle minecraft:flash{color:-1} "
    )
    # The day timeline gives ticks within the day. Its repetition counts full days.
    patch("celestial/check_natural_moon", "run time query day\n", "run time query day repetition\n")
    for key in ("celestial/check_natural_moon", "fishing_v2/on_catch"):
        patch(key, "run time query daytime", "run time query day")
