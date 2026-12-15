# Phase 5 PHASE_ENGINE — One-shot transition token + encounter state sync + unique Boss Phase VFX
$execute unless entity @s[tag=tm.p$(phase)_done] run function trip_monogatari:boss_engine/phase_commit {boss:"$(boss)",phase:$(phase)}
