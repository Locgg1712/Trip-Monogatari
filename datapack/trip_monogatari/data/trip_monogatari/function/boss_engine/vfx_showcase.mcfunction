# Phase 5 Boss VFX Showcase helper (macro: boss) — previews Phase 2, Cast Signature & Phase 3 immediately
$title @a[distance=..64] actionbar [{"text":"✦ [VFX Showcase] ","color":"gold","bold":true},{"text":"$(boss)","color":"aqua","bold":true},{"text":" — Phase 2 · Cast · Phase 3","color":"gray"}]
$title @a[distance=..64] title {"text":"✦ VFX: $(boss)","color":"gold","bold":true}
$title @a[distance=..64] subtitle {"text":"Phase 2 Shockwave · Cast Arc · Phase 3 Enrage","color":"aqua"}
playsound minecraft:entity.wither.spawn master @a[distance=..64] ~ ~ ~ 0.65 1.35
$function trip_monogatari:vfx/$(boss)/phase_2
$function trip_monogatari:vfx/$(boss)/cast_signature
$function trip_monogatari:vfx/$(boss)/phase_3
