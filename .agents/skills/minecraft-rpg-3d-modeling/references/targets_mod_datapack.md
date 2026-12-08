# Delivery targets: Datapack, Mod, Plugin

Items marked (verify) depend on the exact Minecraft/loader version - check current docs before promising they work.

## Which target?

| | Datapack (+ resource pack) | Mod (Fabric/Forge/NeoForge) | Plugin (Paper) |
|---|---|---|---|
| Model tech | Animated Java rig (or hand-made `item_display` models) | GeckoLib: `geo.json` + `animation.json` | BetterModel / ModelEngine read `.bbmodel` |
| Real entity? | No - display entities follow a base entity (usually an invisible mob/marker) | Yes - custom entity + renderer | Base entity + display entities |
| Animation | Baked to function/keyframes; no Molang | Full GeckoLib (Molang, easing, triggers) | Engine runtime |
| Rotation rule | **Strict** Java item rule (1 axis, 22.5 deg steps, +-45, coords -16..32) | Free rotation allowed | Same strict rule as Java items |
| Best for | Vanilla-server custom bosses, no mods | Full-control mobs with AI/renderer | Servers with MythicMobs/Oraxen |

Design for the strictest target (display) unless the user says "mod only"; then free rotation can be used but keep the MC budget.

## Datapack / Animated Java
1. Build `.bbmodel` under the budget; keep one bone per animated part; names lowercase_with_underscores.
2. Export textures to `assets/<namespace>/textures/...`; emissive: use a separate fullbright layer if the pack supports it (verify) or keep glow pixels bright and saturated.
3. Animated Java compiles the rig into a datapack + resource pack; the resource pack needs a valid `pack_format` for the target version (verify). Entity count per instance = number of bones with cubes -> keep boss <= ~35 bones.
4. Hit detection: a base mob (e.g. invisible `minecraft:interaction` or a mob with the right hitbox) drives the rig; `b_/ob_` tags are plugin-only concepts.

## Mod / GeckoLib
1. Export `geo.json` (Bedrock geometry, X mirrored) + `animation.json` + texture (+ `_glowmask` for glowing layers, name depends on renderer layer you register) (verify).
2. Files: `assets/<modid>/geo/<mob>.geo.json`, `animations/<mob>.animation.json`, `textures/entity/<mob>.png`.
3. Register entity type, attributes, renderer with the loader. Use bone names `head`, `body` for head-look; GeckoLib's model class reads them.
4. `export_targets.py --to geo` is a fallback: X is mirrored (`origin.x = -to.x`, pivot.x negated, rot x/y negated). Always re-import into Blockbench and compare with the source.

## Plugin (BetterModel / ModelEngine)
See `engine_tags_and_export.md` for bone tags. Same strict rotation rule as datapack.

## Converting an existing mod model (geo.json -> .bbmodel)
Allowed for study/reference. **Check the mod's license before redistributing converted assets** (many are "all rights reserved" or non-commercial). When in doubt, rebuild the look from scratch with the pipeline instead of shipping extracted geometry or textures.

## Java item JSON (weapons, held items)
`export_targets.py --to java-item` converts per-face UVs to the 0-16 range, converts element rotations, and errors on multi-axis rotation. Replace the `REPLACE:` texture placeholders. Add `display` transforms from `weapon_modeling_majestica.md`.
