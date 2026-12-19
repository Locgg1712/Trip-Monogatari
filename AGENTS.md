# AGENTS.md — Trip Monogatari Repository Rules & Mandatory Loading Policy

> Đồng bộ với [`.AGENT.md`](.AGENT.md) và [`.ai/DATAPACK_FIRST_ARCHITECTURE.md`](.ai/DATAPACK_FIRST_ARCHITECTURE.md).

## 1. Mandatory Document Loading Order
Before every development task, read:
1. `AGENTS.md` (and `.AGENT.md`)
2. `STATUS.md` — Single Source of Truth for locked gameplay numbers and states
3. `.ai/DATAPACK_FIRST_ARCHITECTURE.md` — Datapack-First architectural law
4. `.ai/PLUGIN_EXCEPTION_REGISTER.md` — Approved & under-validation plugin exceptions
5. `.ai/CONTEXT_MAP.md` — Scoped task-to-file routing map (and `.ai/SESSION_HANDOFF.md` when starting a new session)

## 1.1 Lazy Context Loading Policy
- Route every task through [`.ai/CONTEXT_MAP.md`](.ai/CONTEXT_MAP.md) and open ONLY the 1–3 builder scripts/source files for that subsystem.
- Prefer editing `tools/build_*.py` generators instead of reading generated JSON/mcfunction folders.
- Do **NOT** scan `mod-source/`, `dist/`, `out/`, `server-resourcepack tham khao/`, `wiki/data.js`, `resourcepack/trip_monogatari/models/boss/`, or entire `dp_boss/`/`spirit_realm/` folders unless explicitly requested or debugging one specific file.

## 2. Architecture Enforcement (Locked by User)
- **Datapack-First:** Minecraft 26.3 Datapack + Unified Zero-Shader Resource Pack is the mandatory default implementation layer for ALL gameplay, progression, crafting, equipment, character systems, items, loot, scaling, and boss mechanics that Vanilla 26.3 can stably express.
- **Plugin-Only-When-Necessary:** Java plugin code (`TripMonogatariCore`) is allowed ONLY for proven technical limitations of Vanilla 26.3 Datapacks, split to the smallest possible responsibility, and registered in `.ai/PLUGIN_EXCEPTION_REGISTER.md`.
- **No Convenience Exceptions:** "Easier in Java", "Chest GUI looks nicer", or "already written" are NOT valid reasons to keep plugin logic. UX changes (e.g., World-Space Altar, native MC 26.3 `dialog`, right-click focus items) are explicitly approved to maximize Datapack ownership.
- **External Plugins Out of Scope:** `GravesX` is explicitly kept as an external plugin (`NOT_IN_MIGRATION_SCOPE`) — do NOT reimplement graves in Datapack. Infrastructure plugins (`EssentialsX`, `Chunky`, `Multiverse-Core`, `SkinsRestorer`, `PlaceholderAPI`, `VaultUnlocked`) and chat showcase (`PacketEvents`, `InteractiveChat`) are operational infrastructure (`NOT_IN_MIGRATION_SCOPE`).
- **Pure Datapack Boss Engine (User-Locked):** `BetterModel 3.8`, `MythicMobs 5.14`, and `Oraxen` have been **permanently removed** by explicit user decision. All 22 Boss 3D rigs (`345` part models `item_display` + `32` `interaction` hitboxes) run 100% in Datapack (`dp_boss/*` + minimal `BossHitboxBridgeListener`). Do NOT re-add those plugins or configs.
- **No Duplicate Execution:** Never run both Datapack and Java plugin executing the same gameplay mechanic simultaneously in production/default config. Old Java listeners stay preserved in source (for rollback) but disabled via `config.yml` once replaced by Datapack.
- **Stellarity & External Pack Isolation:** Never overwrite `stellarity:*` or third-party Modrinth 26.3 datapack namespaces or loot tables.

## 3. Honest Status & Verification Policy
- Official statuses: `PROPOSED` · `APPROVED` · `IMPLEMENTING` · `IMPLEMENTED` · `TESTING` · `TESTED` · `REJECTED` · `SUPERSEDED`.
- **`IMPLEMENTED` != `TESTED`:** Passing `tests/validate.py`, `dp_lint.py --target 26.3`, and JUnit 5 tests proves `IMPLEMENTED`. Only mark `TESTED` after live runtime execution on Paper 26.3 (Java 25 LTS) with Vanilla Client 26.3.
- Always run `python tests/validate.py` after any Datapack/RP/MythicMobs edit and report all unverified assumptions and remaining live-test items honestly.
