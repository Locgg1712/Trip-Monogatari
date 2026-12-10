#!/usr/bin/env python3
"""
Production Boss Skill Suite complying 100% with `TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md`:
  - Strict 5-stage pipeline on EVERY skill: CAST -> TELEGRAPH -> EXECUTION -> IMPACT -> CLEANUP
  - Exact Telegraph timing: 16 ticks (0.8s) normal skills | 28 ticks (1.4s) Ultimate (<45% HP)
  - Exact Hitbox geometry:
      * Line / Beam / Thrust / Charge / Trident -> locked-vector `projectile` (sb=true LOS, sidestep = 0 DMG!)
      * Front Arc / Cone -> `@PlayersInCone{a=ANGLE;r=RANGE}` (dodge behind/outside = 0 DMG!)
      * Target-Locked Ground AoE -> `@TargetLocation` sub-skill locking `@Origin` -> `@PlayersNearOrigin{r=RANGE}`
      * Boss-Centered AoE / Ring -> high-contrast ground border ring (`y=0.2`) matching exact spec radius
  - Exact 3D Display Entity VFX (`trip_monogatari:boss_vfx/*`) with guaranteed auto-cleanup (<=42 ticks)
  - Exact Spec Damage caps (zero hidden multi-hit stacking beyond spec totals!)
  - Exact Phase 2 (<65% HP: end_rod r=6, KB r=7, Resistance IV 2.5s) &
    Phase 3 (<35% HP: Wither roar, soul_fire_flame r=8, KB r=8, Speed II + Strength I 30s)
  - Zero real block destruction (no real fire/lava/crater setblocks!)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
SKILLS_DIR = ROOT / "plugin-config" / "MythicMobs" / "Skills"
BM_DIR = ROOT / "plugin-config" / "BetterModel" / "models"


def load_bm_anims() -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for p in BM_DIR.glob("*.bbmodel"):
        d = json.loads(p.read_text(encoding="utf-8"))
        out[p.stem] = {a.get("name", "") for a in d.get("animations", [])}
    return out


def sanitize_yaml_messages(yml: str) -> str:
    def repl(m: re.Match) -> str:
        return 'm="' + m.group(1).replace(": ", " — ") + '"'
    return re.sub(r'm="([^"]+)"', repl, yml)


def phase_skills_yaml(
    key: str,
    mid: str,
    color_hex: str,
    p2_sound: str,
    p2_cry: str,
    p3_cry: str,
) -> str:
    """Exact Section 1.4 Phase 2 (<65% HP) & Phase 3 (<35% HP) specification."""
    return f"""
TripPhase2Shift_{key}:
  Cooldown: 9999
  Skills:
    - state{{mid={mid};s=phase_enrage;li=2;lo=4}} @Self
    - sound{{s={p2_sound};v=1.8;p=0.85}} @Self
    - effect:particlering{{p=end_rod;r=6;points=48;y=0.35}} @Self
    - effect:particlesphere{{p=dust;color={color_hex};size=1.7;r=3.6;a=40;y=1.6}} @Self
    - throw{{v=0.85;vy=0.4}} @PlayersInRadius{{r=7}}
    - potion{{t=RESISTANCE;d=50;l=3}} @Self
    - message{{m="{p2_cry}"}} @PlayersInRadius{{r=48}}

TripPhase3Enrage_{key}:
  Cooldown: 9999
  Skills:
    - state{{mid={mid};s=phase_enrage;li=2;lo=4}} @Self
    - sound{{s=entity.wither.spawn;v=1.7;p=0.95}} @Self
    - effect:particlering{{p=soul_fire_flame;r=8;points=64;y=0.35}} @Self
    - effect:particlesphere{{p=dust;color={color_hex};size=1.9;r=4.2;a=48;y=1.8}} @Self
    - throw{{v=1.0;vy=0.45}} @PlayersInRadius{{r=8}}
    - potion{{t=SPEED;d=600;l=1}} @Self
    - potion{{t=STRENGTH;d=600;l=0}} @Self
    - message{{m="{p3_cry}"}} @PlayersInRadius{{r=56}}
""".lstrip("\n")


COMMON_YML = """# Common cinematic death announcement & Coven 3-Sister triangle summoning
TripBossDeathAnnounce:
  Skills:
    - sound{s=ui.toast.challenge_complete;v=1.3;p=1.0} @PlayersInRadius{r=48}
    - effect:particlesphere{p=dust;color=#FDE047;size=1.6;r=3.5;a=40;y=1.5} @Self
    - effect:particles{p=totem_of_undying;a=60;hs=2.0;vs=2.0;s=0.2;y=1.4} @Self
    - message{m="&6&l✦ [TRIP BOSS] &eMột Boss 3D huyền thoại vừa bị hạ gục! Chiến Lợi Phẩm & Ấn Ký Rèn đang rơi xuống..."} @PlayersInRadius{r=56}

# 3.1 Gọi Tam Tỷ (WitchSummonSisters) — 3-layer rune circle + 3 distinct columns + triangle formation (0 DMG)
WitchSummonSisters:
  Cooldown: 9999
  Skills:
    - state{mid=trip_witch_kaidaia;s=spawn;li=2;lo=4} @Self
    - sound{s=entity.evoker.prepare_summon;v=1.6;p=0.85} @Self
    - effect:particlering{p=dust;color=#C084FC;size=1.7;r=3.5;points=36;y=0.2} @Self
    - effect:particlering{p=dust;color=#EF4444;size=1.5;r=2.5;points=28;y=0.4} @Self
    - effect:particlering{p=dust;color=#22D3EE;size=1.5;r=1.5;points=20;y=0.6} @Self
    - delay 12
    - summon{type=TRIP_BOSS_WITCH_MALIFICAIA;amount=1;radius=3} @Self
    - summon{type=TRIP_BOSS_WITCH_SYLVANAIA;amount=1;radius=3} @Self
    - sound{s=entity.witch.celebrate;v=1.6;p=0.82} @Self
    - effect:particles{p=witch;a=36;hs=2.8;vs=1.8;s=0.08;y=1.2} @Self
    - message{m="&5&l✦ [TAM TỶ PHÙ THỦY] &dKaidaia (Trưởng Tỷ)&7, &cMalificaia (Lọ Độc Nguyền) &7& &bSylvanaia (Nghi Lễ Hắc Ám) &7đã lập trận tam giác!"} @PlayersInRadius{r=48}
"""


# ---------------------------------------------------------------------------
# GROUP 4A — Redstone Golem, Mega Knight, Shogun, Royal Guard, The Immortal
# ---------------------------------------------------------------------------
SKILLS_4A_YML = (
    """# Group 4A — 5-Stage Spec-Compliant Boss Skills (Redstone Golem, Mega Knight, Shogun, Royal Guard, The Immortal)

# ==================== 8. REDSTONE GOLEM (Raid T2) ====================
# 8.1 RedstoneSlam: 8s | 6b | 16 DMG | 0.8s (16t)
RedstoneSlam:
  Cooldown: 7
  Conditions:
    - targetwithin{10}
  Skills:
    - state{mid=trip_redstone_golem;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&c&l☢ REDSTONE GOLEM — &eĐập Đất Lõi Redstone! &7(Né khỏi vòng đỏ 6b!)"} @PlayersInRadius{r=32}
    - sound{s=block.beacon.power_select;v=1.5;p=0.65} @Self
    - effect:particlering{p=dust;color=#FF2A2A;size=1.8;r=6;points=44;y=0.2} @Self
    - effect:particlering{p=dust;color=#FF8800;size=1.5;r=3;points=24;y=0.25} @Self
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.6;r=6;points=44;y=0.25} @Self
    - delay 8
    - sound{s=entity.generic.explode;v=1.7;p=0.8} @Self
    - effect:particles{p=lava;a=28;hs=3.2;vs=0.8;s=0.1;y=0.4} @Self
    - effect:particlering{p=flame;r=6;points=48;y=0.35} @Self
    - damage{a=16} @PlayersInRadius{r=6}
    - throw{v=0.8;vy=0.4} @PlayersInRadius{r=6}

# 8.2 RedstoneMineField: 13s | 9b | 18 DMG | 0.8s (16t) + 6x 3D Pulsing Redstone Mines
RedstoneMineField:
  Cooldown: 12
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_redstone_golem;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&c&l☢ REDSTONE GOLEM — &6Bãi Mìn Redstone! &7(Lách qua khe hở giữa 6 mìn!)"} @PlayersInRadius{r=36}
    - sound{s=block.piston.extend;v=1.6;p=0.7} @Self
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/redstone_mines"} @Self
    - effect:particlering{p=dust;color=#FF3B30;size=1.7;r=6;points=36;y=0.2} @Self
    - effect:particlering{p=dust;color=#FF8800;size=1.6;r=9;points=54;y=0.2} @Self
    - delay 8
    - sound{s=block.lever.click;v=1.6;p=1.4} @Self
    - effect:particlering{p=dust;color=#FFFFFF;size=1.6;r=6;points=36;y=0.25} @Self
    - delay 8
    - sound{s=entity.generic.explode;v=1.8;p=0.9} @Self
    - effect:particlering{p=flame;r=6;points=42;y=0.4} @Self
    - effect:particles{p=explosion;a=6;hs=4.5;vs=0.6;s=0.05;y=0.4} @Self
    - damage{a=18} @PlayersInRadius{r=9}
    - throw{v=0.75;vy=0.4} @PlayersInRadius{r=9}

# 8.3 RedstoneOverload (Ultimate <45% HP): 26s | 12b | 26 DMG (single hit!) | 1.4s (28t)
RedstoneOverload:
  Cooldown: 24
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_redstone_golem;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&4&l☢ REDSTONE GOLEM — &cQUÁ TẢI LÕI LÒ! &7(Thoát khỏi vòng 12b trong 1.4s!)"} @PlayersInRadius{r=42}
    - sound{s=entity.warden.sonic_charge;v=1.7;p=0.75} @Self
    - effect:particlesphere{p=dust;color=#FF2200;size=1.9;r=3.0;a=40;y=2.0} @Self
    - effect:particlering{p=dust;color=#FF2222;size=1.8;r=12;points=72;y=0.2} @Self
    - delay 14
    - sound{s=block.beacon.power_select;v=1.7;p=1.2} @Self
    - effect:particlesphere{p=dust;color=#FFAA44;size=2.0;r=3.6;a=44;y=2.0} @Self
    - effect:particlering{p=dust;color=#FFFFFF;size=1.9;r=12;points=72;y=0.25} @Self
    - delay 14
    - sound{s=entity.generic.explode;v=2.0;p=0.6} @Self
    - effect:particles{p=explosion_emitter;a=2;hs=2.5;vs=1.0;s=0.05;y=1.0} @Self
    - effect:particlering{p=flame;r=6;points=40;y=0.5} @Self
    - effect:particlering{p=dust;color=#FF5500;size=2.0;r=12;points=72;y=0.5} @Self
    - damage{a=26} @PlayersInRadius{r=12}
    - throw{v=1.15;vy=0.55} @PlayersInRadius{r=12}

# ==================== 7. MEGA KNIGHT (Raid T2) ====================
# 7.1 MegaLeapSlam: 8.5s | 6b target-locked landing circle | 18 DMG | 0.8s (16t)
MegaLeapSlam:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_mega_knight;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&6&l⚔ MEGA KNIGHT — &eNhảy Đập Chùy! &7(Né khỏi vòng đáp 6b!)"} @PlayersInRadius{r=36}
    - sound{s=entity.ravager.roar;v=1.5;p=0.8} @Self
    - skill{s=MegaLeapSlam_Locked} @TargetLocation

MegaLeapSlam_Locked:
  Skills:
    - effect:particlering{p=dust;color=#F59E0B;size=1.8;r=6;points=44;y=0.2} @Origin
    - effect:particleline{p=dust;color=#FBBF24;size=1.3;db=0.6;fromOrigin=true;yOffset=1.5} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.7;r=6;points=44;y=0.25} @Origin
    - delay 8
    - leap{v=250} @Origin
    - sound{s=entity.generic.explode;v=1.7;p=0.75} @Origin
    - effect:particlering{p=dust;color=#D97706;size=2.0;r=6;points=48;y=0.35} @Origin
    - effect:particles{p=campfire_cosy_smoke;a=24;hs=3.2;vs=0.5;s=0.06;y=0.3} @Origin
    - damage{a=18} @PlayersNearOrigin{r=6}
    - throw{v=0.85;vy=0.45} @PlayersNearOrigin{r=6}

# 7.2 MegaIronCharge: 12s | 5b locked corridor | 16 DMG | 0.8s (16t)
MegaIronCharge:
  Cooldown: 11
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_mega_knight;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&6&l⚔ MEGA KNIGHT — &eXung Phong Thiết Giáp! &7(Né ngang hành lang lao!)"} @PlayersInRadius{r=34}
    - sound{s=block.anvil.place;v=1.5;p=0.75} @Self
    - skill{s=MegaIronCharge_Locked} @TargetLocation

MegaIronCharge_Locked:
  Skills:
    - effect:particleline{p=dust;color=#F59E0B;size=1.8;db=0.45;fromOrigin=true;yOffset=0.4} @Origin
    - delay 16
    - lunge{v=1.7;vy=0.18} @Origin
    - sound{s=entity.ravager.attack;v=1.7;p=0.85} @Self
    - projectile{v=22;i=1;hR=1.6;vR=1.8;mr=6;sb=true;hnp=true;syo=1.1;tyo=1.0;sE=false;onTick=VfxLineAmber;onHit=MegaIronCharge_Hit} @Origin

MegaIronCharge_Hit:
  Skills:
    - damage{a=16} @Target
    - throw{v=0.95;vy=0.35} @Target

# 7.3 MegaQuakeCombo (Ultimate <45% HP): 24s | 10b | 24 DMG TOTAL (6 + 6 + 12) | 1.4s (28t)
MegaQuakeCombo:
  Cooldown: 22
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_mega_knight;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&e&l⚔ MEGA KNIGHT — &cLIÊN HOÀN ĐỊA CHẤN! &7(3 nhịp: 5b → 8b → 10b!)"} @PlayersInRadius{r=40}
    - sound{s=entity.ravager.roar;v=1.8;p=0.65} @Self
    - effect:particlering{p=dust;color=#F59E0B;size=1.8;r=10;points=64;y=0.2} @Self
    - effect:particlering{p=dust;color=#FDE047;size=1.5;r=5;points=36;y=0.25} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=10;points=64;y=0.25} @Self
    - delay 14
    # Beat 1 (5b -> 6 DMG)
    - sound{s=entity.generic.explode;v=1.6;p=0.95} @Self
    - effect:particlering{p=dust;color=#F59E0B;size=1.9;r=5;points=40;y=0.35} @Self
    - damage{a=6} @PlayersInRadius{r=5}
    - delay 10
    # Beat 2 (8b -> 6 DMG)
    - sound{s=entity.generic.explode;v=1.7;p=0.8} @Self
    - effect:particlering{p=dust;color=#EA580C;size=2.0;r=8;points=56;y=0.35} @Self
    - damage{a=6} @PlayersInRadius{r=8}
    - delay 10
    # Beat 3 (10b -> 12 DMG; total max = 24 DMG!)
    - sound{s=entity.generic.explode;v=2.0;p=0.65} @Self
    - effect:particlering{p=flame;r=10;points=68;y=0.45} @Self
    - effect:particles{p=campfire_cosy_smoke;a=28;hs=4.5;vs=0.6;s=0.06;y=0.4} @Self
    - damage{a=12} @PlayersInRadius{r=10}
    - throw{v=1.0;vy=0.5} @PlayersInRadius{r=10}

# ==================== 9. SHOGUN — THÁNH KIẾM (Raid T3) ====================
# 9.1 ShogunIaidoDash: 7.5s | 6b locked dash line | 20 DMG | 0.8s (16t)
ShogunIaidoDash:
  Cooldown: 7
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_master_samurai;s=divine_judgment;li=2;lo=3} @Self
    - actionmessage{m="&e&l✦ SHOGUN — &fLướt Cư Hợp! &7(Né vuông góc đường kiếm!)"} @PlayersInRadius{r=36}
    - sound{s=block.amethyst_block.chime;v=1.7;p=1.4} @Self
    - skill{s=ShogunIaidoDash_Locked} @TargetLocation

ShogunIaidoDash_Locked:
  Skills:
    - effect:particleline{p=dust;color=#FDE047;size=1.7;db=0.38;fromOrigin=true;yOffset=1.2} @Origin
    - effect:particleline{p=dust;color=#EF4444;size=1.2;db=0.7;fromOrigin=true;yOffset=0.3} @Origin
    - delay 16
    - lunge{v=2.0;vy=0.12} @Origin
    - sound{s=entity.player.attack.sweep;v=2.0;p=1.35} @Self
    - projectile{v=28;i=1;hR=1.1;vR=1.6;mr=7;sb=true;hnp=true;syo=1.2;tyo=1.0;sE=false;onTick=VfxLineGold;onHit=ShogunIaidoDash_Hit} @Origin

ShogunIaidoDash_Hit:
  Skills:
    - effect:particles{p=sweep_attack;a=4;hs=1.0;vs=0.4;s=0.05;y=1.2} @Target
    - damage{a=20} @Target

# 9.2 ShogunParryCounter: 11s | 5b parry stance + front counter arc | 18 DMG | 0.8s (16t)
ShogunParryCounter:
  Cooldown: 10
  Conditions:
    - targetwithin{10}
  Skills:
    - state{mid=trip_master_samurai;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&e&l✦ SHOGUN — &fPhản Đòn Kiếm Thánh! &7(Đang vào thế thủ — lùi >5b!)"} @PlayersInRadius{r=34}
    - sound{s=item.shield.block;v=1.8;p=1.25} @Self
    - potion{t=RESISTANCE;d=20;l=2} @Self
    - effect:particlering{p=end_rod;r=5;points=40;y=0.3} @Self
    - effect:particlesphere{p=dust;color=#FEF08A;size=1.4;r=2.2;a=28;y=1.3} @Self
    - delay 16
    - sound{s=entity.player.attack.sweep;v=2.0;p=1.1} @Self
    - effect:particles{p=sweep_attack;a=10;hs=2.8;vs=0.6;s=0.05;y=1.2} @Self
    - effect:particlering{p=dust;color=#FACC15;size=1.8;r=5;points=44;y=1.1} @Self
    - damage{a=18} @PlayersInCone{a=140;r=5}
    - throw{v=0.8;vy=0.3} @PlayersInCone{a=140;r=5}

# 9.3 ShogunCrimsonStorm (Ultimate <45% HP): 24s | 11b | 6x 3D FLYING KATANAS along 6 lanes + final slash (12+16=28 DMG!) | 1.4s (28t)
ShogunCrimsonStorm:
  Cooldown: 22
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_master_samurai;s=blade_storm;li=2;lo=4} @Self
    - actionmessage{m="&6&l✦ SHOGUN — &cHUYẾT PHONG BÃO KIẾM! &7(6 thanh kiếm 3D — đứng vào khe an toàn!)"} @PlayersInRadius{r=42}
    - sound{s=block.beacon.activate;v=1.7;p=1.3} @Self
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/shogun_storm_blades"} @Self
    - effect:particlering{p=dust;color=#EF4444;size=1.7;r=11;points=68;y=0.2} @Self
    - effect:particlering{p=end_rod;r=4;points=28;y=1.6} @Self
    - delay 14
    - sound{s=block.amethyst_block.chime;v=1.8;p=1.5} @Self
    - effect:particlering{p=dust;color=#FDE047;size=1.8;r=11;points=68;y=0.25} @Self
    - delay 14
    # Launch 6 readable sword lanes (12 DMG per lane hit, clear safe corridors between them!)
    - sound{s=entity.player.attack.sweep;v=2.0;p=0.9} @Self
    - projectile{v=20;i=1;hR=0.85;vR=1.5;mr=11;sb=true;hnp=true;syo=1.5;tyo=1.1;sE=false;sO=0;onTick=VfxLineCrimson;onHit=ShogunBladeLane_Hit} @Forward{f=11}
    - projectile{v=20;i=1;hR=0.85;vR=1.5;mr=11;sb=true;hnp=true;syo=1.5;tyo=1.1;sE=false;sO=60;onTick=VfxLineCrimson;onHit=ShogunBladeLane_Hit} @Forward{f=11}
    - projectile{v=20;i=1;hR=0.85;vR=1.5;mr=11;sb=true;hnp=true;syo=1.5;tyo=1.1;sE=false;sO=120;onTick=VfxLineCrimson;onHit=ShogunBladeLane_Hit} @Forward{f=11}
    - projectile{v=20;i=1;hR=0.85;vR=1.5;mr=11;sb=true;hnp=true;syo=1.5;tyo=1.1;sE=false;sO=180;onTick=VfxLineCrimson;onHit=ShogunBladeLane_Hit} @Forward{f=11}
    - projectile{v=20;i=1;hR=0.85;vR=1.5;mr=11;sb=true;hnp=true;syo=1.5;tyo=1.1;sE=false;sO=240;onTick=VfxLineCrimson;onHit=ShogunBladeLane_Hit} @Forward{f=11}
    - projectile{v=20;i=1;hR=0.85;vR=1.5;mr=11;sb=true;hnp=true;syo=1.5;tyo=1.1;sE=false;sO=300;onTick=VfxLineCrimson;onHit=ShogunBladeLane_Hit} @Forward{f=11}
    - delay 12
    # Final center cross slash (16 DMG -> max total 12 + 16 = 28 DMG!)
    - sound{s=entity.trident.thunder;v=1.6;p=1.25} @Self
    - effect:particles{p=sweep_attack;a=14;hs=4.0;vs=0.8;s=0.05;y=1.3} @Self
    - damage{a=16} @PlayersInCone{a=130;r=7}
    - throw{v=0.9;vy=0.4} @PlayersInCone{a=130;r=7}

ShogunBladeLane_Hit:
  Skills:
    - effect:particles{p=crit;a=10;hs=0.6;vs=0.6;s=0.1;y=1.2} @Target
    - damage{a=12} @Target

# ==================== 2. ROYAL GUARD (Mini T2) ====================
# 2.1 GuardSpearThrust: 6.5s | 5b narrow locked line | 13 DMG | 0.8s (16t)
GuardSpearThrust:
  Cooldown: 6
  Conditions:
    - targetwithin{9}
  Skills:
    - state{mid=trip_royal_guard;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&e&l🛡 ROYAL GUARD — &6Đâm Thương Hoàng Gia! &7(Né ngang tia vàng!)"} @PlayersInRadius{r=28}
    - sound{s=item.trident.throw;v=1.5;p=0.9} @Self
    - skill{s=GuardSpearThrust_Locked} @TargetLocation

GuardSpearThrust_Locked:
  Skills:
    - effect:particleline{p=dust;color=#FACC15;size=1.6;db=0.35;fromOrigin=true;yOffset=1.25} @Origin
    - delay 16
    - sound{s=entity.player.attack.crit;v=1.7;p=1.1} @Self
    - projectile{v=24;i=1;hR=0.95;vR=1.5;mr=5.5;sb=true;hnp=true;syo=1.25;tyo=1.0;sE=false;onTick=VfxLineGold;onHit=GuardSpearThrust_Hit} @Origin

GuardSpearThrust_Hit:
  Skills:
    - damage{a=13} @Target
    - throw{v=0.55;vy=0.2} @Target

# 2.2 GuardPhalanxWall: 11s | 5b rectangular shield charge corridor | 10 DMG + moderate KB | 0.8s (16t)
GuardPhalanxWall:
  Cooldown: 10
  Conditions:
    - targetwithin{9}
  Skills:
    - state{mid=trip_royal_guard;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&e&l🛡 ROYAL GUARD — &6Tường Khiên Phalanx! &7(Né sang 2 bên trục lao!)"} @PlayersInRadius{r=28}
    - sound{s=item.shield.block;v=1.6;p=0.8} @Self
    - potion{t=RESISTANCE;d=22;l=1} @Self
    - skill{s=GuardPhalanxWall_Locked} @TargetLocation

GuardPhalanxWall_Locked:
  Skills:
    - effect:particleline{p=dust;color=#FBBF24;size=1.8;db=0.45;fromOrigin=true;yOffset=0.35} @Origin
    - delay 16
    - lunge{v=1.35;vy=0.1} @Origin
    - sound{s=block.anvil.land;v=1.5;p=0.95} @Self
    - projectile{v=20;i=1;hR=1.5;vR=1.6;mr=5.5;sb=true;hnp=true;syo=1.1;tyo=1.0;sE=false;onTick=VfxLineGold;onHit=GuardPhalanxWall_Hit} @Origin

GuardPhalanxWall_Hit:
  Skills:
    - damage{a=10} @Target
    - throw{v=0.75;vy=0.3} @Target

# ==================== 10. THE IMMORTAL (Dungeon T2) ====================
# 10.1 ImmortalBurrowAmbush: 8.5s | 6b target-locked emergence point | 15 DMG | 0.8s (16t)
ImmortalBurrowAmbush:
  Cooldown: 8
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_the_immortal;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&2&l☠ THE IMMORTAL — &aĐộn Thổ Tập Kích! &7(Rời khỏi vòng trồi lên!)"} @PlayersInRadius{r=34}
    - sound{s=entity.phantom.swoop;v=1.5;p=0.7} @Self
    - effect:particles{p=soul;a=24;hs=1.2;vs=1.2;s=0.06;y=0.6} @Self
    - skill{s=ImmortalBurrowAmbush_Locked} @TargetLocation

ImmortalBurrowAmbush_Locked:
  Skills:
    - effect:particleline{p=dust;color=#22C55E;size=1.3;db=0.6;fromOrigin=true;yOffset=0.25} @Origin
    - effect:particlering{p=dust;color=#22C55E;size=1.7;r=4.5;points=36;y=0.2} @Origin
    - delay 8
    - effect:particlering{p=soul_fire_flame;r=4.5;points=36;y=0.25} @Origin
    - delay 8
    - teleport @Origin
    - sound{s=entity.wither.shoot;v=1.6;p=0.85} @Origin
    - effect:particlering{p=soul;r=6;points=40;y=0.4} @Origin
    - damage{a=15} @PlayersNearOrigin{r=6}

# 10.2 ImmortalSoulBite: 11.5s | 5b front bite cone + subtle suction cue | 17 DMG | 0.8s (16t)
ImmortalSoulBite:
  Cooldown: 11
  Conditions:
    - targetwithin{9}
  Skills:
    - state{mid=trip_the_immortal;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&2&l☠ THE IMMORTAL — &aCắn Xé Linh Hồn! &7(Lùi khỏi tầm cắn 5b!)"} @PlayersInRadius{r=32}
    - sound{s=entity.evoker.prepare_attack;v=1.5;p=0.8} @Self
    - effect:particleline{p=dust;color=#2DD4BF;size=1.6;db=0.45;fromOrigin=true;yOffset=1.3} @Target
    - effect:particlering{p=soul_fire_flame;r=5;points=36;y=0.25} @Self
    - delay 16
    - sound{s=entity.evoker_fangs.attack;v=1.7;p=0.8} @Self
    - effect:particles{p=soul;a=28;hs=2.0;vs=1.0;s=0.1;y=1.2} @Self
    - damage{a=17} @PlayersInCone{a=110;r=5}

# 10.3 ImmortalUndyingSurge (Ultimate <45% HP): 23s | 10b | 22 DMG | 1.4s (28t)
ImmortalUndyingSurge:
  Cooldown: 21
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_the_immortal;s=skill_necromancy;li=2;lo=4} @Self
    - actionmessage{m="&a&l☠ THE IMMORTAL — &2SÓNG BẤT TỬ! &7(Thoát khỏi vòng linh hồn 10b!)"} @PlayersInRadius{r=40}
    - sound{s=entity.wither.ambient;v=1.7;p=0.8} @Self
    - effect:particlering{p=dust;color=#22C55E;size=1.8;r=10;points=64;y=0.2} @Self
    - effect:particlering{p=soul_fire_flame;r=5;points=32;y=0.3} @Self
    - delay 14
    - effect:particlering{p=dust;color=#A7F3D0;size=1.9;r=10;points=64;y=0.25} @Self
    - delay 14
    - sound{s=entity.wither.break_block;v=1.8;p=0.8} @Self
    - effect:particlering{p=soul;r=10;points=68;y=0.6} @Self
    - effect:particlesphere{p=soul_fire_flame;r=4.2;a=44;y=1.4} @Self
    - damage{a=22} @PlayersInRadius{r=10}
    - throw{v=0.95;vy=0.4} @PlayersInRadius{r=10}
"""
    + phase_skills_yaml(
        "redstone_golem", "trip_redstone_golem", "#FF2222", "block.beacon.activate",
        "&c&l☢ [PHASE 2] Redstone Golem — &6Lõi lò Redstone rực sáng (Kháng Thương IV 2.5s)!",
        "&4&l☢ [PHASE 3] Redstone Golem — &cLÒ PHẢN ỨNG CUỒNG NỘ (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "mega_knight", "trip_mega_knight", "#F59E0B", "entity.ravager.roar",
        "&6&l⚔ [PHASE 2] Mega Knight — &eKhí thế thiết giáp bùng nổ (Kháng Thương IV 2.5s)!",
        "&c&l⚔ [PHASE 3] Mega Knight — &6CUỒNG NỘ THIẾT GIÁP (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "master_samurai", "trip_master_samurai", "#FDE047", "block.amethyst_block.chime",
        "&e&l✦ [PHASE 2] Shogun — &fKiếm Thánh thức tỉnh (Kháng Thương IV 2.5s)!",
        "&6&l✦ [PHASE 3] Shogun — &eKIẾM Ý TỐI THƯỢNG (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "the_immortal", "trip_the_immortal", "#22C55E", "entity.wither.ambient",
        "&2&l☠ [PHASE 2] The Immortal — &aNgọn lửa bất tử bùng lên (Kháng Thương IV 2.5s)!",
        "&a&l☠ [PHASE 3] The Immortal — &2BẤT TỬ CUỒNG NỘ (Tốc II + Sức Mạnh I)!",
    )
)


# ---------------------------------------------------------------------------
# GROUP 4B — World Bosses + The Forsaken
# ---------------------------------------------------------------------------
SKILLS_4B_YML = (
    """# Group 4B — 5-Stage Spec-Compliant World Boss Skills (Void Worm, Warped Mosco, The Forsaken, Tremorzilla, Hullbreaker, Luxtructosaurus)

# ==================== 19. VOID WORM (World T4) ====================
# 19.1 VoidWormBeam: 8.5s | 16b narrow locked beam | 26 DMG | 0.8s (16t)
VoidWormBeam:
  Cooldown: 8
  Conditions:
    - targetwithin{22}
  Skills:
    - state{mid=trip_void_worm;s=skill_void_beam;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ VOID WORM — &dChùm Tia Hư Vô! &7(Né ngang trục beam 16b!)"} @PlayersInRadius{r=48}
    - sound{s=entity.ender_dragon.shoot;v=1.7;p=0.65} @Self
    - skill{s=VoidWormBeam_Locked} @TargetLocation

VoidWormBeam_Locked:
  Skills:
    - effect:particlesphere{p=dust;color=#C084FC;size=1.8;r=2.2;a=28;y=2.2} @Self
    - effect:particleline{p=dust;color=#C084FC;size=1.7;db=0.45;fromOrigin=true;yOffset=2.2} @Origin
    - delay 16
    - sound{s=entity.warden.sonic_boom;v=1.8;p=1.2} @Self
    - projectile{v=32;i=1;hR=1.1;vR=1.7;mr=16;sb=true;hnp=true;syo=2.2;tyo=1.0;sE=false;onTick=VfxLineVoid;onHit=VoidWormBeam_Hit} @Origin

VoidWormBeam_Hit:
  Skills:
    - effect:particles{p=dragon_breath;a=18;hs=1.0;vs=1.0;s=0.06;y=1.0} @Target
    - damage{a=26} @Target

# 19.2 VoidWormCoilCrush: 11.5s | 9b contracting coil ring | 24 DMG | 0.8s (16t)
VoidWormCoilCrush:
  Cooldown: 11
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_void_worm;s=body_coil;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ VOID WORM — &dSiết Chặt Vòng Xà! &7(Thoát khỏi vòng 9b đang khép lại!)"} @PlayersInRadius{r=48}
    - sound{s=block.end_portal.spawn;v=1.4;p=1.25} @Self
    - effect:particlering{p=dust;color=#A855F7;size=1.8;r=9;points=56;y=0.25} @Self
    - delay 8
    - effect:particlering{p=dust;color=#E879F9;size=1.9;r=6;points=44;y=0.35} @Self
    - delay 8
    - sound{s=entity.enderman.scream;v=1.8;p=0.7} @Self
    - effect:particlering{p=dragon_breath;r=9;points=56;y=0.8} @Self
    - damage{a=24} @PlayersInRadius{r=9}
    - throw{v=0.95;vy=0.45} @PlayersInRadius{r=9}

# 19.3 VoidWormRiftCollapse (Ultimate <45% HP): 25s | 15b | 6x 3D Rift Shards + moderate pull | 34 DMG once | 1.4s (28t)
VoidWormRiftCollapse:
  Cooldown: 23
  Conditions:
    - targetwithin{22}
  Skills:
    - state{mid=trip_void_worm;s=portal_travel;li=2;lo=4} @Self
    - actionmessage{m="&d&l✦ VOID WORM — &5SỤP ĐỔ KHÔNG GIAN! &7(Tránh khe nứt tím 15b trong 1.4s!)"} @PlayersInRadius{r=54}
    - sound{s=block.end_portal.spawn;v=1.8;p=0.7} @Self
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/void_rift_shards"} @Self
    - effect:particlering{p=dust;color=#D946EF;size=1.9;r=15;points=80;y=0.2} @Self
    - effect:particlering{p=portal;r=8;points=48;y=0.35} @Self
    - delay 14
    - pull{v=4.5} @PlayersInRadius{r=15}
    - effect:particlering{p=dust;color=#FFFFFF;size=1.9;r=15;points=80;y=0.25} @Self
    - delay 14
    - state{mid=trip_void_worm;s=body_split_preparation;li=2;lo=4} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.6} @Self
    - effect:particlesphere{p=dragon_breath;r=5.5;a=56;y=1.6} @Self
    - effect:particlering{p=end_rod;r=15;points=84;y=0.7} @Self
    - damage{a=34} @PlayersInRadius{r=15}
    - throw{v=1.1;vy=0.5} @PlayersInRadius{r=15}

# ==================== 16. WARPED MOSCO (World T3) ====================
# 16.1 MoscoPounceSlam: 7.5s | 7b target-locked gravity pounce | 20 DMG | 0.8s (16t)
MoscoPounceSlam:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_warped_mosco;s=dive_attack;li=2;lo=3} @Self
    - actionmessage{m="&3&l🩸 WARPED MOSCO — &cVồ Đập Trọng Lực! &7(Né khỏi vòng đáp 7b!)"} @PlayersInRadius{r=42}
    - sound{s=entity.ender_dragon.flap;v=1.6;p=0.8} @Self
    - skill{s=MoscoPounceSlam_Locked} @TargetLocation

MoscoPounceSlam_Locked:
  Skills:
    - effect:particlering{p=dust;color=#14B8A6;size=1.8;r=7;points=48;y=0.2} @Origin
    - effect:particlering{p=dust;color=#EF4444;size=1.5;r=3.5;points=24;y=0.25} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.7;r=7;points=48;y=0.25} @Origin
    - delay 8
    - leap{v=250} @Origin
    - sound{s=entity.hoglin.attack;v=1.8;p=0.7} @Origin
    - effect:particles{p=crimson_spore;a=36;hs=3.8;vs=1.0;s=0.1;y=0.6} @Origin
    - effect:particlering{p=dust;color=#DC2626;size=1.9;r=7;points=52;y=0.35} @Origin
    - damage{a=20} @PlayersNearOrigin{r=7}
    - throw{v=0.85;vy=0.4} @PlayersNearOrigin{r=7}

# 16.2 MoscoHemolymphSpray: 11s | 12b front spray cone | 18 DMG | 0.8s (16t)
MoscoHemolymphSpray:
  Cooldown: 10
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_warped_mosco;s=proboscis_stab;li=2;lo=3} @Self
    - actionmessage{m="&c&l🩸 WARPED MOSCO — &4Phun Tia Huyết Tương! &7(Né khỏi hình quạt phía trước!)"} @PlayersInRadius{r=40}
    - sound{s=entity.llama.spit;v=1.7;p=0.55} @Self
    - effect:particleline{p=dust;color=#DC2626;size=1.7;db=0.45;fromOrigin=true;yOffset=1.5} @Target
    - effect:particlering{p=dust;color=#EF4444;size=1.4;r=12;points=48;y=0.2} @Self
    - delay 16
    - sound{s=entity.blaze.shoot;v=1.7;p=0.85} @Self
    - effect:particleline{p=crimson_spore;db=0.35;fromOrigin=true;yOffset=1.5} @Target
    - effect:particles{p=dust;color=#EF4444;size=1.8;a=36;hs=3.2;vs=1.0;s=0.1;y=1.2} @Target
    - damage{a=18} @PlayersInCone{a=65;r=12}

# 16.3 MoscoBloodFrenzy (Ultimate <45% HP): 23s | 11b | 28 DMG once | 1.4s (28t)
MoscoBloodFrenzy:
  Cooldown: 21
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_warped_mosco;s=blood_burst;li=2;lo=4} @Self
    - actionmessage{m="&4&l🩸 WARPED MOSCO — &cCUỒNG HUYẾT! &7(Thoát khỏi vòng 11b trong 1.4s!)"} @PlayersInRadius{r=44}
    - sound{s=entity.ender_dragon.flap;v=1.9;p=0.7} @Self
    - effect:particleorbital{p=dust;color=#EF4444;size=1.8;r=6.0;points=24;t=24;i=1;oy=1.5} @Self
    - effect:particlering{p=dust;color=#DC2626;size=1.8;r=11;points=68;y=0.2} @Self
    - delay 14
    - effect:particlering{p=dust;color=#14B8A6;size=1.9;r=11;points=68;y=0.25} @Self
    - delay 14
    - state{mid=trip_warped_mosco;s=wing_slam;li=2;lo=3} @Self
    - sound{s=entity.generic.explode;v=1.9;p=0.8} @Self
    - effect:particlering{p=crimson_spore;r=11;points=72;y=0.8} @Self
    - damage{a=28} @PlayersInRadius{r=11}
    - throw{v=1.05;vy=0.45} @PlayersInRadius{r=11}
    - potion{t=SPEED;d=120;l=1} @Self

# ==================== 15. THE FORSAKEN (Dungeon T4) ====================
# 15.1 ForsakenSonicScreech: 8s | 15b sonic cone | 24 DMG | 0.8s (16t)
ForsakenSonicScreech:
  Cooldown: 7
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_forsaken;s=skill_sonic_screech;li=2;lo=3} @Self
    - actionmessage{m="&3&l👁 THE FORSAKEN — &bTiếng Thét Sóng Âm! &7(Né ngang khỏi hình nón xanh!)"} @PlayersInRadius{r=44}
    - sound{s=entity.warden.sonic_charge;v=1.8;p=0.95} @Self
    - effect:particleline{p=dust;color=#38BDF8;size=1.8;db=0.45;fromOrigin=true;yOffset=1.9} @Target
    - effect:particles{p=sculk_soul;a=22;hs=1.4;vs=1.4;s=0.06;y=1.8} @Self
    - delay 16
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.9} @Self
    - effect:particleline{p=sonic_boom;db=1.4;fromOrigin=true;yOffset=1.9} @Target
    - damage{a=24} @PlayersInCone{a=55;r=15}
    - throw{v=0.85;vy=0.3} @PlayersInCone{a=55;r=15}

# 15.2 ForsakenShadowPounce: 10.5s | 8b target-locked pounce circle | 22 DMG | 0.8s (16t)
ForsakenShadowPounce:
  Cooldown: 10
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_forsaken;s=fly;li=2;lo=3} @Self
    - actionmessage{m="&9&l👁 THE FORSAKEN — &bVồ Bóng Tối! &7(Rời khỏi vòng đáp sáng viền xanh!)"} @PlayersInRadius{r=40}
    - sound{s=entity.warden.roar;v=1.6;p=1.15} @Self
    - skill{s=ForsakenShadowPounce_Locked} @TargetLocation

ForsakenShadowPounce_Locked:
  Skills:
    - effect:particlering{p=dust;color=#38BDF8;size=1.8;r=6.5;points=48;y=0.2} @Origin
    - effect:particleline{p=dust;color=#06B6D4;size=1.4;db=0.55;fromOrigin=true;yOffset=1.0} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=6.5;points=48;y=0.25} @Origin
    - delay 8
    - state{mid=trip_forsaken;s=skill_2;li=2;lo=3} @Self
    - lunge{v=1.85;vy=0.25} @Origin
    - sound{s=entity.phantom.bite;v=1.8;p=0.65} @Origin
    - effect:particlering{p=sculk_soul;r=8;points=48;y=0.5} @Origin
    - damage{a=22} @PlayersNearOrigin{r=8}

# 15.3 ForsakenAbyssalDarkness (Ultimate <45% HP): 24s | 14b bright-edged dark wave | 30 DMG once | 1.4s (28t)
ForsakenAbyssalDarkness:
  Cooldown: 22
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_forsaken;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&b&l👁 THE FORSAKEN — &3BÓNG TỐI VỰC THẲM! &7(Chạy ra ngoài viền xanh sáng 14b!)"} @PlayersInRadius{r=48}
    - sound{s=entity.warden.angry;v=1.9;p=0.7} @Self
    - effect:particlering{p=dust;color=#67E8F9;size=2.0;r=14;points=80;y=0.25} @Self
    - effect:particlesphere{p=dust;color=#0891B2;size=1.9;r=4.2;a=48;y=1.8} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=2.0;r=14;points=80;y=0.3} @Self
    - delay 14
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.75} @Self
    - effect:particlering{p=sonic_boom;r=7;points=12;y=1.2} @Self
    - effect:particlering{p=sculk_soul;r=14;points=76;y=0.7} @Self
    - damage{a=30} @PlayersInRadius{r=14}
    - throw{v=1.0;vy=0.4} @PlayersInRadius{r=14}
    - potion{t=DARKNESS;d=60;l=0} @PlayersInRadius{r=14}

# ==================== 18. TREMORZILLA (World T4) ====================
# 18.1 TremorAtomicBreath: 9s | 18b locked atomic beam | 28 DMG | 0.8s (16t)
TremorAtomicBreath:
  Cooldown: 8
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_tremorzilla;s=atomic_charge;li=2;lo=3} @Self
    - actionmessage{m="&a&l☢ TREMORZILLA — &2Hơi Thở Nguyên Tử! &7(Né ngang trục tia xanh 18b!)"} @PlayersInRadius{r=54}
    - sound{s=entity.warden.sonic_charge;v=2.0;p=0.6} @Self
    - skill{s=TremorAtomicBreath_Locked} @TargetLocation

TremorAtomicBreath_Locked:
  Skills:
    - effect:particlesphere{p=dust;color=#4ADE80;size=2.1;r=3.6;a=44;y=3.0} @Self
    - effect:particleline{p=dust;color=#4ADE80;size=2.0;db=0.45;fromOrigin=true;yOffset=2.8} @Origin
    - delay 16
    - state{mid=trip_tremorzilla;s=atomic_breath;li=2;lo=4} @Self
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.55} @Self
    - projectile{v=34;i=1;hR=1.4;vR=2.0;mr=18;sb=true;hnp=true;syo=2.8;tyo=1.0;sE=false;onTick=VfxLineAtomic;onHit=TremorAtomicBreath_Hit} @Origin

TremorAtomicBreath_Hit:
  Skills:
    - effect:particles{p=happy_villager;a=24;hs=1.2;vs=1.2;s=0.1;y=1.2} @Target
    - damage{a=28} @Target

# 18.2 TremorTailQuake: 12s | 10b wide tail-sweep cone | 24 DMG | 0.8s (16t)
TremorTailQuake:
  Cooldown: 11
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_tremorzilla;s=tail_sweep;li=2;lo=3} @Self
    - actionmessage{m="&a&l☢ TREMORZILLA — &eQuất Đuôi Địa Chấn! &7(Né khỏi cung quét đuôi 10b!)"} @PlayersInRadius{r=48}
    - sound{s=entity.ravager.roar;v=1.9;p=0.55} @Self
    - effect:particlering{p=dust;color=#4ADE80;size=1.9;r=10;points=64;y=0.25} @Self
    - delay 16
    - sound{s=entity.generic.explode;v=2.0;p=0.65} @Self
    - effect:particlering{p=dust;color=#86EFAC;size=2.0;r=10;points=68;y=0.55} @Self
    - effect:particles{p=campfire_cosy_smoke;a=32;hs=5.0;vs=0.6;s=0.06;y=0.4} @Self
    - damage{a=24} @PlayersInCone{a=135;r=10}
    - throw{v=1.25;vy=0.55} @PlayersInCone{a=135;r=10}

# 18.3 TremorNuclearMeltdown (Ultimate <45% HP): 27s | 15b | 36 DMG once | 1.4s (28t)
TremorNuclearMeltdown:
  Cooldown: 25
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_tremorzilla;s=roar;li=2;lo=4} @Self
    - actionmessage{m="&2&l☢ TREMORZILLA — &aTAN CHẢY LÒ PHẢN ỨNG! &7(Thoát khỏi vòng 15b trong 1.4s!)"} @PlayersInRadius{r=56}
    - sound{s=entity.ender_dragon.growl;v=2.0;p=0.55} @Self
    - effect:particlesphere{p=dust;color=#EF4444;size=2.2;r=4.8;a=56;y=3.0} @Self
    - effect:particlering{p=dust;color=#4ADE80;size=2.0;r=15;points=84;y=0.2} @Self
    - delay 14
    - sound{s=entity.warden.sonic_charge;v=2.0;p=0.8} @Self
    - effect:particlesphere{p=dust;color=#FFFFFF;size=2.3;r=5.2;a=60;y=3.0} @Self
    - effect:particlering{p=dust;color=#FFFFFF;size=2.1;r=15;points=84;y=0.25} @Self
    - delay 14
    - state{mid=trip_tremorzilla;s=stomp;li=2;lo=3} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.55} @Self
    - effect:particlering{p=dust;color=#4ADE80;size=2.3;r=8;points=56;y=0.6} @Self
    - effect:particlering{p=dust;color=#86EFAC;size=2.4;r=15;points=88;y=0.7} @Self
    - effect:particles{p=explosion_emitter;a=2;hs=3.5;vs=1.2;s=0.05;y=1.0} @Self
    - damage{a=36} @PlayersInRadius{r=15}
    - throw{v=1.25;vy=0.6} @PlayersInRadius{r=15}

# ==================== 17. HULLBREAKER (World T4) ====================
# 17.1 HullbreakerAbyssalLunge: 8s | 12b locked water corridor | 22 DMG | 0.8s (16t)
HullbreakerAbyssalLunge:
  Cooldown: 7
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_hullbreaker;s=ram_attack;li=2;lo=3} @Self
    - actionmessage{m="&b&l🌊 HULLBREAKER — &3Lao Vực Sâu! &7(Né ngang hành lang bọt biển 12b!)"} @PlayersInRadius{r=48}
    - sound{s=entity.elder_guardian.ambient;v=1.8;p=0.6} @Self
    - skill{s=HullbreakerAbyssalLunge_Locked} @TargetLocation

HullbreakerAbyssalLunge_Locked:
  Skills:
    - effect:particleline{p=dust;color=#0EA5E9;size=1.9;db=0.45;fromOrigin=true;yOffset=1.4} @Origin
    - delay 16
    - lunge{v=1.9;vy=0.2} @Origin
    - sound{s=entity.dolphin.splash;v=2.0;p=0.55} @Self
    - projectile{v=26;i=1;hR=1.8;vR=2.0;mr=12;sb=true;hnp=true;syo=1.5;tyo=1.0;sE=false;onTick=VfxLineOcean;onHit=HullbreakerAbyssalLunge_Hit} @Origin

HullbreakerAbyssalLunge_Hit:
  Skills:
    - effect:particles{p=bubble_pop;a=20;hs=1.2;vs=1.0;s=0.1;y=1.0} @Target
    - damage{a=22} @Target
    - throw{v=1.0;vy=0.4} @Target

# 17.2 HullbreakerMaelstrom: 11s | 10b bounded pull vortex + water pillar | 20 DMG | 0.8s (16t)
HullbreakerMaelstrom:
  Cooldown: 10
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_hullbreaker;s=skill_maelstrom_chomp;li=2;lo=3} @Self
    - actionmessage{m="&b&l🌊 HULLBREAKER — &3Xoáy Nước Khổng Lồ! &7(Chạy ngược hướng hút 10b!)"} @PlayersInRadius{r=48}
    - sound{s=block.conduit.ambient;v=2.0;p=0.65} @Self
    - effect:particleorbital{p=dust;color=#38BDF8;size=1.8;r=9.0;points=28;t=16;i=1;oy=0.9} @Self
    - effect:particlering{p=splash;r=10;points=64;y=0.25} @Self
    - delay 10
    - pull{v=5.5} @PlayersInRadius{r=10}
    - delay 6
    - state{mid=trip_hullbreaker;s=bite_attack;li=1;lo=3} @Self
    - sound{s=entity.evoker_fangs.attack;v=1.9;p=0.6} @Self
    - effect:particlesphere{p=bubble_pop;r=5.0;a=50;y=1.5} @Self
    - damage{a=20} @PlayersInRadius{r=10}

# 17.3 HullbreakerDepthCrush (Ultimate <45% HP): 25s | 14b | 30 DMG once | 1.4s (28t)
HullbreakerDepthCrush:
  Cooldown: 23
  Conditions:
    - targetwithin{22}
  Skills:
    - state{mid=trip_hullbreaker;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&3&l🌊 HULLBREAKER — &bÁP SUẤT HỦY DIỆT! &7(Thoát khỏi vòng xanh 14b trong 1.4s!)"} @PlayersInRadius{r=54}
    - sound{s=entity.elder_guardian.curse;v=2.0;p=0.65} @Self
    - effect:particlering{p=dust;color=#0284C7;size=2.0;r=14;points=80;y=0.2} @Self
    - effect:particlesphere{p=dust;color=#38BDF8;size=2.0;r=4.6;a=50;y=2.0} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=2.0;r=14;points=80;y=0.25} @Self
    - delay 14
    - sound{s=entity.trident.thunder;v=2.0;p=0.7} @Self
    - effect:particlering{p=splash;r=14;points=84;y=0.7} @Self
    - effect:particlering{p=bubble_pop;r=8;points=48;y=0.9} @Self
    - damage{a=30} @PlayersInRadius{r=14}
    - throw{v=1.05;vy=0.5} @PlayersInRadius{r=14}

# ==================== 20. LUXTRUCTOSAURUS (Apex World T5) ====================
# 20.1 LuxVolcanicEruption: 8.5s | 12b staggered eruption ring | 28 DMG once | 0.8s (16t)
LuxVolcanicEruption:
  Cooldown: 8
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_luxtructosaurus;s=skill_volcanic_eruption;li=2;lo=4} @Self
    - actionmessage{m="&6&l🌋 LUXTRUCTOSAURUS — &cNúi Lửa Phun Trào! &7(Tránh các cột magma trong vòng 12b!)"} @PlayersInRadius{r=54}
    - sound{s=entity.ender_dragon.growl;v=2.0;p=0.7} @Self
    - effect:particlering{p=dust;color=#F97316;size=1.9;r=12;points=72;y=0.2} @Self
    - effect:particlering{p=dust;color=#FACC15;size=1.7;r=6;points=36;y=0.25} @Self
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=12;points=72;y=0.25} @Self
    - delay 8
    - sound{s=entity.blaze.shoot;v=2.0;p=0.6} @Self
    - effect:particles{p=lava;a=56;hs=6.0;vs=3.0;s=0.14;y=1.0} @Self
    - effect:particlering{p=flame;r=12;points=72;y=0.7} @Self
    - damage{a=28} @PlayersInRadius{r=12}
    - throw{v=0.95;vy=0.45} @PlayersInRadius{r=12}

# 20.2 LuxMeteorStomp: 12s | 10b + 3D Falling Magma Meteor on locked target | 26 DMG | 0.8s (16t)
LuxMeteorStomp:
  Cooldown: 11
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_luxtructosaurus;s=skill_meteor_stomp;li=2;lo=4} @Self
    - actionmessage{m="&6&l🌋 LUXTRUCTOSAURUS — &eGiẫm Thiên Thạch! &7(Né khỏi điểm rơi thiên thạch 3D!)"} @PlayersInRadius{r=54}
    - sound{s=entity.ravager.roar;v=2.0;p=0.6} @Self
    - skill{s=LuxMeteorStomp_Locked} @TargetLocation

LuxMeteorStomp_Locked:
  Skills:
    - command{c="execute positioned <origin.x> <origin.y> <origin.z> run function trip_monogatari:boss_vfx/lux_meteor_drop"} @Origin
    - effect:particlering{p=dust;color=#FACC15;size=1.9;r=10;points=64;y=0.2} @Origin
    - effect:particlering{p=dust;color=#EA580C;size=1.6;r=5;points=32;y=0.25} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.9;r=10;points=64;y=0.25} @Origin
    - delay 8
    - sound{s=entity.generic.explode;v=2.0;p=0.55} @Origin
    - effect:particles{p=explosion;a=8;hs=4.0;vs=0.9;s=0.05;y=0.6} @Origin
    - effect:particlering{p=lava;r=10;points=64;y=0.6} @Origin
    - damage{a=26} @PlayersNearOrigin{r=10}
    - throw{v=1.15;vy=0.55} @PlayersNearOrigin{r=10}

# 20.3 LuxExtinctionCataclysm (Apex Ultimate <45% HP): 27s | 16b | 38 DMG once + Slowness II 4s | 1.4s (28t)
LuxExtinctionCataclysm:
  Cooldown: 25
  Conditions:
    - targetwithin{26}
  Skills:
    - state{mid=trip_luxtructosaurus;s=roar;li=2;lo=4} @Self
    - actionmessage{m="&4&l🌋 LUXTRUCTOSAURUS — &6ĐẠI HỌA DIỆT CHỦNG! &7(Thoát vòng 16b trong 1.4s!)"} @PlayersInRadius{r=60}
    - sound{s=entity.ender_dragon.growl;v=2.0;p=0.55} @Self
    - effect:particlesphere{p=dust;color=#EA580C;size=2.3;r=5.2;a=60;y=3.0} @Self
    - effect:particlering{p=dust;color=#F97316;size=2.1;r=16;points=92;y=0.2} @Self
    - delay 14
    - sound{s=entity.wither.spawn;v=1.7;p=0.7} @Self
    - effect:particlesphere{p=dust;color=#FFFFFF;size=2.3;r=5.8;a=64;y=3.0} @Self
    - effect:particlering{p=dust;color=#FFFFFF;size=2.2;r=16;points=92;y=0.25} @Self
    - delay 14
    - state{mid=trip_luxtructosaurus;s=flame_breath;li=2;lo=4} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.5} @Self
    - effect:particlering{p=flame;r=10;points=64;y=0.8} @Self
    - effect:particlering{p=dust;color=#FACC15;size=2.4;r=16;points=96;y=0.9} @Self
    - effect:particles{p=lava;a=64;hs=7.0;vs=3.0;s=0.16;y=1.2} @Self
    - damage{a=38} @PlayersInRadius{r=16}
    - throw{v=1.25;vy=0.65} @PlayersInRadius{r=16}
    - potion{t=SLOWNESS;d=80;l=1} @PlayersInRadius{r=16}
"""
    + phase_skills_yaml(
        "void_worm", "trip_void_worm", "#C084FC", "block.end_portal.spawn",
        "&5&l✦ [PHASE 2] Void Worm — &dPha lê hư vô cộng hưởng (Kháng Thương IV 2.5s)!",
        "&d&l✦ [PHASE 3] Void Worm — &5THỰC TẠI SỤP ĐỔ (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "warped_mosco", "trip_warped_mosco", "#14B8A6", "entity.hoglin.angry",
        "&3&l🩸 [PHASE 2] Warped Mosco — &cHuyết tương sôi sục (Kháng Thương IV 2.5s)!",
        "&4&l🩸 [PHASE 3] Warped Mosco — &cCUỒNG NỘ HÚT HUYẾT (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "forsaken", "trip_forsaken", "#06B6D4", "entity.warden.roar",
        "&3&l👁 [PHASE 2] The Forsaken — &bSóng âm thức tỉnh (Kháng Thương IV 2.5s)!",
        "&b&l👁 [PHASE 3] The Forsaken — &3VỰC THẲM CUỒNG NỘ (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "tremorzilla", "trip_tremorzilla", "#4ADE80", "entity.warden.sonic_charge",
        "&a&l☢ [PHASE 2] Tremorzilla — &2Lò hạt nhân tăng áp (Kháng Thương IV 2.5s)!",
        "&2&l☢ [PHASE 3] Tremorzilla — &aQUÁ TẢI HẠT NHÂN (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "hullbreaker", "trip_hullbreaker", "#0EA5E9", "entity.elder_guardian.curse",
        "&b&l🌊 [PHASE 2] Hullbreaker — &3Áp suất biển sâu dâng cao (Kháng Thương IV 2.5s)!",
        "&3&l🌊 [PHASE 3] Hullbreaker — &bTHỊNH NỘ ĐẠI DƯƠNG (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "luxtructosaurus", "trip_luxtructosaurus", "#F97316", "entity.ender_dragon.growl",
        "&6&l🌋 [PHASE 2] Luxtructosaurus — &eKhe giáp magma rực sáng (Kháng Thương IV 2.5s)!",
        "&4&l🌋 [PHASE 3] Luxtructosaurus — &6KỶ NGUYÊN DIỆT CHỦNG (Tốc II + Sức Mạnh I)!",
    )
)


# ---------------------------------------------------------------------------
# GROUP 4C — Blazing Devil, Grimgar Bugbear, Blighted Marrow, Morbex
# ---------------------------------------------------------------------------
SKILLS_4C_YML = (
    """# Group 4C — 5-Stage Spec-Compliant Dungeon Boss Skills (Blazing Devil, Grimgar, Blighted Marrow, Morbex)

# ==================== 14. BLAZING DEVIL (Dungeon T3) ====================
# 14.1 DevilHellfireTrident: 7.5s | 12b 3D Flying Trident straight projectile | 19 DMG | 0.8s (16t)
DevilHellfireTrident:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_blazing_devil;s=skill_hellfire_trident;li=2;lo=3} @Self
    - actionmessage{m="&6&l🔥 BLAZING DEVIL — &cĐinh Ba Địa Ngục! &7(Né ngang đường bay đinh ba 3D!)"} @PlayersInRadius{r=38}
    - sound{s=item.trident.throw;v=1.7;p=0.75} @Self
    - skill{s=DevilHellfireTrident_Locked} @TargetLocation

DevilHellfireTrident_Locked:
  Skills:
    - effect:particleline{p=dust;color=#EA580C;size=1.8;db=0.45;fromOrigin=true;yOffset=1.7} @Origin
    - delay 16
    - sound{s=entity.blaze.shoot;v=1.8;p=0.85} @Self
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/devil_trident"} @Self
    - projectile{v=24;i=1;hR=1.1;vR=1.5;mr=12;sb=true;hnp=true;syo=1.7;tyo=1.0;sE=true;onTick=VfxLineFlame;onHit=DevilHellfireTrident_Hit} @Origin

DevilHellfireTrident_Hit:
  Skills:
    - effect:particlering{p=flame;r=2.5;points=20;y=0.5} @Target
    - damage{a=19} @Target

# 14.2 DevilInfernoDive: 11s | 8b target-locked dive circle | 20 DMG | 0.8s (16t)
DevilInfernoDive:
  Cooldown: 10
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_blazing_devil;s=fly;li=2;lo=3} @Self
    - actionmessage{m="&6&l🔥 BLAZING DEVIL — &cLao Xuống Hỏa Ngục! &7(Rời khỏi vòng lửa đáp 8b!)"} @PlayersInRadius{r=38}
    - sound{s=entity.ghast.scream;v=1.5;p=0.85} @Self
    - skill{s=DevilInfernoDive_Locked} @TargetLocation

DevilInfernoDive_Locked:
  Skills:
    - effect:particlering{p=dust;color=#F97316;size=1.8;r=8;points=52;y=0.2} @Origin
    - effect:particleline{p=flame;db=0.6;fromOrigin=true;yOffset=1.6} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=8;points=52;y=0.25} @Origin
    - delay 8
    - state{mid=trip_blazing_devil;s=skill_2;li=2;lo=3} @Self
    - leap{v=250} @Origin
    - sound{s=entity.generic.explode;v=1.7;p=0.9} @Origin
    - effect:particlering{p=flame;r=8;points=56;y=0.45} @Origin
    - damage{a=20} @PlayersNearOrigin{r=8}
    - throw{v=0.85;vy=0.4} @PlayersNearOrigin{r=8}

# 14.3 DevilBrimstoneNova (Ultimate <45% HP): 23s | 13b | 27 DMG once | 1.4s (28t)
DevilBrimstoneNova:
  Cooldown: 21
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_blazing_devil;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&4&l🔥 BLAZING DEVIL — &eTÂN TINH LƯU HUỲNH! &7(Thoát vòng 13b trong 1.4s!)"} @PlayersInRadius{r=44}
    - sound{s=entity.blaze.ambient;v=1.9;p=0.6} @Self
    - effect:particlesphere{p=dust;color=#FACC15;size=2.0;r=3.6;a=44;y=1.9} @Self
    - effect:particlering{p=dust;color=#EA580C;size=1.9;r=13;points=76;y=0.2} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=1.9;r=13;points=76;y=0.25} @Self
    - delay 14
    - sound{s=entity.generic.explode;v=2.0;p=0.7} @Self
    - effect:particlering{p=flame;r=13;points=76;y=0.6} @Self
    - effect:particlering{p=soul_fire_flame;r=7;points=44;y=0.6} @Self
    - damage{a=27} @PlayersInRadius{r=13}
    - throw{v=1.05;vy=0.45} @PlayersInRadius{r=13}

# ==================== 11. GRIMGAR (Dungeon T2) ====================
# 11.1 GrimgarEarthquakeSmash: 7.5s | 7b slam + forward fissure | 18 DMG | 0.8s (16t)
GrimgarEarthquakeSmash:
  Cooldown: 7
  Conditions:
    - targetwithin{12}
  Skills:
    - state{mid=trip_grimgar_bugbear;s=skill_earthquake_smash;li=2;lo=3} @Self
    - actionmessage{m="&6&l🪓 GRIMGAR — &eChùy Nghiền Địa Chấn! &7(Né khỏi vòng đất 7b!)"} @PlayersInRadius{r=34}
    - sound{s=entity.ravager.roar;v=1.6;p=0.75} @Self
    - effect:particlering{p=dust;color=#D97706;size=1.8;r=7;points=48;y=0.2} @Self
    - effect:particleline{p=dust;color=#B45309;size=1.6;db=0.5;fromOrigin=true;yOffset=0.25} @Target
    - delay 16
    - sound{s=entity.generic.explode;v=1.8;p=0.75} @Self
    - effect:particlering{p=dust;color=#92400E;size=2.0;r=7;points=52;y=0.4} @Self
    - effect:particles{p=campfire_cosy_smoke;a=26;hs=3.5;vs=0.5;s=0.05;y=0.3} @Self
    - damage{a=18} @PlayersInRadius{r=7}
    - throw{v=0.85;vy=0.45} @PlayersInRadius{r=7}

# 11.2 GrimgarFrenzyCleave: 10s | 6b front cleave arc (8 + 8 = 16 DMG total!) | 0.8s (16t)
GrimgarFrenzyCleave:
  Cooldown: 9
  Conditions:
    - targetwithin{11}
  Skills:
    - state{mid=trip_grimgar_bugbear;s=skill_frenzy_cleave;li=2;lo=3} @Self
    - actionmessage{m="&6&l🪓 GRIMGAR — &cBổ Rìu Cuồng Nộ! &7(Né khỏi cung chém phía trước!)"} @PlayersInRadius{r=34}
    - sound{s=entity.player.attack.sweep;v=1.7;p=0.7} @Self
    - effect:particleline{p=dust;color=#EA580C;size=1.7;db=0.4;fromOrigin=true;yOffset=1.25} @Target
    - delay 16
    - sound{s=entity.player.attack.sweep;v=1.9;p=0.85} @Self
    - effect:particles{p=sweep_attack;a=8;hs=2.8;vs=0.5;s=0.05;y=1.2} @Self
    - damage{a=8} @PlayersInCone{a=125;r=6}
    - delay 8
    - sound{s=entity.player.attack.sweep;v=2.0;p=0.75} @Self
    - effect:particles{p=sweep_attack;a=10;hs=3.2;vs=0.6;s=0.05;y=1.3} @Self
    - damage{a=8} @PlayersInCone{a=125;r=6}

# 11.3 GrimgarWarlordRampage (Ultimate <45% HP): 22s | 10b | 3-beat (8 + 16 = 24 DMG total!) | 1.4s (28t)
GrimgarWarlordRampage:
  Cooldown: 20
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_grimgar_bugbear;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&c&l🪓 GRIMGAR — &6CHIẾN TƯỚNG CÀN QUÉT! &7(Tránh đường lao & cú bổ cuối 10b!)"} @PlayersInRadius{r=38}
    - sound{s=entity.ravager.celebrate;v=1.8;p=0.7} @Self
    - effect:particlering{p=dust;color=#DC2626;size=1.8;r=10;points=64;y=0.2} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=10;points=64;y=0.25} @Self
    - delay 14
    # Beat 1: Stomp + Charge (8 DMG)
    - sound{s=entity.ravager.attack;v=1.8;p=0.8} @Self
    - lunge{v=1.5;vy=0.18} @Target
    - effect:particlering{p=dust;color=#D97706;size=1.9;r=6;points=40;y=0.35} @Self
    - damage{a=8} @PlayersInRadius{r=6}
    - delay 10
    # Beat 2: Final Finisher Cleave (16 DMG -> max total 24 DMG!)
    - sound{s=entity.generic.explode;v=1.9;p=0.75} @Self
    - effect:particlering{p=dust;color=#DC2626;size=2.0;r=10;points=64;y=0.5} @Self
    - effect:particles{p=sweep_attack;a=14;hs=4.5;vs=0.7;s=0.05;y=1.2} @Self
    - damage{a=16} @PlayersInRadius{r=10}
    - throw{v=1.0;vy=0.45} @PlayersInRadius{r=10}

# ==================== 13. BLIGHTED MARROW (Dungeon T3) ====================
# 13.1 MarrowPlagueNova: 8s | 8b lime plague nova ring | 17 DMG | 0.8s (16t)
MarrowPlagueNova:
  Cooldown: 7
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_blighted_marrow;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&a&l☣ BLIGHTED MARROW — &2Bùng Nổ Dịch Bệnh! &7(Rút khỏi vòng xanh 8b!)"} @PlayersInRadius{r=36}
    - sound{s=entity.witch.ambient;v=1.6;p=0.65} @Self
    - effect:particlering{p=dust;color=#84CC16;size=1.8;r=8;points=52;y=0.2} @Self
    - delay 8
    - effect:particlering{p=dust;color=#ECFCCB;size=1.8;r=8;points=52;y=0.25} @Self
    - delay 8
    - sound{s=entity.splash_potion.break;v=1.8;p=0.7} @Self
    - effect:particlering{p=sneeze;r=8;points=56;y=0.6} @Self
    - damage{a=17} @PlayersInRadius{r=8}

# 13.2 MarrowBlightCleave: 10.5s | 6b front diagonal bone cleave arc | 18 DMG | 0.8s (16t)
MarrowBlightCleave:
  Cooldown: 10
  Conditions:
    - targetwithin{10}
  Skills:
    - state{mid=trip_blighted_marrow;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&a&l☣ BLIGHTED MARROW — &2Chém Mục Rữa! &7(Né khỏi cung chém 6b!)"} @PlayersInRadius{r=34}
    - sound{s=entity.skeleton.hurt;v=1.6;p=0.6} @Self
    - effect:particleline{p=dust;color=#A3E635;size=1.7;db=0.4;fromOrigin=true;yOffset=1.3} @Target
    - delay 16
    - sound{s=entity.player.attack.sweep;v=1.8;p=0.8} @Self
    - effect:particles{p=sweep_attack;a=10;hs=2.8;vs=0.7;s=0.05;y=1.2} @Self
    - effect:particles{p=dust;color=#84CC16;size=1.7;a=24;hs=2.4;vs=0.8;s=0.08;y=1.1} @Self
    - damage{a=18} @PlayersInCone{a=120;r=6}

# 13.3 MarrowPestilenceStorm (Ultimate <45% HP): 23s | 12b spore ring | 25 DMG once | 1.4s (28t)
MarrowPestilenceStorm:
  Cooldown: 21
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_blighted_marrow;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&2&l☣ BLIGHTED MARROW — &aBÃO ÔN DỊCH! &7(Thoát vòng bào tử 12b trong 1.4s!)"} @PlayersInRadius{r=42}
    - sound{s=entity.wither.ambient;v=1.8;p=0.75} @Self
    - effect:particlering{p=dust;color=#A3E635;size=1.9;r=12;points=72;y=0.2} @Self
    - effect:particleorbital{p=sneeze;r=7;points=22;t=26;i=1;oy=1.2} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=1.9;r=12;points=72;y=0.25} @Self
    - delay 14
    - sound{s=entity.wither.shoot;v=1.8;p=0.7} @Self
    - effect:particlering{p=dust;color=#84CC16;size=2.0;r=12;points=76;y=0.7} @Self
    - effect:particles{p=sneeze;a=44;hs=5.5;vs=1.4;s=0.08;y=0.9} @Self
    - damage{a=25} @PlayersInRadius{r=12}

# ==================== 12. MORBEX (Dungeon T3) ====================
# 12.1 MorbexDreadBarrage: 7.5s | 14b 3-orb narrow fan with safe gaps | 18 DMG | 0.8s (16t)
MorbexDreadBarrage:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_morbex_feared;s=skill_dread_barrage;li=2;lo=3} @Self
    - actionmessage{m="&5&l💀 MORBEX — &dLoạt Đạn Kinh Hoàng! &7(Luồn khe giữa 3 cầu tím!)"} @PlayersInRadius{r=40}
    - sound{s=entity.evoker.cast_spell;v=1.6;p=0.65} @Self
    - skill{s=MorbexDreadBarrage_Locked} @TargetLocation

MorbexDreadBarrage_Locked:
  Skills:
    - effect:particleline{p=dust;color=#C084FC;size=1.6;db=0.5;fromOrigin=true;yOffset=1.5} @Origin
    - delay 16
    - sound{s=entity.wither.shoot;v=1.7;p=0.85} @Self
    - projectile{v=18;i=1;hR=0.8;vR=1.3;mr=14;sb=true;hnp=true;syo=1.5;tyo=1.0;sE=true;sO=-15;onTick=VfxLineVoid;onHit=MorbexDreadBarrage_Hit} @Origin
    - projectile{v=18;i=1;hR=0.8;vR=1.3;mr=14;sb=true;hnp=true;syo=1.5;tyo=1.0;sE=true;sO=0;onTick=VfxLineVoid;onHit=MorbexDreadBarrage_Hit} @Origin
    - projectile{v=18;i=1;hR=0.8;vR=1.3;mr=14;sb=true;hnp=true;syo=1.5;tyo=1.0;sE=true;sO=15;onTick=VfxLineVoid;onHit=MorbexDreadBarrage_Hit} @Origin

MorbexDreadBarrage_Hit:
  Skills:
    - effect:particles{p=soul;a=14;hs=0.7;vs=0.7;s=0.06;y=1.0} @Target
    - damage{a=18} @Target

# 12.2 MorbexVoidRitual: 11.5s | 9b target-locked dark rune circle | 20 DMG | 0.8s (16t)
MorbexVoidRitual:
  Cooldown: 11
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_morbex_feared;s=skill_void_ritual;li=2;lo=3} @Self
    - actionmessage{m="&5&l💀 MORBEX — &dNghi Lễ Hư Không! &7(Rời khỏi vòng rune tím 9b!)"} @PlayersInRadius{r=40}
    - sound{s=block.respawn_anchor.charge;v=1.7;p=0.65} @Self
    - skill{s=MorbexVoidRitual_Locked} @TargetLocation

MorbexVoidRitual_Locked:
  Skills:
    - effect:particlering{p=dust;color=#C084FC;size=1.8;r=9;points=56;y=0.2} @Origin
    - effect:particlering{p=portal;r=4.5;points=32;y=0.3} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=9;points=56;y=0.25} @Origin
    - delay 8
    - sound{s=block.respawn_anchor.deplete;v=1.9;p=0.65} @Origin
    - effect:particlesphere{p=soul;r=4.2;a=44;y=1.2} @Origin
    - damage{a=20} @PlayersNearOrigin{r=9}

# 12.3 MorbexSoulHarvest (Ultimate <45% HP): 23s | 13b GIANT 3D SWEEPING SCYTHE front arc | 26 DMG | 1.4s (28t)
MorbexSoulHarvest:
  Cooldown: 21
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_morbex_feared;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&d&l💀 MORBEX — &5GẶT HÁI LINH HỒN! &7(Lưỡi hái 3D khổng lồ — vòng ra sau lưng Boss!)"} @PlayersInRadius{r=44}
    - sound{s=entity.phantom.swoop;v=1.8;p=0.55} @Self
    - effect:particlering{p=dust;color=#C084FC;size=1.9;r=13;points=76;y=0.2} @Self
    - delay 14
    - effect:particlering{p=dust;color=#FFFFFF;size=1.9;r=13;points=76;y=0.25} @Self
    - delay 14
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/morbex_scythe_sweep"} @Self
    - sound{s=entity.player.attack.sweep;v=2.0;p=0.65} @Self
    - effect:particles{p=sweep_attack;a=16;hs=5.0;vs=0.7;s=0.05;y=1.3} @Self
    - effect:particlering{p=soul;r=13;points=72;y=1.0} @Self
    - damage{a=26} @PlayersInCone{a=140;r=13}
"""
    + phase_skills_yaml(
        "blazing_devil", "trip_blazing_devil", "#EA580C", "entity.blaze.ambient",
        "&6&l🔥 [PHASE 2] Blazing Devil — &cHỏa ngục bùng cháy (Kháng Thương IV 2.5s)!",
        "&4&l🔥 [PHASE 3] Blazing Devil — &6CUỒNG NỘ ĐỊA NGỤC (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "grimgar_bugbear", "trip_grimgar_bugbear", "#D97706", "entity.ravager.roar",
        "&6&l🪓 [PHASE 2] Grimgar — &eChiến ý bùng nổ (Kháng Thương IV 2.5s)!",
        "&c&l🪓 [PHASE 3] Grimgar — &6CHIẾN TƯỚNG CUỒNG NỘ (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "blighted_marrow", "trip_blighted_marrow", "#84CC16", "entity.skeleton.ambient",
        "&a&l☣ [PHASE 2] Blighted Marrow — &2Dịch bệnh bùng phát (Kháng Thương IV 2.5s)!",
        "&2&l☣ [PHASE 3] Blighted Marrow — &aCƠN BÃO ÔN DỊCH (Tốc II + Sức Mạnh I)!",
    )
    + phase_skills_yaml(
        "morbex_feared", "trip_morbex_feared", "#9333EA", "entity.evoker.prepare_summon",
        "&5&l💀 [PHASE 2] Morbex — &dLinh hồn gào thét (Kháng Thương IV 2.5s)!",
        "&d&l💀 [PHASE 3] Morbex — &5ĐẾN GIỜ GẶT HỒN (Tốc II + Sức Mạnh I)!",
    )
)


# ---------------------------------------------------------------------------
# GROUP 4D — Mini-Bosses & 3 Separate Witch Sisters + Projectile Trail Helpers
# ---------------------------------------------------------------------------
SKILLS_4D_YML = """# Group 4D — 5-Stage Spec-Compliant Mini-Boss & 3 Separate Witch Sisters Skills + Projectile Trail Helpers

# ==================== 4. FAIR CHALLENGER (Mini T2) ====================
# 4.1 ChallengerRoyalCleave: 6.5s | 5b front arc (not 360!) | 14 DMG | 0.8s (16t)
ChallengerRoyalCleave:
  Cooldown: 6
  Conditions:
    - targetwithin{9}
  Skills:
    - state{mid=trip_fair_challenger;s=skill_royal_cleave;li=2;lo=3} @Self
    - actionmessage{m="&b&l👑 FAIR CHALLENGER — &fTrảm Vương Quyền! &7(Né lùi hoặc vòng sau lưng!)"} @PlayersInRadius{r=32}
    - sound{s=entity.illusioner.cast_spell;v=1.5;p=1.2} @Self
    - effect:particleline{p=dust;color=#6AE4FF;size=1.6;db=0.4;fromOrigin=true;yOffset=1.2} @Target
    - delay 16
    - sound{s=entity.player.attack.sweep;v=1.8;p=1.05} @Self
    - effect:particles{p=sweep_attack;a=10;hs=2.6;vs=0.5;s=0.05;y=1.2} @Self
    - effect:particles{p=snowflake;a=20;hs=2.6;vs=0.6;s=0.06;y=1.1} @Self
    - damage{a=14} @PlayersInCone{a=120;r=5}

# 4.2 ChallengerJudgmentThrust: 10s | 6b narrow locked thrust line | 17 DMG | 0.8s (16t)
ChallengerJudgmentThrust:
  Cooldown: 9
  Conditions:
    - targetwithin{11}
  Skills:
    - state{mid=trip_fair_challenger;s=skill_judgment_thrust;li=2;lo=3} @Self
    - actionmessage{m="&b&l👑 FAIR CHALLENGER — &fĐâm Phán Quyết! &7(Né ngang đường trắng-xanh!)"} @PlayersInRadius{r=34}
    - sound{s=block.amethyst_cluster.hit;v=1.6;p=1.25} @Self
    - skill{s=ChallengerJudgmentThrust_Locked} @TargetLocation

ChallengerJudgmentThrust_Locked:
  Skills:
    - effect:particleline{p=dust;color=#BAE6FD;size=1.7;db=0.35;fromOrigin=true;yOffset=1.25} @Origin
    - delay 16
    - lunge{v=1.8;vy=0.14} @Origin
    - sound{s=entity.player.attack.crit;v=1.8;p=1.2} @Self
    - projectile{v=28;i=1;hR=0.95;vR=1.5;mr=6.5;sb=true;hnp=true;syo=1.25;tyo=1.0;sE=false;onTick=VfxLineIce;onHit=ChallengerJudgmentThrust_Hit} @Origin

ChallengerJudgmentThrust_Hit:
  Skills:
    - damage{a=17} @Target

# ==================== 6. MAGNETRON (Mini T3) ====================
# 6.1 MagnetronMagneticPull: 7.5s | 10b + 6x 3D Converging Iron Shards + bounded pull | 14 DMG | 0.8s (16t)
MagnetronMagneticPull:
  Cooldown: 7
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_magnetron;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&9&l⚡ MAGNETRON — &bLực Hút Từ Trường! &7(Chạy ra rìa vòng 10b!)"} @PlayersInRadius{r=36}
    - sound{s=block.beacon.ambient;v=1.7;p=1.25} @Self
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/magnetron_shards"} @Self
    - effect:particlering{p=dust;color=#3B82F6;size=1.8;r=10;points=60;y=0.2} @Self
    - delay 10
    - pull{v=5.5} @PlayersInRadius{r=10}
    - delay 6
    - sound{s=entity.lightning_bolt.impact;v=1.5;p=1.35} @Self
    - effect:particlesphere{p=electric_spark;r=4.2;a=44;y=1.4} @Self
    - damage{a=14} @PlayersInRadius{r=10}

# 6.2 MagnetronPolarityBeam: 11s | 12b locked electric beam | 18 DMG | 0.8s (16t)
MagnetronPolarityBeam:
  Cooldown: 10
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_magnetron;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&9&l⚡ MAGNETRON — &bTia Phân Cực Sấm Sét! &7(Né ngang trục tia điện 12b!)"} @PlayersInRadius{r=36}
    - sound{s=block.copper_bulb.turn_on;v=1.8;p=0.85} @Self
    - skill{s=MagnetronPolarityBeam_Locked} @TargetLocation

MagnetronPolarityBeam_Locked:
  Skills:
    - effect:particleline{p=dust;color=#60A5FA;size=1.7;db=0.4;fromOrigin=true;yOffset=1.55} @Origin
    - effect:particlering{p=dust;color=#EF4444;size=1.3;r=1.8;points=16;y=1.6} @Self
    - delay 16
    - sound{s=entity.trident.thunder;v=1.5;p=1.4} @Self
    - projectile{v=30;i=1;hR=1.0;vR=1.5;mr=12;sb=true;hnp=true;syo=1.55;tyo=1.0;sE=false;onTick=VfxLineElectric;onHit=MagnetronPolarityBeam_Hit} @Origin

MagnetronPolarityBeam_Hit:
  Skills:
    - effect:particles{p=electric_spark;a=18;hs=0.8;vs=0.8;s=0.1;y=1.0} @Target
    - damage{a=18} @Target

# ==================== 5. FARSEER (Mini T3) ====================
# 5.1 FarseerPsychicBeam: 7s | 14b narrow locked psychic beam | 16 DMG | 0.8s (16t)
FarseerPsychicBeam:
  Cooldown: 6
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_farseer;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&d&l👁 FARSEER — &5Tia Tâm Linh! &7(Né ngang đường ngắm tím 14b!)"} @PlayersInRadius{r=38}
    - sound{s=entity.enderman.stare;v=1.6;p=1.15} @Self
    - skill{s=FarseerPsychicBeam_Locked} @TargetLocation

FarseerPsychicBeam_Locked:
  Skills:
    - effect:particlesphere{p=dust;color=#A855F7;size=1.4;r=1.5;a=20;y=1.9} @Self
    - effect:particleline{p=dust;color=#C084FC;size=1.6;db=0.45;fromOrigin=true;yOffset=1.9} @Origin
    - delay 16
    - sound{s=entity.warden.sonic_boom;v=1.4;p=1.45} @Self
    - projectile{v=30;i=1;hR=0.9;vR=1.5;mr=14;sb=true;hnp=true;syo=1.9;tyo=1.0;sE=false;onTick=VfxLineVoid;onHit=FarseerPsychicBeam_Hit} @Origin

FarseerPsychicBeam_Hit:
  Skills:
    - effect:particles{p=end_rod;a=14;hs=0.7;vs=0.7;s=0.08;y=1.0} @Target
    - damage{a=16} @Target

# 5.2 FarseerMindShatter: 11s | 9b expanding psychic pulse ring | 15 DMG | 0.8s (16t)
FarseerMindShatter:
  Cooldown: 10
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_farseer;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&d&l👁 FARSEER — &5Nghiền Nát Tâm Trí! &7(Rút khỏi vòng sóng 9b!)"} @PlayersInRadius{r=36}
    - sound{s=entity.elder_guardian.curse;v=1.5;p=1.15} @Self
    - effect:particlering{p=dust;color=#E879F9;size=1.8;r=9;points=56;y=0.2} @Self
    - delay 8
    - effect:particlering{p=end_rod;r=9;points=56;y=0.25} @Self
    - delay 8
    - sound{s=block.amethyst_block.break;v=1.8;p=0.8} @Self
    - effect:particlering{p=witch;r=9;points=60;y=0.8} @Self
    - damage{a=15} @PlayersInRadius{r=9}

# ==================== 1. MIMIC (Mini T1) ====================
# 1.1 MimicTongueLash: 5.5s | 6b front sweep arc + 3D Crimson Tongue! | 12 DMG | 0.8s (16t)
MimicTongueLash:
  Cooldown: 5
  Conditions:
    - targetwithin{9}
  Skills:
    - state{mid=trip_mimic;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&6&l📦 MIMIC — &cQuất Lưỡi! &7(Né sang hai bên hoặc lùi khỏi cung 6b!)"} @PlayersInRadius{r=26}
    - sound{s=block.chest.open;v=1.6;p=0.75} @Self
    - effect:particleline{p=dust;color=#BE123C;size=1.6;db=0.4;fromOrigin=true;yOffset=0.85} @Target
    - delay 16
    - command{c="execute positioned <caster.l.x> <caster.l.y> <caster.l.z> rotated <caster.l.yaw> 0 run function trip_monogatari:boss_vfx/mimic_tongue"} @Self
    - sound{s=entity.frog.tongue;v=1.8;p=0.7} @Self
    - effect:particles{p=sweep_attack;a=6;hs=2.2;vs=0.4;s=0.05;y=0.9} @Self
    - damage{a=12} @PlayersInCone{a=100;r=6}

# 1.2 MimicLeapingChomp: 8.5s | 5b target-locked landing circle | 15 DMG | 0.8s (16t)
MimicLeapingChomp:
  Cooldown: 8
  Conditions:
    - targetwithin{10}
  Skills:
    - state{mid=trip_mimic;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&6&l📦 MIMIC — &eNhảy Vồ Ngoạm! &7(Né khỏi vòng đáp 5b!)"} @PlayersInRadius{r=26}
    - sound{s=entity.evoker_fangs.attack;v=1.5;p=0.85} @Self
    - skill{s=MimicLeapingChomp_Locked} @TargetLocation

MimicLeapingChomp_Locked:
  Skills:
    - effect:particlering{p=dust;color=#F59E0B;size=1.7;r=5;points=36;y=0.2} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.7;r=5;points=36;y=0.25} @Origin
    - delay 8
    - leap{v=220} @Origin
    - sound{s=block.chest.close;v=1.8;p=0.65} @Origin
    - effect:particles{p=crit;a=22;hs=2.0;vs=0.6;s=0.08;y=0.6} @Origin
    - damage{a=15} @PlayersNearOrigin{r=5}

# ==================== 3. TAM TỶ PHÙ THỦY (3 Separate Models!) ====================
# 3.2 WitchHexPotion: 6.5s | 12b target-locked 3D Lobbed Splash Potion! | 13 DMG | 0.8s (16t)
WitchHexPotion:
  Cooldown: 6
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_witch_kaidaia;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ TAM TỶ PHÙ THỦY — &aLọ Độc Nguyền! &7(Né khỏi điểm rơi lọ độc 3D!)"} @PlayersInRadius{r=34}
    - sound{s=entity.witch.throw;v=1.6;p=0.85} @Self
    - skill{s=WitchHexPotion_Locked} @TargetLocation

WitchHexPotion_Locked:
  Skills:
    - command{c="execute positioned <origin.x> <origin.y> <origin.z> run function trip_monogatari:boss_vfx/witch_potion_drop"} @Origin
    - effect:particlering{p=dust;color=#84CC16;size=1.7;r=4.5;points=36;y=0.2} @Origin
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.6;r=4.5;points=36;y=0.25} @Origin
    - delay 8
    - sound{s=entity.splash_potion.break;v=1.7;p=0.9} @Origin
    - effect:particles{p=witch;a=32;hs=2.4;vs=0.8;s=0.08;y=0.5} @Origin
    - damage{a=13} @PlayersNearOrigin{r=4.5}

# 3.3 WitchCovenRitual: 11s | 10b ground rune circle + enchant/dragon_breath | 15 DMG | 0.8s (16t)
WitchCovenRitual:
  Cooldown: 10
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_witch_kaidaia;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ TAM TỶ PHÙ THỦY — &dNghi Lễ Hắc Ám! &7(Rời khỏi vòng rune tím 10b!)"} @PlayersInRadius{r=36}
    - sound{s=entity.witch.celebrate;v=1.6;p=0.85} @Self
    - effect:particlering{p=dust;color=#C084FC;size=1.8;r=10;points=64;y=0.2} @Self
    - effect:particles{p=enchant;a=28;hs=3.0;vs=1.2;s=0.1;y=1.0} @Self
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=10;points=64;y=0.25} @Self
    - delay 8
    - sound{s=entity.evoker.cast_spell;v=1.7;p=0.9} @Self
    - effect:particlering{p=dragon_breath;r=10;points=64;y=0.6} @Self
    - damage{a=15} @PlayersInRadius{r=10}

# Malificaia (Middle Sister — Lobbed 3D Hex Potion + Crimson Blood Hex)
MalificaiaBloodHex:
  Cooldown: 6
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_witch_malificaia;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&c&l🔥 MALIFICAIA — &aLọ Độc Huyết Nguyền! &7(Né khỏi điểm rơi lọ 3D!)"} @PlayersInRadius{r=34}
    - sound{s=entity.witch.throw;v=1.6;p=0.8} @Self
    - skill{s=WitchHexPotion_Locked} @TargetLocation

# Sylvanaia (Youngest Sister — Ground Coven Ritual with Soul-Cyan/Purple Runes)
SylvanaiaDeathRitual:
  Cooldown: 10
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_witch_sylvanaia;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&b&l❄ SYLVANAIA — &dNghi Lễ Hắc Ám! &7(Rời khỏi vòng rune 10b!)"} @PlayersInRadius{r=34}
    - sound{s=entity.wither.ambient;v=1.4;p=1.2} @Self
    - effect:particlering{p=dust;color=#22D3EE;size=1.8;r=10;points=64;y=0.2} @Self
    - effect:particles{p=enchant;a=26;hs=3.0;vs=1.2;s=0.1;y=1.0} @Self
    - delay 8
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=10;points=64;y=0.25} @Self
    - delay 8
    - sound{s=entity.evoker.cast_spell;v=1.6;p=0.85} @Self
    - effect:particlering{p=dragon_breath;r=10;points=64;y=0.6} @Self
    - damage{a=15} @PlayersInRadius{r=10}

# ==================== PROJECTILE TRAIL VFX HELPERS (Lightweight 1-particle ticks) ====================
VfxLineGold:
  Skills:
    - effect:particles{p=dust;color=#FDE047;size=1.5;a=2;hs=0.1;vs=0.1;s=0.01} @Origin
    - effect:particles{p=end_rod;a=1;hs=0.05;vs=0.05;s=0.01} @Origin

VfxLineCrimson:
  Skills:
    - effect:particles{p=dust;color=#EF4444;size=1.6;a=2;hs=0.12;vs=0.12;s=0.01} @Origin
    - effect:particles{p=crit;a=1;hs=0.08;vs=0.08;s=0.01} @Origin

VfxLineAmber:
  Skills:
    - effect:particles{p=dust;color=#F59E0B;size=1.7;a=2;hs=0.15;vs=0.15;s=0.01} @Origin

VfxLineIce:
  Skills:
    - effect:particles{p=dust;color=#BAE6FD;size=1.5;a=2;hs=0.1;vs=0.1;s=0.01} @Origin
    - effect:particles{p=snowflake;a=1;hs=0.08;vs=0.08;s=0.01} @Origin

VfxLineElectric:
  Skills:
    - effect:particles{p=dust;color=#60A5FA;size=1.6;a=2;hs=0.12;vs=0.12;s=0.01} @Origin
    - effect:particles{p=electric_spark;a=2;hs=0.1;vs=0.1;s=0.02} @Origin

VfxLineVoid:
  Skills:
    - effect:particles{p=dust;color=#C084FC;size=1.6;a=2;hs=0.12;vs=0.12;s=0.01} @Origin
    - effect:particles{p=dragon_breath;a=1;hs=0.08;vs=0.08;s=0.01} @Origin

VfxLineAtomic:
  Skills:
    - effect:particles{p=dust;color=#4ADE80;size=2.1;a=3;hs=0.18;vs=0.18;s=0.01} @Origin
    - effect:particles{p=happy_villager;a=1;hs=0.15;vs=0.15;s=0.01} @Origin

VfxLineOcean:
  Skills:
    - effect:particles{p=dust;color=#0EA5E9;size=1.9;a=2;hs=0.2;vs=0.2;s=0.01} @Origin
    - effect:particles{p=bubble_pop;a=2;hs=0.2;vs=0.2;s=0.02} @Origin

VfxLineFlame:
  Skills:
    - effect:particles{p=flame;a=3;hs=0.12;vs=0.12;s=0.02} @Origin
    - effect:particles{p=dust;color=#F97316;size=1.5;a=2;hs=0.1;vs=0.1;s=0.01} @Origin
"""


def main() -> int:
    (SKILLS_DIR / "trip_boss_common.yml").write_text(sanitize_yaml_messages(COMMON_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4a.yml").write_text(sanitize_yaml_messages(SKILLS_4A_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4b.yml").write_text(sanitize_yaml_messages(SKILLS_4B_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4c.yml").write_text(sanitize_yaml_messages(SKILLS_4C_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4d.yml").write_text(sanitize_yaml_messages(SKILLS_4D_YML).strip() + "\n", encoding="utf-8")

    # Strict YAML + BetterModel animation + internal skill reference audit!
    bm = load_bm_anims()
    all_skills: set[str] = set()
    docs = []
    for p in sorted(SKILLS_DIR.glob("*.yml")):
        txt = p.read_text(encoding="utf-8")
        doc = yaml.safe_load(txt) or {}
        all_skills |= set(doc.keys())
        docs.append((p, txt, doc))

    bad_states = []
    bad_refs = []
    for p, txt, _ in docs:
        for mid, anim in set(re.findall(r"state\{mid=([A-Za-z0-9_]+);s=([A-Za-z0-9_.\-]+)", txt)):
            if mid not in bm or anim not in bm[mid]:
                bad_states.append((p.name, mid, anim))
        for ref in set(re.findall(r"(?:skill\{s=|onTick=|onHit=|onEnd=)([A-Za-z0-9_]+)", txt)):
            if ref not in all_skills:
                bad_refs.append((p.name, ref))

    if bad_states:
        print("[ERROR] Invalid animation states:", bad_states)
        return 1
    if bad_refs:
        print("[ERROR] Unknown skill refs:", bad_refs)
        return 1

    print(f"[OK] Upgraded all 5 MythicMobs skill files ({len(all_skills)} total entries, 0 bad animations, 0 broken refs!)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
