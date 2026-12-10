#!/usr/bin/env python3
"""
Upgrade all 22 Boss MythicMobs skills with signature, unmistakable particle telegraphs,
geometry-shaped warning cues (line/ring/orbital/sphere), Actionbar skill callouts,
elemental status effects, physical movement (leap/lunge/pull), and exact animation
states matched to the 22 new 256x256 Boss models!
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
SKILLS_DIR = ROOT / "plugin-config" / "MythicMobs" / "Skills"
BM_DIR = ROOT / "plugin-config" / "BetterModel" / "models"


def load_bm_anims() -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for p in BM_DIR.glob("*.bbmodel"):
        d = json.loads(p.read_text(encoding="utf-8"))
        out[p.stem] = {a.get("name", "") for a in d.get("animations", [])}
    return out


def phase_skills_yaml(
    key: str,
    mid: str,
    boss_name: str,
    color_hex: str,
    sec_hex: str,
    particle: str,
    p2_sound: str,
    p3_sound: str,
    p2_cry: str,
    p3_cry: str,
) -> str:
    return f"""
TripPhase2Shift_{key}:
  Cooldown: 9999
  Skills:
    - state{{mid={mid};s=phase_enrage;li=2;lo=4}} @Self
    - sound{{s={p2_sound};v=1.8;p=0.85}} @Self
    - effect:particlesphere{{p=dust;color={color_hex};size=1.8;r=4.2;a=48;y=1.8}} @Self
    - effect:particlering{{p=dust;color={sec_hex};size=1.6;r=6;points=40;y=0.3}} @Self
    - effect:particles{{p={particle};a=45;hs=2.5;vs=1.8;s=0.14;y=1.4}} @Self
    - potion{{t=SPEED;d=240;l=0}} @Self
    - potion{{t=STRENGTH;d=240;l=0}} @Self
    - message{{m="{p2_cry}"}} @PlayersInRadius{{r=48}}

TripPhase3Enrage_{key}:
  Cooldown: 9999
  Skills:
    - state{{mid={mid};s=phase_enrage;li=2;lo=4}} @Self
    - sound{{s={p3_sound};v=2.0;p=0.65}} @Self
    - effect:lightning @Self
    - effect:particlesphere{{p=dust;color={color_hex};size=2.0;r=5.2;a=64;y=2.0}} @Self
    - effect:particlering{{p=dust;color={sec_hex};size=1.8;r=8;points=56;y=0.35}} @Self
    - effect:particleorbital{{p={particle};r=4.5;points=22;t=40;i=1;oy=1.4}} @Self
    - potion{{t=SPEED;d=360;l=1}} @Self
    - potion{{t=STRENGTH;d=360;l=1}} @Self
    - throw{{v=0.9;vy=0.45}} @PlayersInRadius{{r=7}}
    - message{{m="{p3_cry}"}} @PlayersInRadius{{r=56}}
""".lstrip("\n")


COMMON_YML = """# Common cinematic announcements & Coven multi-sister summoning (22 Boss Models)
TripBossDeathAnnounce:
  Skills:
    - sound{s=ui.toast.challenge_complete;v=1.3;p=1.0} @PlayersInRadius{r=48}
    - effect:particlesphere{p=dust;color=#FDE047;size=1.6;r=3.5;a=40;y=1.5} @Self
    - effect:particles{p=totem_of_undying;a=65;hs=2.2;vs=2.2;s=0.22;y=1.4} @Self
    - message{m="&6&l✦ [TRIP BOSS] &eMột Boss 3D huyền thoại vừa bị hạ gục! Chiến Lợi Phẩm & Ấn Ký Rèn đang rơi xuống..."} @PlayersInRadius{r=56}

WitchSummonSisters:
  Cooldown: 9999
  Skills:
    - effect:particlering{p=dust;color=#C084FC;size=1.7;r=4.5;points=36;y=0.25} @Self
    - effect:particlering{p=dust;color=#EF4444;size=1.5;r=3.2;points=28;y=0.45} @Self
    - effect:particlering{p=dust;color=#22D3EE;size=1.5;r=2.0;points=20;y=0.65} @Self
    - summon{type=TRIP_BOSS_WITCH_MALIFICAIA;amount=1;radius=3} @Self
    - summon{type=TRIP_BOSS_WITCH_SYLVANAIA;amount=1;radius=3} @Self
    - sound{s=entity.witch.celebrate;v=1.6;p=0.82} @Self
    - effect:particles{p=witch;a=40;hs=2.5;vs=1.5;s=0.1;y=1.2} @Self
    - message{m="&5&l✦ [TAM TỶ PHÙ THỦY] &dKaidaia (Hỗn Mang)&7, &cMalificaia (Huyết Hỏa) &7& &bSylvanaia (Tử Linh) &7đã cùng hiện thân!"} @PlayersInRadius{r=48}
"""


SKILLS_4A_YML = (
    """# Group 4A — Signature Readable Boss Skills (Redstone Golem, Mega Knight, Shogun Holy Blade, Royal Guard, The Immortal)
# Every skill uses a distinct 3-stage telegraph matching the NEW 256x256 model's anatomy & emissive palette!

# ==================== 1. REDSTONE GOLEM (Glowing Redstone Core + Orbiting Rocks) ====================
RedstoneSlam:
  Cooldown: 5
  Conditions:
    - targetwithin{12}
  Skills:
    - state{mid=trip_redstone_golem;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&c&l☢ REDSTONE GOLEM: &eGiáng Quyền Lõi Lò! &7(Né khỏi vòng đỏ!)"} @PlayersInRadius{r=32}
    - sound{s=block.beacon.power_select;v=1.5;p=0.65} @Self
    - effect:particlering{p=dust;color=#FF2222;size=1.8;r=7.5;points=48;y=0.25} @Self
    - effect:particlering{p=flame;r=4.2;points=28;y=0.35} @Self
    - delay 10
    - effect:particlering{p=dust;color=#FF6B00;size=2.0;r=7.5;points=56;y=0.3} @Self
    - delay 10
    - sound{s=entity.generic.explode;v=1.8;p=0.8} @Self
    - effect:particles{p=explosion;a=8;hs=3.0;vs=0.8;s=0.05;y=0.6} @Self
    - effect:particles{p=lava;a=36;hs=4.5;vs=1.4;s=0.15;y=0.8} @Self
    - effect:particlering{p=dust;color=#FF1111;size=2.0;r=7.5;points=60;y=0.5} @Self
    - damage{a=18} @PlayersInRadius{r=7.5}
    - throw{v=0.95;vy=0.55} @PlayersInRadius{r=7.5}
    - ignite{ticks=50} @PlayersInRadius{r=7.5}

RedstoneMineField:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_redstone_golem;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&c&l☢ REDSTONE GOLEM: &6Bãi Mìn Đá Redstone! &7(Sóng nổ 3 tầng!)"} @PlayersInRadius{r=36}
    - sound{s=block.piston.extend;v=1.6;p=0.6} @Self
    - effect:particleorbital{p=dust;color=#FF3B30;size=1.8;r=3.8;points=18;t=22;i=1;oy=1.8} @Self
    - effect:particlering{p=dust;color=#FF3B30;size=1.5;r=5;points=32;y=0.2} @Self
    - effect:particlering{p=dust;color=#FF8800;size=1.5;r=9;points=48;y=0.2} @Self
    - delay 22
    - sound{s=entity.tnt.primed;v=1.6;p=1.2} @Self
    - effect:particlering{p=flame;r=5;points=40;y=0.4} @Self
    - effect:particles{p=explosion;a=6;hs=3.2;vs=0.6;s=0.05;y=0.5} @Self
    - damage{a=14} @PlayersInRadius{r=5.5}
    - delay 10
    - sound{s=entity.generic.explode;v=1.7;p=0.95} @Self
    - effect:particlering{p=flame;r=9;points=60;y=0.5} @Self
    - effect:particles{p=lava;a=32;hs=6.0;vs=1.2;s=0.14;y=0.5} @Self
    - damage{a=15} @PlayersInRadius{r=9.5}
    - throw{v=0.7;vy=0.4} @PlayersInRadius{r=9.5}

RedstoneOverload:
  Cooldown: 10
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_redstone_golem;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&4&l☢ REDSTONE GOLEM: &cQUÁ TẢI LÒ PHẢN ỨNG! &7(Lùi xa >12 block!)"} @PlayersInRadius{r=40}
    - sound{s=entity.warden.sonic_charge;v=1.6;p=0.75} @Self
    - effect:particlesphere{p=dust;color=#FF1E00;size=2.0;r=3.6;a=48;y=2.2} @Self
    - effect:particlering{p=dust;color=#FF2222;size=1.9;r=12;points=72;y=0.25} @Self
    - delay 24
    - sound{s=entity.generic.explode;v=2.0;p=0.6} @Self
    - effect:particles{p=explosion_emitter;a=3;hs=3.0;vs=1.2;s=0.05;y=1.0} @Self
    - effect:particlering{p=flame;r=6;points=48;y=0.6} @Self
    - effect:particlering{p=lava;r=12;points=72;y=0.6} @Self
    - damage{a=22} @PlayersInRadius{r=12}
    - throw{v=1.2;vy=0.6} @PlayersInRadius{r=12}
    - ignite{ticks=80} @PlayersInRadius{r=12}

# ==================== 2. MEGA KNIGHT (Armored Behemoth + Dual Spiked Mace Gauntlets) ====================
MegaLeapSlam:
  Cooldown: 5
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_mega_knight;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&6&l⚔ MEGA KNIGHT: &eNhảy Nghiền Song Chùy! &7(Chạy khỏi điểm rơi!)"} @PlayersInRadius{r=34}
    - sound{s=entity.ravager.roar;v=1.5;p=0.8} @Self
    - effect:particlering{p=dust;color=#F59E0B;size=1.8;r=6.5;points=44;y=0.25} @Target
    - effect:particleline{p=dust;color=#F59E0B;size=1.4;db=0.55;fromOrigin=true;yOffset=1.8} @Target
    - delay 16
    - leap{v=270} @Target
    - sound{s=entity.iron_golem.attack;v=1.8;p=0.65} @Self
    - delay 10
    - sound{s=entity.generic.explode;v=1.8;p=0.75} @Self
    - effect:particlering{p=dust;color=#D97706;size=2.0;r=7;points=56;y=0.4} @Self
    - effect:particles{p=explosion;a=6;hs=3.2;vs=0.6;s=0.05;y=0.4} @Self
    - effect:particles{p=campfire_cosy_smoke;a=28;hs=4.0;vs=0.8;s=0.08;y=0.3} @Self
    - damage{a=17} @PlayersInRadius{r=7}
    - throw{v=0.9;vy=0.55} @PlayersInRadius{r=7}
    - potion{t=SLOWNESS;d=40;l=1} @PlayersInRadius{r=7}

MegaIronCharge:
  Cooldown: 6
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_mega_knight;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&6&l⚔ MEGA KNIGHT: &eXung Phong Thiết Giáp! &7(Né ngang đường thẳng!)"} @PlayersInRadius{r=34}
    - sound{s=block.anvil.place;v=1.5;p=0.75} @Self
    - effect:particleline{p=dust;color=#FBBF24;size=1.8;db=0.4;fromOrigin=true;yOffset=1.2} @Target
    - effect:particles{p=crit;a=20;hs=1.2;vs=1.2;s=0.1;y=1.2} @Self
    - delay 16
    - lunge{v=1.8;vy=0.25} @Target
    - sound{s=entity.ravager.attack;v=1.8;p=0.85} @Self
    - effect:particleline{p=flame;db=0.45;fromOrigin=true;yOffset=1.2} @Target
    - damage{a=15} @PlayersInRadius{r=5.5}
    - throw{v=1.1;vy=0.45} @PlayersInRadius{r=5.5}
    - delay 8
    - damage{a=14} @PlayersInRadius{r=5.5}
    - throw{v=1.0;vy=0.4} @PlayersInRadius{r=5.5}

MegaQuakeCombo:
  Cooldown: 10
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_mega_knight;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&e&l⚔ MEGA KNIGHT: &cĐỊA CHẤN 3 NHỊP! &7(Nhảy & lùi xa!)"} @PlayersInRadius{r=38}
    - sound{s=entity.ravager.roar;v=1.8;p=0.65} @Self
    - effect:particlering{p=dust;color=#F59E0B;size=1.9;r=5;points=36;y=0.3} @Self
    - delay 16
    - sound{s=entity.generic.explode;v=1.6;p=0.9} @Self
    - effect:particlering{p=dust;color=#F59E0B;size=2.0;r=5.5;points=44;y=0.4} @Self
    - damage{a=13} @PlayersInRadius{r=5.5}
    - delay 12
    - sound{s=entity.generic.explode;v=1.8;p=0.8} @Self
    - effect:particlering{p=dust;color=#EA580C;size=2.0;r=8.5;points=56;y=0.4} @Self
    - damage{a=15} @PlayersInRadius{r=8.5}
    - delay 12
    - sound{s=entity.generic.explode;v=2.0;p=0.65} @Self
    - effect:particlering{p=flame;r=11.5;points=72;y=0.5} @Self
    - effect:particles{p=explosion;a=8;hs=5.0;vs=0.8;s=0.06;y=0.5} @Self
    - damage{a=18} @PlayersInRadius{r=11.5}
    - throw{v=1.1;vy=0.6} @PlayersInRadius{r=11.5}

# ==================== 3. SHOGUN — HOLY BLADE (NEW Radiant Gold-White Divine Samurai!) ====================
ShogunIaidoDash:
  Cooldown: 4
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_master_samurai;s=divine_judgment;li=2;lo=3} @Self
    - actionmessage{m="&e&l✦ SHOGUN THÁNH KIẾM: &fThánh Phán Đoạn Không! &7(Né ngang vệt kiếm vàng!)"} @PlayersInRadius{r=36}
    - sound{s=block.amethyst_block.chime;v=1.8;p=1.35} @Self
    - effect:particleline{p=dust;color=#FDE047;size=1.8;db=0.35;fromOrigin=true;yOffset=1.4} @Target
    - effect:particleline{p=end_rod;db=0.7;fromOrigin=true;yOffset=1.4} @Target
    - delay 15
    - lunge{v=2.1;vy=0.18} @Target
    - sound{s=entity.player.attack.sweep;v=2.0;p=1.3} @Self
    - effect:lightning @Target
    - effect:particles{p=sweep_attack;a=8;hs=2.5;vs=0.6;s=0.05;y=1.2} @Target
    - effect:particles{p=end_rod;a=32;hs=2.4;vs=1.4;s=0.15;y=1.2} @Target
    - damage{a=18} @PlayersInRadius{r=6.5}
    - potion{t=GLOWING;d=60;l=0} @PlayersInRadius{r=6.5}

ShogunParryCounter:
  Cooldown: 6
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_master_samurai;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&e&l✦ SHOGUN THÁNH KIẾM: &fThánh Thuẫn Phản Trảm! &7(Đang tụ quang phản đòn!)"} @PlayersInRadius{r=34}
    - sound{s=item.shield.block;v=1.8;p=1.2} @Self
    - potion{t=RESISTANCE;d=24;l=2} @Self
    - effect:particlesphere{p=dust;color=#FEF08A;size=1.6;r=2.8;a=36;y=1.5} @Self
    - effect:particlering{p=end_rod;r=8.5;points=48;y=0.35} @Self
    - delay 20
    - sound{s=entity.trident.thunder;v=1.6;p=1.25} @Self
    - effect:particlering{p=dust;color=#FACC15;size=2.0;r=8.5;points=64;y=1.1} @Self
    - effect:particles{p=sweep_attack;a=14;hs=4.5;vs=0.8;s=0.05;y=1.2} @Self
    - effect:particles{p=end_rod;a=36;hs=4.5;vs=1.2;s=0.18;y=1.2} @Self
    - damage{a=19} @PlayersInRadius{r=8.5}
    - throw{v=1.0;vy=0.4} @PlayersInRadius{r=8.5}

ShogunCrimsonStorm:
  Cooldown: 10
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_master_samurai;s=blade_storm;li=2;lo=4} @Self
    - actionmessage{m="&6&l✦ SHOGUN THÁNH KIẾM: &eVŨ BÃO THÁNH KIẾM! &7(Lốc kiếm 3 tầng — chạy xa!)"} @PlayersInRadius{r=40}
    - sound{s=block.beacon.activate;v=1.8;p=1.3} @Self
    - effect:particleorbital{p=dust;color=#FDE047;size=1.8;r=6.0;points=26;t=22;i=1;oy=1.3} @Self
    - effect:particlering{p=end_rod;r=11;points=64;y=0.3} @Self
    - delay 20
    - sound{s=entity.player.attack.sweep;v=2.0;p=0.9} @Self
    - effect:particles{p=sweep_attack;a=16;hs=5.0;vs=1.2;s=0.06;y=1.2} @Self
    - effect:particlering{p=dust;color=#FFFFFF;size=1.8;r=7;points=48;y=1.2} @Self
    - damage{a=14} @PlayersInRadius{r=7.5}
    - delay 10
    - sound{s=entity.player.attack.sweep;v=2.0;p=1.15} @Self
    - effect:particles{p=sweep_attack;a=20;hs=6.5;vs=1.4;s=0.06;y=1.4} @Self
    - effect:particlering{p=dust;color=#FDE047;size=2.0;r=11;points=72;y=1.2} @Self
    - effect:lightning @Target
    - damage{a=18} @PlayersInRadius{r=11}
    - throw{v=1.0;vy=0.45} @PlayersInRadius{r=11}

# ==================== 4. ROYAL GUARD (Golden-Crested Tower Shield + Halberd) ====================
GuardSpearThrust:
  Cooldown: 4
  Conditions:
    - targetwithin{12}
  Skills:
    - state{mid=trip_royal_guard;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&e&l🛡 ROYAL GUARD: &6Đột Kích Trường Thương! &7(Né ngang!)"} @PlayersInRadius{r=28}
    - sound{s=item.trident.throw;v=1.5;p=0.85} @Self
    - effect:particleline{p=dust;color=#FACC15;size=1.6;db=0.4;fromOrigin=true;yOffset=1.3} @Target
    - delay 15
    - lunge{v=1.5;vy=0.15} @Target
    - sound{s=entity.player.attack.crit;v=1.7;p=1.05} @Self
    - effect:particleline{p=crit;db=0.45;fromOrigin=true;yOffset=1.3} @Target
    - damage{a=14} @PlayersInRadius{r=5.5}
    - throw{v=0.8;vy=0.25} @PlayersInRadius{r=5.5}

GuardPhalanxWall:
  Cooldown: 7
  Conditions:
    - targetwithin{11}
  Skills:
    - state{mid=trip_royal_guard;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&e&l🛡 ROYAL GUARD: &6Đại Khiên Phản Chấn! &7(Lùi khỏi vòng vàng!)"} @PlayersInRadius{r=28}
    - sound{s=item.shield.block;v=1.6;p=0.8} @Self
    - potion{t=RESISTANCE;d=30;l=1} @Self
    - effect:particlesphere{p=dust;color=#FBBF24;size=1.5;r=2.5;a=32;y=1.3} @Self
    - effect:particlering{p=dust;color=#FACC15;size=1.6;r=6.5;points=40;y=0.3} @Self
    - delay 18
    - sound{s=block.anvil.land;v=1.6;p=0.9} @Self
    - effect:particlering{p=wax_on;r=6.5;points=48;y=0.8} @Self
    - damage{a=14} @PlayersInRadius{r=6.5}
    - throw{v=1.1;vy=0.45} @PlayersInRadius{r=6.5}
    - potion{t=SLOWNESS;d=40;l=1} @PlayersInRadius{r=6.5}

# ==================== 5. THE IMMORTAL (Spectral Emerald Lich + Necromancy) ====================
ImmortalBurrowAmbush:
  Cooldown: 5
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_the_immortal;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&2&l☠ THE IMMORTAL: &aU Hồn Đột Kích! &7(Né tia linh hồn xanh!)"} @PlayersInRadius{r=34}
    - sound{s=entity.phantom.swoop;v=1.6;p=0.7} @Self
    - effect:particles{p=soul_fire_flame;a=30;hs=1.4;vs=1.6;s=0.08;y=1.2} @Self
    - effect:particleline{p=dust;color=#22C55E;size=1.6;db=0.45;fromOrigin=true;yOffset=1.2} @Target
    - delay 16
    - lunge{v=1.75;vy=0.25} @Target
    - sound{s=entity.wither.shoot;v=1.6;p=0.85} @Self
    - effect:particlering{p=soul_fire_flame;r=6;points=40;y=0.5} @Self
    - damage{a=15} @PlayersInRadius{r=6}
    - potion{t=WITHER;d=80;l=0} @PlayersInRadius{r=6}

ImmortalSoulBite:
  Cooldown: 6
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_the_immortal;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&2&l☠ THE IMMORTAL: &aTử Hồn Hấp Tinh! &7(Đang rút sinh lực!)"} @PlayersInRadius{r=34}
    - sound{s=entity.evoker.prepare_attack;v=1.6;p=0.8} @Self
    - effect:particleline{p=dust;color=#4ADE80;size=1.8;db=0.35;fromOrigin=true;yOffset=1.4} @Target
    - effect:particles{p=soul;a=18;hs=1.2;vs=1.2;s=0.06;y=1.2} @Target
    - delay 16
    - sound{s=entity.wither.hurt;v=1.6;p=1.15} @Self
    - effect:particleline{p=soul_fire_flame;db=0.4;fromOrigin=true;yOffset=1.4} @Target
    - damage{a=16} @PlayersInRadius{r=7}
    - heal{a=28} @Self
    - potion{t=WEAKNESS;d=80;l=0} @PlayersInRadius{r=7}

ImmortalUndyingSurge:
  Cooldown: 11
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_the_immortal;s=skill_necromancy;li=2;lo=4} @Self
    - actionmessage{m="&a&l☠ THE IMMORTAL: &2TỬ LINH TRIỆU HỒN! &7(Nổ pháp trận & hồi sinh lực!)"} @PlayersInRadius{r=40}
    - sound{s=entity.wither.spawn;v=1.4;p=1.1} @Self
    - effect:particleorbital{p=dust;color=#22C55E;size=1.8;r=6.5;points=26;t=22;i=1;oy=0.8} @Self
    - effect:particlering{p=soul_fire_flame;r=10;points=60;y=0.35} @Self
    - delay 22
    - sound{s=entity.wither.break_block;v=1.8;p=0.8} @Self
    - effect:particlesphere{p=soul;r=5.0;a=50;y=1.5} @Self
    - effect:particlering{p=dust;color=#4ADE80;size=2.0;r=10;points=64;y=0.6} @Self
    - damage{a=20} @PlayersInRadius{r=10}
    - heal{a=55} @Self
    - potion{t=WITHER;d=100;l=1} @PlayersInRadius{r=10}
"""
    + phase_skills_yaml(
        "redstone_golem", "trip_redstone_golem", "Redstone Golem",
        "#FF2222", "#FF8800", "lava",
        "block.beacon.activate", "entity.generic.explode",
        "&c&l☢ [PHASE 2] Redstone Golem: &6Lõi lò Redstone rực sáng — tốc độ & nhiệt năng tăng vọt!",
        "&4&l☢ [CUỒNG NỘ PHASE 3] Redstone Golem: &cLÒ PHẢN ỨNG SẮP QUÁ TẢI!",
    )
    + phase_skills_yaml(
        "mega_knight", "trip_mega_knight", "Mega Knight",
        "#F59E0B", "#94A3B8", "crit",
        "entity.ravager.roar", "entity.ender_dragon.growl",
        "&6&l⚔ [PHASE 2] Mega Knight: &eSong chùy thiết giáp rực cháy — chuẩn bị đón địa chấn!",
        "&c&l⚔ [CUỒNG NỘ PHASE 3] Mega Knight: &6KHÔNG AI CẢN NỔI CƠN BÃO THÉP!",
    )
    + phase_skills_yaml(
        "master_samurai", "trip_master_samurai", "Shogun — Thánh Kiếm",
        "#FDE047", "#FFFFFF", "end_rod",
        "block.amethyst_block.chime", "entity.trident.thunder",
        "&e&l✦ [PHASE 2] Shogun — Thánh Kiếm: &fThánh Quang thức tỉnh — kiếm tốc vượt ngưỡng!",
        "&6&l✦ [CUỒNG NỘ PHASE 3] Shogun — Thánh Kiếm: &eTHÁNH PHÁN GIÁNG LÂM!",
    )
    + phase_skills_yaml(
        "the_immortal", "trip_the_immortal", "The Immortal",
        "#22C55E", "#A3E635", "soul_fire_flame",
        "entity.wither.ambient", "entity.wither.spawn",
        "&2&l☠ [PHASE 2] The Immortal: &aNgọn lửa bất tử bùng lên — tử khí lan tràn!",
        "&a&l☠ [CUỒNG NỘ PHASE 3] The Immortal: &2BẤT TỬ KHÔNG BAO GIỜ GỤC NGÃ!",
    )
)


SKILLS_4B_YML = (
    """# Group 4B — Signature Readable World Boss Skills (Void Worm, Warped Mosco, The Forsaken, Tremorzilla, Hullbreaker, Luxtructosaurus)
# Uses each NEW 256x256 World Boss model's real custom animations & unmistakable elemental particle telegraphs!

# ==================== 6. VOID WORM (Colossal End Serpent + Orbiting Void Crystals) ====================
VoidWormBeam:
  Cooldown: 5
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_void_worm;s=skill_void_beam;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ VOID WORM: &dChùm Tia Hư Vô Xuyên Không! &7(Né ngang đường tia tím!)"} @PlayersInRadius{r=48}
    - sound{s=entity.ender_dragon.shoot;v=1.8;p=0.65} @Self
    - effect:particleline{p=dust;color=#C084FC;size=2.0;db=0.45;fromOrigin=true;yOffset=2.2} @Target
    - effect:particlesphere{p=dragon_breath;r=2.8;a=36;y=2.2} @Self
    - delay 18
    - sound{s=entity.warden.sonic_boom;v=1.8;p=1.25} @Self
    - effect:particleline{p=dragon_breath;db=0.4;fromOrigin=true;yOffset=2.2} @Target
    - effect:particleline{p=end_rod;db=0.6;fromOrigin=true;yOffset=2.2} @Target
    - damage{a=20} @PlayersInRadius{r=16}
    - potion{t=LEVITATION;d=25;l=1} @PlayersInRadius{r=16}
    - delay 8
    - effect:particleline{p=dust;color=#E879F9;size=2.2;db=0.4;fromOrigin=true;yOffset=2.2} @Target
    - damage{a=12} @PlayersInRadius{r=12}

VoidWormCoilCrush:
  Cooldown: 7
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_void_worm;s=void_crystal_volley;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ VOID WORM: &dXoáy Pha Lê Cuộn Siết! &7(Lực hút hư vô — phá tầm!)"} @PlayersInRadius{r=48}
    - sound{s=block.end_portal.spawn;v=1.4;p=1.3} @Self
    - effect:particleorbital{p=dust;color=#A855F7;size=1.9;r=9.5;points=32;t=22;i=1;oy=1.5} @Self
    - effect:particlering{p=portal;r=11;points=64;y=0.5} @Self
    - delay 16
    - state{mid=trip_void_worm;s=body_coil;li=2;lo=3} @Self
    - pull{v=8} @PlayersInRadius{r=12}
    - delay 6
    - sound{s=entity.enderman.scream;v=1.8;p=0.7} @Self
    - effect:particlesphere{p=dragon_breath;r=6.5;a=60;y=1.6} @Self
    - damage{a=22} @PlayersInRadius{r=10}
    - throw{v=1.1;vy=0.55} @PlayersInRadius{r=10}

VoidWormRiftCollapse:
  Cooldown: 12
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_void_worm;s=portal_travel;li=2;lo=4} @Self
    - actionmessage{m="&d&l✦ VOID WORM: &5SỤP ĐỔ KHE NỨT THỰC TẠI! &7(Tránh tâm cổng tím!)"} @PlayersInRadius{r=54}
    - sound{s=block.end_portal.spawn;v=1.8;p=0.7} @Self
    - effect:particlesphere{p=dust;color=#D946EF;size=2.2;r=5.5;a=64;y=2.2} @Self
    - effect:particlering{p=dragon_breath;r=14;points=80;y=0.4} @Self
    - delay 24
    - state{mid=trip_void_worm;s=body_split_preparation;li=2;lo=4} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.6} @Self
    - effect:lightning @Target
    - effect:particlering{p=dust;color=#C084FC;size=2.2;r=8;points=56;y=1.0} @Self
    - effect:particlering{p=end_rod;r=14;points=80;y=1.0} @Self
    - damage{a=26} @PlayersInRadius{r=14}
    - potion{t=LEVITATION;d=40;l=2} @PlayersInRadius{r=14}
    - potion{t=DARKNESS;d=60;l=0} @PlayersInRadius{r=14}

# ==================== 7. WARPED MOSCO (Giant Crimson-Teal Warped Mosquito Demon) ====================
MoscoPounceSlam:
  Cooldown: 5
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_warped_mosco;s=dive_attack;li=2;lo=3} @Self
    - actionmessage{m="&3&l🩸 WARPED MOSCO: &cBổ Nhào Hút Huyết! &7(Né khỏi vòng huyết-ngọc!)"} @PlayersInRadius{r=40}
    - sound{s=entity.bee.sting;v=1.8;p=0.55} @Self
    - effect:particlering{p=dust;color=#14B8A6;size=1.8;r=7.5;points=48;y=0.3} @Target
    - effect:particlering{p=dust;color=#EF4444;size=1.6;r=4.0;points=28;y=0.45} @Target
    - delay 16
    - leap{v=265} @Target
    - sound{s=entity.hoglin.attack;v=1.8;p=0.75} @Self
    - delay 8
    - effect:particles{p=crimson_spore;a=45;hs=4.0;vs=1.4;s=0.14;y=0.8} @Self
    - effect:particles{p=warped_spore;a=35;hs=4.0;vs=1.4;s=0.14;y=0.8} @Self
    - damage{a=18} @PlayersInRadius{r=7.5}
    - heal{a=35} @Self
    - potion{t=POISON;d=80;l=1} @PlayersInRadius{r=7.5}

MoscoHemolymphSpray:
  Cooldown: 6
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_warped_mosco;s=proboscis_stab;li=2;lo=3} @Self
    - actionmessage{m="&c&l🩸 WARPED MOSCO: &4Phun Huyết Tương Độc! &7(Né ngang tia máu đỏ!)"} @PlayersInRadius{r=40}
    - sound{s=entity.llama.spit;v=1.8;p=0.5} @Self
    - effect:particleline{p=dust;color=#DC2626;size=2.0;db=0.4;fromOrigin=true;yOffset=1.8} @Target
    - delay 16
    - sound{s=entity.blaze.shoot;v=1.7;p=0.85} @Self
    - effect:particleline{p=crimson_spore;db=0.35;fromOrigin=true;yOffset=1.8} @Target
    - effect:particles{p=dust;color=#EF4444;size=1.8;a=42;hs=3.5;vs=1.2;s=0.12;y=1.2} @Target
    - damage{a=19} @PlayersInRadius{r=11}
    - potion{t=WITHER;d=80;l=0} @PlayersInRadius{r=11}
    - potion{t=HUNGER;d=120;l=1} @PlayersInRadius{r=11}

MoscoBloodFrenzy:
  Cooldown: 11
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_warped_mosco;s=blood_burst;li=2;lo=4} @Self
    - actionmessage{m="&4&l🩸 WARPED MOSCO: &cBẠO HUYẾT CUỒNG PHONG! &7(Đập cánh 2 đợt — lùi xa!)"} @PlayersInRadius{r=44}
    - sound{s=entity.ender_dragon.flap;v=2.0;p=0.75} @Self
    - effect:particleorbital{p=dust;color=#EF4444;size=1.9;r=7.0;points=28;t=22;i=1;oy=1.6} @Self
    - effect:particlering{p=dust;color=#14B8A6;size=1.8;r=12;points=64;y=0.35} @Self
    - delay 20
    - state{mid=trip_warped_mosco;s=wing_slam;li=2;lo=3} @Self
    - sound{s=entity.generic.explode;v=1.8;p=0.9} @Self
    - effect:particlering{p=crimson_spore;r=8;points=56;y=1.0} @Self
    - damage{a=16} @PlayersInRadius{r=8}
    - heal{a=40} @Self
    - delay 10
    - effect:particlering{p=dust;color=#DC2626;size=2.0;r=12.5;points=76;y=1.0} @Self
    - damage{a=18} @PlayersInRadius{r=12.5}
    - throw{v=1.1;vy=0.5} @PlayersInRadius{r=12.5}
    - potion{t=POISON;d=100;l=1} @PlayersInRadius{r=12.5}

# ==================== 8. THE FORSAKEN (Winged Deep-Dark Sculk Horror + Floating Void Shards) ====================
ForsakenSonicScreech:
  Cooldown: 5
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_forsaken;s=skill_sonic_screech;li=2;lo=3} @Self
    - actionmessage{m="&3&l👁 THE FORSAKEN: &bTiếng Gầm Sóng Âm Sculk! &7(Né ngang chùm sóng xanh!)"} @PlayersInRadius{r=44}
    - sound{s=entity.warden.sonic_charge;v=1.8;p=0.95} @Self
    - effect:particleline{p=dust;color=#06B6D4;size=1.9;db=0.45;fromOrigin=true;yOffset=2.0} @Target
    - effect:particles{p=sculk_soul;a=28;hs=1.6;vs=1.6;s=0.08;y=1.8} @Self
    - delay 20
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.9} @Self
    - effect:particleline{p=sonic_boom;db=1.3;fromOrigin=true;yOffset=2.0} @Target
    - effect:particleline{p=sculk_soul;db=0.5;fromOrigin=true;yOffset=2.0} @Target
    - damage{a=22} @PlayersInRadius{r=14}
    - throw{v=0.9;vy=0.35} @PlayersInRadius{r=14}
    - potion{t=DARKNESS;d=70;l=0} @PlayersInRadius{r=14}

ForsakenShadowPounce:
  Cooldown: 6
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_forsaken;s=fly;li=2;lo=3} @Self
    - actionmessage{m="&9&l👁 THE FORSAKEN: &3Hư Ảnh Vồ Mồi! &7(Chuẩn bị giơ khiên!)"} @PlayersInRadius{r=40}
    - sound{s=entity.warden.roar;v=1.6;p=1.15} @Self
    - effect:particlesphere{p=dust;color=#1E1B4B;size=1.8;r=3.2;a=40;y=1.8} @Self
    - potion{t=DARKNESS;d=50;l=0} @PlayersInRadius{r=14}
    - delay 16
    - state{mid=trip_forsaken;s=skill_2;li=2;lo=3} @Self
    - lunge{v=1.9;vy=0.3} @Target
    - sound{s=entity.phantom.bite;v=1.8;p=0.65} @Self
    - effect:particlering{p=sculk_soul;r=7.5;points=48;y=0.6} @Self
    - damage{a=19} @PlayersInRadius{r=7.5}
    - potion{t=WEAKNESS;d=80;l=0} @PlayersInRadius{r=7.5}

ForsakenAbyssalDarkness:
  Cooldown: 11
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_forsaken;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&b&l👁 THE FORSAKEN: &3VỰC THẲM CÂM LẶNG! &7(Sóng âm 360° — chạy xa!)"} @PlayersInRadius{r=48}
    - sound{s=entity.warden.angry;v=2.0;p=0.7} @Self
    - effect:particlesphere{p=dust;color=#0891B2;size=2.0;r=4.8;a=56;y=2.0} @Self
    - effect:particlering{p=sculk_soul;r=13;points=72;y=0.4} @Self
    - delay 24
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.75} @Self
    - effect:particlering{p=sonic_boom;r=6.5;points=14;y=1.4} @Self
    - effect:particlering{p=dust;color=#06B6D4;size=2.2;r=13;points=80;y=1.0} @Self
    - damage{a=24} @PlayersInRadius{r=13}
    - throw{v=1.1;vy=0.45} @PlayersInRadius{r=13}
    - potion{t=DARKNESS;d=120;l=0} @PlayersInRadius{r=13}

# ==================== 9. TREMORZILLA (Atomic Godzilla Kaiju + Glowing Neon-Green Dorsal Plates!) ====================
TremorAtomicBreath:
  Cooldown: 6
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_tremorzilla;s=atomic_charge;li=2;lo=4} @Self
    - actionmessage{m="&a&l☢ TREMORZILLA: &2ĐANG TỤ HƠI THỞ NGUYÊN TỬ! &7(Né ngang chùm tia xanh!)"} @PlayersInRadius{r=54}
    - sound{s=entity.warden.sonic_charge;v=2.0;p=0.6} @Self
    - effect:particlesphere{p=dust;color=#4ADE80;size=2.2;r=4.2;a=56;y=3.2} @Self
    - effect:particleline{p=dust;color=#22C55E;size=2.2;db=0.45;fromOrigin=true;yOffset=3.0} @Target
    - delay 22
    - state{mid=trip_tremorzilla;s=atomic_breath;li=2;lo=4} @Self
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.55} @Self
    - effect:particleline{p=dust;color=#86EFAC;size=2.5;db=0.35;fromOrigin=true;yOffset=3.0} @Target
    - effect:particleline{p=sonic_boom;db=1.4;fromOrigin=true;yOffset=3.0} @Target
    - effect:particles{p=happy_villager;a=60;hs=4.0;vs=2.0;s=0.15;y=1.5} @Target
    - damage{a=26} @PlayersInRadius{r=16}
    - ignite{ticks=80} @PlayersInRadius{r=16}
    - potion{t=POISON;d=80;l=1} @PlayersInRadius{r=16}

TremorTailQuake:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_tremorzilla;s=tail_sweep;li=2;lo=3} @Self
    - actionmessage{m="&a&l☢ TREMORZILLA: &eQuét Đuôi Địa Chấn! &7(Nhảy & lùi >11 block!)"} @PlayersInRadius{r=48}
    - sound{s=entity.ravager.roar;v=1.9;p=0.55} @Self
    - effect:particlering{p=dust;color=#4ADE80;size=2.0;r=6.5;points=44;y=0.35} @Self
    - effect:particlering{p=dust;color=#FACC15;size=1.8;r=11.5;points=68;y=0.35} @Self
    - delay 18
    - sound{s=entity.generic.explode;v=2.0;p=0.65} @Self
    - effect:particlering{p=explosion;r=7.0;points=16;y=0.8} @Self
    - effect:particlering{p=dust;color=#22C55E;size=2.2;r=11.5;points=72;y=0.8} @Self
    - damage{a=22} @PlayersInRadius{r=11.5}
    - throw{v=1.35;vy=0.65} @PlayersInRadius{r=11.5}

TremorNuclearMeltdown:
  Cooldown: 12
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_tremorzilla;s=roar;li=2;lo=4} @Self
    - actionmessage{m="&2&l☢ TREMORZILLA: &aTAN CHẢY LÒ HẠT NHÂN! &7(3 đợt sóng phóng xạ!)"} @PlayersInRadius{r=56}
    - sound{s=entity.ender_dragon.growl;v=2.0;p=0.55} @Self
    - effect:particlesphere{p=dust;color=#4ADE80;size=2.4;r=5.8;a=72;y=3.0} @Self
    - delay 20
    - state{mid=trip_tremorzilla;s=stomp;li=2;lo=3} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.6} @Self
    - effect:particlering{p=dust;color=#86EFAC;size=2.2;r=7.5;points=52;y=0.6} @Self
    - damage{a=16} @PlayersInRadius{r=7.5}
    - delay 10
    - sound{s=entity.generic.explode;v=2.0;p=0.55} @Self
    - effect:particlering{p=dust;color=#22C55E;size=2.4;r=12;points=72;y=0.7} @Self
    - effect:lightning @Target
    - damage{a=18} @PlayersInRadius{r=12}
    - delay 10
    - sound{s=entity.warden.sonic_boom;v=2.0;p=0.6} @Self
    - effect:particlering{p=dust;color=#16A34A;size=2.5;r=16;points=88;y=0.8} @Self
    - damage{a=22} @PlayersInRadius{r=16}
    - throw{v=1.2;vy=0.6} @PlayersInRadius{r=16}
    - potion{t=POISON;d=100;l=1} @PlayersInRadius{r=16}

# ==================== 10. HULLBREAKER (Colossal Deep-Sea Abyssal Leviathan) ====================
HullbreakerAbyssalLunge:
  Cooldown: 5
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_hullbreaker;s=ram_attack;li=2;lo=3} @Self
    - actionmessage{m="&b&l🌊 HULLBREAKER: &3Húc Hạm Vực Thẳm! &7(Né ngang đường bọt biển!)"} @PlayersInRadius{r=48}
    - sound{s=entity.elder_guardian.ambient;v=1.8;p=0.6} @Self
    - effect:particleline{p=dust;color=#0EA5E9;size=2.0;db=0.45;fromOrigin=true;yOffset=1.8} @Target
    - effect:particles{p=splash;a=45;hs=2.5;vs=1.5;s=0.15;y=1.2} @Self
    - delay 16
    - lunge{v=2.0;vy=0.25} @Target
    - sound{s=entity.dolphin.splash;v=2.0;p=0.55} @Self
    - effect:particlering{p=bubble_pop;r=8.5;points=56;y=0.8} @Self
    - damage{a=22} @PlayersInRadius{r=8.5}
    - throw{v=1.25;vy=0.5} @PlayersInRadius{r=8.5}
    - potion{t=MINING_FATIGUE;d=100;l=1} @PlayersInRadius{r=8.5}

HullbreakerMaelstrom:
  Cooldown: 7
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_hullbreaker;s=skill_maelstrom_chomp;li=2;lo=3} @Self
    - actionmessage{m="&b&l🌊 HULLBREAKER: &3Xoáy Nước Hấp Thôn! &7(Đang hút vào hàm răng!)"} @PlayersInRadius{r=48}
    - sound{s=block.conduit.ambient;v=2.0;p=0.6} @Self
    - effect:particleorbital{p=dust;color=#38BDF8;size=2.0;r=10.5;points=34;t=22;i=1;oy=1.2} @Self
    - effect:particlering{p=splash;r=12;points=72;y=0.5} @Self
    - delay 14
    - pull{v=9.5} @PlayersInRadius{r=13}
    - delay 8
    - state{mid=trip_hullbreaker;s=bite_attack;li=1;lo=3} @Self
    - sound{s=entity.evoker_fangs.attack;v=2.0;p=0.55} @Self
    - effect:particlesphere{p=bubble_pop;r=6.0;a=65;y=1.6} @Self
    - damage{a=24} @PlayersInRadius{r=9.5}
    - potion{t=SLOWNESS;d=80;l=2} @PlayersInRadius{r=9.5}

HullbreakerDepthCrush:
  Cooldown: 12
  Conditions:
    - targetwithin{22}
  Skills:
    - state{mid=trip_hullbreaker;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&3&l🌊 HULLBREAKER: &bÁP SUẤT ĐÁY BIỂN! &7(Sét biển & sóng triều 2 tầng!)"} @PlayersInRadius{r=54}
    - sound{s=entity.elder_guardian.curse;v=2.0;p=0.65} @Self
    - effect:particlesphere{p=dust;color=#0284C7;size=2.2;r=5.2;a=60;y=2.2} @Self
    - effect:particlering{p=dust;color=#38BDF8;size=2.0;r=14;points=80;y=0.4} @Self
    - delay 22
    - sound{s=entity.trident.thunder;v=2.0;p=0.75} @Self
    - effect:lightning @Target
    - effect:particlering{p=splash;r=8;points=56;y=0.8} @Self
    - damage{a=18} @PlayersInRadius{r=9}
    - delay 10
    - effect:particlering{p=dust;color=#0EA5E9;size=2.2;r=14.5;points=88;y=0.8} @Self
    - damage{a=22} @PlayersInRadius{r=14.5}
    - throw{v=1.1;vy=0.55} @PlayersInRadius{r=14.5}
    - potion{t=MINING_FATIGUE;d=120;l=1} @PlayersInRadius{r=14.5}

# ==================== 11. LUXTRUCTOSAURUS (Tier 5 Apex Magma Volcanic Dinosaur!) ====================
LuxVolcanicEruption:
  Cooldown: 5
  Conditions:
    - targetwithin{24}
  Skills:
    - state{mid=trip_luxtructosaurus;s=flame_breath;li=2;lo=4} @Self
    - actionmessage{m="&6&l🌋 LUXTRUCTOSAURUS: &cHơi Thở Dung Nham! &7(Né ngang cột lửa!)"} @PlayersInRadius{r=56}
    - sound{s=entity.ender_dragon.growl;v=2.0;p=0.7} @Self
    - effect:particleline{p=dust;color=#F97316;size=2.2;db=0.45;fromOrigin=true;yOffset=3.2} @Target
    - effect:particles{p=lava;a=40;hs=2.5;vs=2.0;s=0.14;y=3.0} @Self
    - delay 20
    - state{mid=trip_luxtructosaurus;s=skill_volcanic_eruption;li=2;lo=4} @Self
    - sound{s=entity.blaze.shoot;v=2.0;p=0.6} @Self
    - effect:particleline{p=flame;db=0.35;fromOrigin=true;yOffset=3.0} @Target
    - effect:particles{p=lava;a=65;hs=5.5;vs=3.5;s=0.18;y=1.2} @Target
    - damage{a=26} @PlayersInRadius{r=14}
    - ignite{ticks=100} @PlayersInRadius{r=14}

LuxMeteorStomp:
  Cooldown: 7
  Conditions:
    - targetwithin{22}
  Skills:
    - state{mid=trip_luxtructosaurus;s=leap;li=2;lo=3} @Self
    - actionmessage{m="&6&l🌋 LUXTRUCTOSAURUS: &eGiậm Chân Thiên Thạch! &7(Lùi khỏi 2 vòng dung nham!)"} @PlayersInRadius{r=56}
    - sound{s=entity.ravager.roar;v=2.0;p=0.6} @Self
    - effect:particlering{p=dust;color=#FACC15;size=2.2;r=8;points=52;y=0.35} @Self
    - effect:particlering{p=dust;color=#F97316;size=2.0;r=13.5;points=80;y=0.35} @Self
    - delay 18
    - state{mid=trip_luxtructosaurus;s=skill_meteor_stomp;li=2;lo=4} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.55} @Self
    - effect:particlering{p=flame;r=8.5;points=60;y=0.7} @Self
    - effect:particles{p=explosion;a=10;hs=4.5;vs=1.0;s=0.06;y=0.6} @Self
    - damage{a=24} @PlayersInRadius{r=8.5}
    - delay 10
    - sound{s=entity.generic.explode;v=2.0;p=0.5} @Self
    - effect:particlering{p=lava;r=13.5;points=84;y=0.8} @Self
    - damage{a=22} @PlayersInRadius{r=13.5}
    - throw{v=1.4;vy=0.75} @PlayersInRadius{r=13.5}
    - ignite{ticks=80} @PlayersInRadius{r=13.5}

LuxExtinctionCataclysm:
  Cooldown: 13
  Conditions:
    - targetwithin{26}
  Skills:
    - state{mid=trip_luxtructosaurus;s=roar;li=2;lo=4} @Self
    - actionmessage{m="&4&l🌋 LUXTRUCTOSAURUS: &6ĐẠI DIỆT CHỦNG NÚI LỬA! &7(3 đợt dung nham & sét!)"} @PlayersInRadius{r=60}
    - sound{s=entity.wither.spawn;v=2.0;p=0.6} @Self
    - effect:particlesphere{p=dust;color=#EA580C;size=2.5;r=6.0;a=72;y=3.2} @Self
    - effect:particleorbital{p=flame;r=10;points=32;t=24;i=1;oy=2.2} @Self
    - delay 24
    - state{mid=trip_luxtructosaurus;s=tail_whip;li=2;lo=4} @Self
    - sound{s=entity.generic.explode;v=2.0;p=0.5} @Self
    - effect:lightning @Target
    - effect:particlering{p=flame;r=9;points=64;y=0.9} @Self
    - damage{a=20} @PlayersInRadius{r=9.5}
    - delay 10
    - effect:particlering{p=lava;r=14;points=84;y=0.9} @Self
    - effect:lightning @PlayersInRadius{r=16}
    - damage{a=22} @PlayersInRadius{r=14.5}
    - delay 10
    - effect:particlering{p=dust;color=#FACC15;size=2.5;r=18;points=96;y=1.0} @Self
    - damage{a=24} @PlayersInRadius{r=18}
    - throw{v=1.3;vy=0.7} @PlayersInRadius{r=18}
    - ignite{ticks=120} @PlayersInRadius{r=18}
"""
    + phase_skills_yaml(
        "void_worm", "trip_void_worm", "Void Worm",
        "#C084FC", "#E879F9", "dragon_breath",
        "block.end_portal.spawn", "entity.ender_dragon.growl",
        "&5&l✦ [PHASE 2] Void Worm: &dPha lê hư vô cộng hưởng — khe nứt không gian đang mở rộng!",
        "&d&l✦ [CUỒNG NỘ PHASE 3] Void Worm: &5THỰC TẠI BẮT ĐẦU SỤP ĐỔ!",
    )
    + phase_skills_yaml(
        "warped_mosco", "trip_warped_mosco", "Warped Mosco",
        "#14B8A6", "#EF4444", "crimson_spore",
        "entity.hoglin.angry", "entity.ravager.roar",
        "&3&l🩸 [PHASE 2] Warped Mosco: &cHuyết tương sôi sục — tốc độ săn mồi tăng mạnh!",
        "&4&l🩸 [CUỒNG NỘ PHASE 3] Warped Mosco: &cCƠN KHÁT MÁU KHÔNG THỂ DỪNG LẠI!",
    )
    + phase_skills_yaml(
        "forsaken", "trip_forsaken", "The Forsaken",
        "#06B6D4", "#312E81", "sculk_soul",
        "entity.warden.roar", "entity.warden.sonic_boom",
        "&3&l👁 [PHASE 2] The Forsaken: &bMảnh hư không gào thét — bóng tối bao trùm Deep Dark!",
        "&b&l👁 [CUỒNG NỘ PHASE 3] The Forsaken: &3SÓNG ÂM VỰC THẲM CÀN QUÉT TẤT CẢ!",
    )
    + phase_skills_yaml(
        "tremorzilla", "trip_tremorzilla", "Tremorzilla",
        "#4ADE80", "#86EFAC", "happy_villager",
        "entity.warden.sonic_charge", "entity.ender_dragon.growl",
        "&a&l☢ [PHASE 2] Tremorzilla: &2Gai lưng nguyên tử sáng rực — chuẩn bị Hơi Thở Phóng Xạ!",
        "&2&l☢ [CUỒNG NỘ PHASE 3] Tremorzilla: &aLÒ HẠT NHÂN QUÁ TẢI — TIẾNG GẦM ĐẠI ĐỊA CHẤN!",
    )
    + phase_skills_yaml(
        "hullbreaker", "trip_hullbreaker", "Hullbreaker",
        "#0EA5E9", "#38BDF8", "bubble_pop",
        "entity.elder_guardian.curse", "entity.trident.thunder",
        "&b&l🌊 [PHASE 2] Hullbreaker: &3Sóng ngầm đại dương cuộn trào — áp suất đáy biển tăng cao!",
        "&3&l🌊 [CUỒNG NỘ PHASE 3] Hullbreaker: &bCƠN THỊNH NỘ CỦA ĐẠI DƯƠNG VỰC THẲM!",
    )
    + phase_skills_yaml(
        "luxtructosaurus", "trip_luxtructosaurus", "Luxtructosaurus",
        "#F97316", "#FACC15", "lava",
        "entity.ender_dragon.growl", "entity.wither.spawn",
        "&6&l🌋 [PHASE 2] Luxtructosaurus: &eLớp vỏ dung nham nứt toác — núi lửa thức giấc!",
        "&4&l🌋 [CUỒNG NỘ PHASE 3] Luxtructosaurus: &6KỶ NGUYÊN TUYỆT CHỦNG BẮT ĐẦU!",
    )
)


SKILLS_4C_YML = (
    """# Group 4C — Signature Readable Dungeon Boss Skills (Blazing Devil, Grimgar Bugbear, Blighted Marrow, Morbex The Feared)

# ==================== 12. BLAZING DEVIL (Winged Nether Demon + Hellfire Trident) ====================
DevilHellfireTrident:
  Cooldown: 5
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_blazing_devil;s=skill_hellfire_trident;li=2;lo=3} @Self
    - actionmessage{m="&6&l🔥 BLAZING DEVIL: &cPhóng Đinh Ba Hỏa Ngục! &7(Né ngang đường lửa!)"} @PlayersInRadius{r=38}
    - sound{s=item.trident.throw;v=1.7;p=0.7} @Self
    - effect:particleline{p=dust;color=#EA580C;size=1.9;db=0.4;fromOrigin=true;yOffset=1.8} @Target
    - delay 16
    - sound{s=entity.blaze.shoot;v=1.9;p=0.8} @Self
    - effect:particleline{p=flame;db=0.35;fromOrigin=true;yOffset=1.8} @Target
    - effect:particles{p=lava;a=36;hs=2.8;vs=1.8;s=0.14;y=1.0} @Target
    - damage{a=18} @PlayersInRadius{r=10}
    - ignite{ticks=90} @PlayersInRadius{r=10}

DevilInfernoDive:
  Cooldown: 6
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_blazing_devil;s=fly;li=2;lo=3} @Self
    - actionmessage{m="&6&l🔥 BLAZING DEVIL: &cHỏa Dục Bổ Nhào! &7(Tránh vòng lửa rơi!)"} @PlayersInRadius{r=38}
    - sound{s=entity.ghast.scream;v=1.5;p=0.85} @Self
    - effect:particlering{p=dust;color=#F97316;size=1.8;r=7.5;points=48;y=0.3} @Target
    - delay 16
    - state{mid=trip_blazing_devil;s=skill_2;li=2;lo=3} @Self
    - leap{v=255} @Target
    - delay 8
    - sound{s=entity.generic.explode;v=1.7;p=0.9} @Self
    - effect:particlering{p=flame;r=7.5;points=56;y=0.5} @Self
    - effect:particles{p=lava;a=32;hs=4.0;vs=1.4;s=0.14;y=0.6} @Self
    - damage{a=19} @PlayersInRadius{r=7.5}
    - throw{v=0.9;vy=0.45} @PlayersInRadius{r=7.5}
    - ignite{ticks=70} @PlayersInRadius{r=7.5}

DevilBrimstoneNova:
  Cooldown: 11
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_blazing_devil;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&4&l🔥 BLAZING DEVIL: &cBÃO LƯU HUỲNH HỎA NGỤC! &7(Lùi >11 block!)"} @PlayersInRadius{r=42}
    - sound{s=entity.blaze.ambient;v=2.0;p=0.6} @Self
    - effect:particlesphere{p=dust;color=#DC2626;size=2.0;r=4.2;a=50;y=2.0} @Self
    - effect:particlering{p=flame;r=11;points=68;y=0.35} @Self
    - delay 22
    - sound{s=entity.generic.explode;v=2.0;p=0.7} @Self
    - effect:particlering{p=flame;r=6.5;points=48;y=0.7} @Self
    - damage{a=15} @PlayersInRadius{r=6.5}
    - delay 8
    - effect:particlering{p=soul_fire_flame;r=11.5;points=72;y=0.7} @Self
    - damage{a=20} @PlayersInRadius{r=11.5}
    - throw{v=1.1;vy=0.5} @PlayersInRadius{r=11.5}
    - ignite{ticks=100} @PlayersInRadius{r=11.5}

# ==================== 13. GRIMGAR BUGBEAR (Forest Warlord + Giant Jagged Cleaver) ====================
GrimgarEarthquakeSmash:
  Cooldown: 5
  Conditions:
    - targetwithin{13}
  Skills:
    - state{mid=trip_grimgar_bugbear;s=skill_earthquake_smash;li=2;lo=3} @Self
    - actionmessage{m="&6&l🪓 GRIMGAR: &eBúa Rìu Nứt Đất! &7(Né khỏi vòng đất cam!)"} @PlayersInRadius{r=34}
    - sound{s=entity.ravager.roar;v=1.6;p=0.75} @Self
    - effect:particlering{p=dust;color=#D97706;size=1.8;r=7.5;points=48;y=0.25} @Self
    - effect:particles{p=campfire_cosy_smoke;a=18;hs=2.0;vs=0.6;s=0.04;y=0.3} @Self
    - delay 18
    - sound{s=entity.generic.explode;v=1.8;p=0.8} @Self
    - effect:particlering{p=dust;color=#B45309;size=2.0;r=7.5;points=56;y=0.5} @Self
    - effect:particles{p=explosion;a=6;hs=3.5;vs=0.8;s=0.05;y=0.4} @Self
    - damage{a=17} @PlayersInRadius{r=7.5}
    - throw{v=0.95;vy=0.55} @PlayersInRadius{r=7.5}
    - potion{t=SLOWNESS;d=50;l=1} @PlayersInRadius{r=7.5}

GrimgarFrenzyCleave:
  Cooldown: 6
  Conditions:
    - targetwithin{13}
  Skills:
    - state{mid=trip_grimgar_bugbear;s=skill_frenzy_cleave;li=2;lo=3} @Self
    - actionmessage{m="&6&l🪓 GRIMGAR: &cLiên Trảm Cuồng Chiến! &7(2 nhát chém quét!)"} @PlayersInRadius{r=34}
    - sound{s=entity.player.attack.sweep;v=1.7;p=0.7} @Self
    - effect:particleline{p=dust;color=#EA580C;size=1.7;db=0.4;fromOrigin=true;yOffset=1.3} @Target
    - delay 14
    - lunge{v=1.5;vy=0.2} @Target
    - sound{s=entity.player.attack.sweep;v=1.9;p=0.85} @Self
    - effect:particles{p=sweep_attack;a=10;hs=3.2;vs=0.6;s=0.05;y=1.2} @Self
    - damage{a=14} @PlayersInRadius{r=6.5}
    - delay 10
    - sound{s=entity.player.attack.sweep;v=2.0;p=0.75} @Self
    - effect:particles{p=sweep_attack;a=12;hs=3.8;vs=0.8;s=0.05;y=1.3} @Self
    - damage{a=16} @PlayersInRadius{r=7}
    - throw{v=0.85;vy=0.35} @PlayersInRadius{r=7}

GrimgarWarlordRampage:
  Cooldown: 11
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_grimgar_bugbear;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&c&l🪓 GRIMGAR: &6BẠO NỘ CHIẾN TƯỚNG! &7(Điên cuồng càn quét!)"} @PlayersInRadius{r=38}
    - sound{s=entity.ravager.celebrate;v=1.8;p=0.7} @Self
    - effect:particleorbital{p=dust;color=#D97706;size=1.8;r=5.5;points=24;t=22;i=1;oy=1.2} @Self
    - potion{t=SPEED;d=120;l=1} @Self
    - delay 20
    - sound{s=entity.generic.explode;v=1.8;p=0.75} @Self
    - effect:particlering{p=dust;color=#DC2626;size=2.0;r=9.5;points=60;y=0.6} @Self
    - effect:particles{p=sweep_attack;a=16;hs=4.5;vs=0.8;s=0.06;y=1.2} @Self
    - damage{a=20} @PlayersInRadius{r=9.5}
    - throw{v=1.1;vy=0.5} @PlayersInRadius{r=9.5}

# ==================== 14. BLIGHTED MARROW (Venomous Skeletal Colossus dripping Lime Plague) ====================
MarrowPlagueNova:
  Cooldown: 5
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_blighted_marrow;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&a&l☣ BLIGHTED MARROW: &2Nổ Bào Tử Ôn Dịch! &7(Chạy khỏi vòng khói độc!)"} @PlayersInRadius{r=36}
    - sound{s=entity.witch.ambient;v=1.6;p=0.65} @Self
    - effect:particlering{p=dust;color=#84CC16;size=1.9;r=8.5;points=52;y=0.3} @Self
    - effect:particles{p=spore_blossom_air;a=30;hs=2.5;vs=1.6;s=0.06;y=1.2} @Self
    - delay 18
    - sound{s=entity.splash_potion.break;v=1.8;p=0.7} @Self
    - effect:particlering{p=dust;color=#A3E635;size=2.0;r=8.5;points=64;y=0.8} @Self
    - effect:particles{p=sneeze;a=45;hs=4.5;vs=1.4;s=0.08;y=1.0} @Self
    - damage{a=16} @PlayersInRadius{r=8.5}
    - potion{t=POISON;d=100;l=1} @PlayersInRadius{r=8.5}
    - potion{t=HUNGER;d=140;l=1} @PlayersInRadius{r=8.5}

MarrowBlightCleave:
  Cooldown: 6
  Conditions:
    - targetwithin{13}
  Skills:
    - state{mid=trip_blighted_marrow;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&a&l☣ BLIGHTED MARROW: &2Lưỡi Hái Xương Độc! &7(Né ngang vệt xanh chanh!)"} @PlayersInRadius{r=34}
    - sound{s=entity.skeleton.hurt;v=1.6;p=0.6} @Self
    - effect:particleline{p=dust;color=#84CC16;size=1.8;db=0.4;fromOrigin=true;yOffset=1.4} @Target
    - delay 15
    - lunge{v=1.4;vy=0.18} @Target
    - sound{s=entity.player.attack.sweep;v=1.8;p=0.8} @Self
    - effect:particles{p=sweep_attack;a=10;hs=3.2;vs=0.8;s=0.05;y=1.2} @Self
    - effect:particles{p=dust;color=#65A30D;size=1.8;a=32;hs=3.0;vs=1.0;s=0.1;y=1.2} @Self
    - damage{a=17} @PlayersInRadius{r=7}
    - potion{t=WITHER;d=80;l=0} @PlayersInRadius{r=7}
    - potion{t=NAUSEA;d=80;l=0} @PlayersInRadius{r=7}

MarrowPestilenceStorm:
  Cooldown: 11
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_blighted_marrow;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&2&l☣ BLIGHTED MARROW: &aBÃO BỆNH DỊCH CỔ ĐẠI! &7(Lốc độc 2 đợt!)"} @PlayersInRadius{r=40}
    - sound{s=entity.wither.ambient;v=1.8;p=0.75} @Self
    - effect:particleorbital{p=dust;color=#84CC16;size=2.0;r=7.5;points=30;t=24;i=1;oy=1.3} @Self
    - delay 20
    - sound{s=entity.wither.shoot;v=1.8;p=0.7} @Self
    - effect:particlering{p=sneeze;r=7;points=48;y=0.9} @Self
    - damage{a=14} @PlayersInRadius{r=7.5}
    - delay 10
    - effect:particlering{p=dust;color=#A3E635;size=2.1;r=11.5;points=72;y=0.9} @Self
    - damage{a=18} @PlayersInRadius{r=11.5}
    - potion{t=POISON;d=120;l=1} @PlayersInRadius{r=11.5}
    - potion{t=WEAKNESS;d=100;l=1} @PlayersInRadius{r=11.5}

# ==================== 15. MORBEX THE FEARED (Shadow-Reaper with Giant Void Scythe) ====================
MorbexDreadBarrage:
  Cooldown: 5
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_morbex_feared;s=skill_dread_barrage;li=2;lo=3} @Self
    - actionmessage{m="&5&l💀 MORBEX: &dLoạt Sóng Kinh Hoàng! &7(Né 2 tia tím đen liên tiếp!)"} @PlayersInRadius{r=40}
    - sound{s=entity.evoker.cast_spell;v=1.6;p=0.65} @Self
    - effect:particleline{p=dust;color=#9333EA;size=1.8;db=0.4;fromOrigin=true;yOffset=1.6} @Target
    - delay 14
    - sound{s=entity.wither.shoot;v=1.7;p=0.9} @Self
    - effect:particleline{p=soul;db=0.45;fromOrigin=true;yOffset=1.6} @Target
    - damage{a=14} @PlayersInRadius{r=11}
    - delay 10
    - sound{s=entity.wither.shoot;v=1.8;p=0.75} @Self
    - effect:particleline{p=dust;color=#C084FC;size=2.0;db=0.35;fromOrigin=true;yOffset=1.6} @Target
    - damage{a=15} @PlayersInRadius{r=11}
    - potion{t=WITHER;d=80;l=0} @PlayersInRadius{r=11}
    - potion{t=BLINDNESS;d=35;l=0} @PlayersInRadius{r=11}

MorbexVoidRitual:
  Cooldown: 7
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_morbex_feared;s=skill_void_ritual;li=2;lo=3} @Self
    - actionmessage{m="&5&l💀 MORBEX: &dNghi Thức Triệu Vực! &7(Hút nhẹ rồi nổ pháp trận tím!)"} @PlayersInRadius{r=40}
    - sound{s=block.respawn_anchor.charge;v=1.8;p=0.65} @Self
    - effect:particleorbital{p=dust;color=#7E22CE;size=1.8;r=8.0;points=28;t=22;i=1;oy=0.7} @Self
    - effect:particlering{p=portal;r=9.5;points=56;y=0.3} @Self
    - delay 15
    - pull{v=5.5} @PlayersInRadius{r=10}
    - delay 7
    - sound{s=block.respawn_anchor.deplete;v=1.9;p=0.65} @Self
    - effect:particlesphere{p=soul;r=5.2;a=54;y=1.4} @Self
    - damage{a=19} @PlayersInRadius{r=9.5}
    - potion{t=DARKNESS;d=70;l=0} @PlayersInRadius{r=9.5}

MorbexSoulHarvest:
  Cooldown: 11
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_morbex_feared;s=phase_enrage;li=2;lo=4} @Self
    - actionmessage{m="&d&l💀 MORBEX: &5GẶT HỒN ĐOẠT MỆNH! &7(Đại lưỡi hái quét 2 vòng!)"} @PlayersInRadius{r=42}
    - sound{s=entity.phantom.swoop;v=1.8;p=0.55} @Self
    - effect:particlering{p=dust;color=#9333EA;size=2.0;r=10.5;points=68;y=1.1} @Self
    - delay 20
    - sound{s=entity.player.attack.sweep;v=2.0;p=0.65} @Self
    - effect:particles{p=sweep_attack;a=18;hs=5.0;vs=0.8;s=0.05;y=1.2} @Self
    - effect:particlering{p=soul;r=10.5;points=64;y=1.2} @Self
    - damage{a=22} @PlayersInRadius{r=10.5}
    - heal{a=42} @Self
    - potion{t=WITHER;d=100;l=1} @PlayersInRadius{r=10.5}
"""
    + phase_skills_yaml(
        "blazing_devil", "trip_blazing_devil", "Blazing Devil",
        "#EA580C", "#FACC15", "flame",
        "entity.blaze.ambient", "entity.ghast.scream",
        "&6&l🔥 [PHASE 2] Blazing Devil: &cĐôi cánh địa ngục bùng cháy — hỏa ngục giáng thế!",
        "&4&l🔥 [CUỒNG NỘ PHASE 3] Blazing Devil: &6THIÊU RỤI TẤT CẢ THÀNH TRO BỤI!",
    )
    + phase_skills_yaml(
        "grimgar_bugbear", "trip_grimgar_bugbear", "Grimgar — Chiến Tướng Rừng",
        "#D97706", "#EF4444", "crit",
        "entity.ravager.roar", "entity.ravager.celebrate",
        "&6&l🪓 [PHASE 2] Grimgar: &eChiến ý bùng nổ — mỗi nhát rìu chấn động khu rừng!",
        "&c&l🪓 [CUỒNG NỘ PHASE 3] Grimgar: &6CHIẾN TƯỚNG KHÔNG BAO GIỜ LÙI BƯỚC!",
    )
    + phase_skills_yaml(
        "blighted_marrow", "trip_blighted_marrow", "Blighted Marrow",
        "#84CC16", "#22C55E", "sneeze",
        "entity.skeleton.ambient", "entity.wither.ambient",
        "&a&l☣ [PHASE 2] Blighted Marrow: &2Độc tố cổ đại rỉ ra khắp khung xương!",
        "&2&l☣ [CUỒNG NỘ PHASE 3] Blighted Marrow: &aCƠN BÃO ÔN DỊCH NUỐT CHỬNG SỰ SỐNG!",
    )
    + phase_skills_yaml(
        "morbex_feared", "trip_morbex_feared", "Morbex — Kẻ Gieo Kinh Hoàng",
        "#9333EA", "#C084FC", "soul",
        "entity.evoker.prepare_summon", "entity.wither.spawn",
        "&5&l💀 [PHASE 2] Morbex: &dĐại lưỡi hái rung chuyển — linh hồn bắt đầu kêu khóc!",
        "&d&l💀 [CUỒNG NỘ PHASE 3] Morbex: &5ĐẾN GIỜ GẶT HỒN RỒI!",
    )
)


SKILLS_4D_YML = """# Group 4D — Signature Readable Mini-Boss & 3 Separate Witch Sisters Skills
# Fair Challenger (Cards + Royal Greatsword), Magnetron (Magnetic Rings), Farseer (Galaxy Halo),
# Mimic (Tongue + Gold), Kaidaia (Chaos Purple), Malificaia (Crimson Blood-Fire), Sylvanaia (Soul-Cyan Necro)

# ==================== 16. FAIR CHALLENGER (Fallen King + Floating Cards + Royal Greatsword) ====================
ChallengerRoyalCleave:
  Cooldown: 5
  Conditions:
    - targetwithin{14}
  Skills:
    - state{mid=trip_fair_challenger;s=skill_royal_cleave;li=2;lo=3} @Self
    - actionmessage{m="&b&l👑 FAIR CHALLENGER: &eVòng Bài & Hoàng Kiếm Trảm! &7(Né vòng sáng!)"} @PlayersInRadius{r=34}
    - sound{s=entity.illusioner.cast_spell;v=1.5;p=1.2} @Self
    - effect:particleorbital{p=dust;color=#38BDF8;size=1.6;r=4.2;points=18;t=18;i=1;oy=1.6} @Self
    - effect:particlering{p=dust;color=#FACC15;size=1.6;r=7.5;points=48;y=0.35} @Self
    - delay 16
    - sound{s=entity.player.attack.sweep;v=1.8;p=1.05} @Self
    - effect:particles{p=sweep_attack;a=12;hs=3.8;vs=0.8;s=0.05;y=1.2} @Self
    - effect:particles{p=enchant;a=36;hs=4.0;vs=1.2;s=0.14;y=1.2} @Self
    - damage{a=15} @PlayersInRadius{r=7.5}
    - throw{v=0.8;vy=0.35} @PlayersInRadius{r=7.5}

ChallengerJudgmentThrust:
  Cooldown: 6
  Conditions:
    - targetwithin{15}
  Skills:
    - state{mid=trip_fair_challenger;s=skill_judgment_thrust;li=2;lo=3} @Self
    - actionmessage{m="&b&l👑 FAIR CHALLENGER: &3Kiếm Phán Xét Hoàng Gia! &7(Né ngang tia lam!)"} @PlayersInRadius{r=34}
    - sound{s=block.amethyst_cluster.hit;v=1.6;p=1.25} @Self
    - effect:particleline{p=dust;color=#6AE4FF;size=1.8;db=0.4;fromOrigin=true;yOffset=1.35} @Target
    - delay 15
    - lunge{v=1.9;vy=0.18} @Target
    - sound{s=entity.player.attack.crit;v=1.8;p=1.2} @Self
    - effect:particleline{p=end_rod;db=0.45;fromOrigin=true;yOffset=1.35} @Target
    - damage{a=16} @PlayersInRadius{r=6}
    - potion{t=GLOWING;d=60;l=0} @PlayersInRadius{r=6}

# ==================== 17. MAGNETRON (Magnetic Golem + Orbiting Waist Rings & Broken Sword) ====================
MagnetronMagneticPull:
  Cooldown: 6
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_magnetron;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&9&l⚡ MAGNETRON: &bTrường Lực Hút Từ Tính! &7(Sắp bị kéo vào & giật sét!)"} @PlayersInRadius{r=36}
    - sound{s=block.beacon.ambient;v=1.8;p=1.3} @Self
    - effect:particleorbital{p=dust;color=#3B82F6;size=1.8;r=9.0;points=30;t=18;i=1;oy=1.3} @Self
    - effect:particlering{p=electric_spark;r=10;points=56;y=0.5} @Self
    - delay 14
    - pull{v=9.5} @PlayersInRadius{r=12}
    - delay 6
    - sound{s=entity.lightning_bolt.impact;v=1.5;p=1.35} @Self
    - effect:particlesphere{p=electric_spark;r=5.0;a=56;y=1.4} @Self
    - damage{a=15} @PlayersInRadius{r=7}
    - potion{t=SLOWNESS;d=50;l=1} @PlayersInRadius{r=7}

MagnetronPolarityBeam:
  Cooldown: 6
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_magnetron;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&9&l⚡ MAGNETRON: &bTia Đảo Cực Điện Từ! &7(Né ngang đường tia điện!)"} @PlayersInRadius{r=36}
    - sound{s=block.copper_bulb.turn_on;v=1.8;p=0.8} @Self
    - effect:particleline{p=dust;color=#60A5FA;size=1.8;db=0.4;fromOrigin=true;yOffset=1.6} @Target
    - delay 16
    - sound{s=entity.trident.thunder;v=1.5;p=1.4} @Self
    - effect:particleline{p=electric_spark;db=0.35;fromOrigin=true;yOffset=1.6} @Target
    - damage{a=17} @PlayersInRadius{r=10}
    - throw{v=1.2;vy=0.45} @PlayersInRadius{r=10}

# ==================== 18. FARSEER (Void Prophet + Orbiting Galaxy Halo & Eyes) ====================
FarseerPsychicBeam:
  Cooldown: 5
  Conditions:
    - targetwithin{20}
  Skills:
    - state{mid=trip_farseer;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&d&l👁 FARSEER: &5Nhãn Quang Thiên Hà! &7(Né ngang chùm tia tâm linh!)"} @PlayersInRadius{r=38}
    - sound{s=entity.enderman.stare;v=1.6;p=1.15} @Self
    - effect:particleline{p=dust;color=#A855F7;size=1.8;db=0.45;fromOrigin=true;yOffset=2.0} @Target
    - effect:particleorbital{p=end_rod;r=2.2;points=16;t=16;i=1;oy=2.2} @Self
    - delay 17
    - sound{s=entity.warden.sonic_boom;v=1.4;p=1.45} @Self
    - effect:particleline{p=end_rod;db=0.4;fromOrigin=true;yOffset=2.0} @Target
    - effect:particleline{p=portal;db=0.45;fromOrigin=true;yOffset=2.0} @Target
    - damage{a=16} @PlayersInRadius{r=14}
    - potion{t=LEVITATION;d=22;l=1} @PlayersInRadius{r=14}

FarseerMindShatter:
  Cooldown: 6
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_farseer;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&d&l👁 FARSEER: &5Vỡ Vụn Tâm Trí! &7(Rời khỏi vòng sao tím!)"} @PlayersInRadius{r=36}
    - sound{s=entity.elder_guardian.curse;v=1.5;p=1.15} @Self
    - effect:particleorbital{p=dust;color=#E879F9;size=1.7;r=5.5;points=22;t=18;i=1;oy=1.2} @Target
    - effect:particlering{p=enchant;r=8.5;points=48;y=0.4} @Self
    - delay 18
    - sound{s=block.amethyst_block.break;v=1.8;p=0.8} @Self
    - effect:particles{p=dragon_breath;a=36;hs=4.0;vs=1.4;s=0.1;y=1.0} @Self
    - damage{a=15} @PlayersInRadius{r=8.5}
    - potion{t=NAUSEA;d=80;l=0} @PlayersInRadius{r=8.5}
    - potion{t=GLOWING;d=80;l=0} @PlayersInRadius{r=8.5}

# ==================== 19. MIMIC (Toothed Treasure Chest + Whipping Tongue & Gold Coins) ====================
MimicTongueLash:
  Cooldown: 4
  Conditions:
    - targetwithin{12}
  Skills:
    - state{mid=trip_mimic;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&6&l📦 MIMIC: &cQuất Lưỡi Bắt Mồi! &7(Né tia hồng kẻo bị kéo!)"} @PlayersInRadius{r=26}
    - sound{s=block.chest.open;v=1.6;p=0.75} @Self
    - effect:particleline{p=dust;color=#F43F5E;size=1.8;db=0.35;fromOrigin=true;yOffset=0.9} @Target
    - delay 13
    - sound{s=entity.frog.tongue;v=1.8;p=0.7} @Self
    - pull{v=8.0} @PlayersInRadius{r=9}
    - damage{a=12} @PlayersInRadius{r=7}

MimicLeapingChomp:
  Cooldown: 5
  Conditions:
    - targetwithin{11}
  Skills:
    - state{mid=trip_mimic;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&6&l📦 MIMIC: &eBật Nhảy Ngoạm Vàng! &7(Tránh điểm rơi!)"} @PlayersInRadius{r=26}
    - sound{s=entity.evoker_fangs.attack;v=1.5;p=0.85} @Self
    - effect:particlering{p=dust;color=#F59E0B;size=1.7;r=5.5;points=36;y=0.25} @Target
    - delay 14
    - leap{v=230} @Target
    - delay 7
    - sound{s=block.chest.close;v=1.8;p=0.65} @Self
    - effect:particles{p=wax_on;a=32;hs=2.5;vs=1.2;s=0.12;y=0.7} @Self
    - effect:particles{p=crit;a=24;hs=2.2;vs=0.8;s=0.1;y=0.7} @Self
    - damage{a=15} @PlayersInRadius{r=5.5}
    - throw{v=0.7;vy=0.35} @PlayersInRadius{r=5.5}

# ==================== 20-22. TAM TỶ PHÙ THỦY (3 SEPARATE SISTERS — 3 DISTINCT ELEMENTAL PALETTES!) ====================
# 20. KAIDAIA — Eldest Sister (CHAOS PURPLE)
WitchHexPotion:
  Cooldown: 5
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_witch_kaidaia;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ KAIDAIA (Hỗn Mang): &dBình Nguyền Hỗn Mang! &7(Né vòng thuốc tím!)"} @PlayersInRadius{r=34}
    - sound{s=entity.witch.throw;v=1.6;p=0.85} @Self
    - effect:particleline{p=dust;color=#C084FC;size=1.7;db=0.4;fromOrigin=true;yOffset=1.5} @Target
    - effect:particlering{p=witch;r=6.5;points=40;y=0.3} @Target
    - delay 16
    - sound{s=entity.splash_potion.break;v=1.7;p=0.9} @Target
    - effect:particles{p=witch;a=42;hs=3.8;vs=1.2;s=0.12;y=0.8} @Target
    - effect:particlering{p=dust;color=#A855F7;size=1.8;r=6.5;points=48;y=0.6} @Target
    - damage{a=13} @PlayersInRadius{r=10}
    - potion{t=POISON;d=80;l=0} @PlayersInRadius{r=10}
    - potion{t=SLOWNESS;d=60;l=0} @PlayersInRadius{r=10}

WitchCovenRitual:
  Cooldown: 8
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_witch_kaidaia;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&5&l✦ KAIDAIA (Hỗn Mang): &dPháp Trận Tam Tỷ! &7(Nổ vòng tím & hồi máu đồng đội!)"} @PlayersInRadius{r=36}
    - sound{s=entity.witch.celebrate;v=1.6;p=0.85} @Self
    - effect:particleorbital{p=dust;color=#C084FC;size=1.8;r=7.0;points=26;t=20;i=1;oy=1.0} @Self
    - effect:particlering{p=dragon_breath;r=10;points=60;y=0.35} @Self
    - delay 18
    - sound{s=entity.evoker.cast_spell;v=1.7;p=0.9} @Self
    - effect:particles{p=dragon_breath;a=38;hs=4.5;vs=1.2;s=0.12;y=0.9} @Self
    - damage{a=15} @PlayersInRadius{r=10}
    - heal{a=22} @Self
    - throw{v=0.7;vy=0.35} @PlayersInRadius{r=10}

# 21. MALIFICAIA — Middle Sister (CRIMSON BLOOD-FIRE)
MalificaiaBloodHex:
  Cooldown: 5
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_witch_malificaia;s=skill_1;li=2;lo=3} @Self
    - actionmessage{m="&c&l🔥 MALIFICAIA (Huyết Hỏa): &4Huyết Hỏa Đốt Hồn! &7(Né cột lửa máu đỏ!)"} @PlayersInRadius{r=34}
    - sound{s=entity.witch.throw;v=1.5;p=0.75} @Self
    - effect:particleline{p=dust;color=#EF4444;size=1.8;db=0.4;fromOrigin=true;yOffset=1.5} @Target
    - effect:particlering{p=dust;color=#DC2626;size=1.6;r=6.5;points=40;y=0.3} @Target
    - delay 16
    - sound{s=entity.blaze.shoot;v=1.7;p=1.05} @Self
    - effect:particles{p=flame;a=38;hs=3.2;vs=1.8;s=0.12;y=0.9} @Target
    - effect:particles{p=crimson_spore;a=36;hs=3.5;vs=1.4;s=0.12;y=0.9} @Target
    - damage{a=14} @PlayersInRadius{r=10}
    - ignite{ticks=70} @PlayersInRadius{r=10}
    - potion{t=WITHER;d=60;l=0} @PlayersInRadius{r=10}
    - heal{a=16} @Self

# 22. SYLVANAIA — Youngest Sister (SOUL-CYAN DEATH-FROST)
SylvanaiaDeathRitual:
  Cooldown: 6
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_witch_sylvanaia;s=skill_2;li=2;lo=3} @Self
    - actionmessage{m="&b&l❄ SYLVANAIA (Tử Linh): &3Khúc Cầu Hồn Băng Tử! &7(Rời khỏi vòng lửa linh hồn!)"} @PlayersInRadius{r=34}
    - sound{s=entity.wither.ambient;v=1.4;p=1.2} @Self
    - effect:particleorbital{p=dust;color=#22D3EE;size=1.7;r=6.0;points=24;t=18;i=1;oy=1.1} @Self
    - effect:particlering{p=soul_fire_flame;r=9.5;points=56;y=0.35} @Self
    - delay 18
    - sound{s=entity.evoker.cast_spell;v=1.6;p=0.85} @Self
    - effect:particles{p=soul_fire_flame;a=36;hs=4.2;vs=1.4;s=0.1;y=0.8} @Self
    - effect:particles{p=snowflake;a=44;hs=4.5;vs=1.6;s=0.08;y=1.0} @Self
    - damage{a=14} @PlayersInRadius{r=9.5}
    - potion{t=SLOWNESS;d=80;l=1} @PlayersInRadius{r=9.5}
    - potion{t=WEAKNESS;d=80;l=0} @PlayersInRadius{r=9.5}
    - potion{t=DARKNESS;d=40;l=0} @PlayersInRadius{r=9.5}
"""


def sanitize_yaml_messages(yml: str) -> str:
    """Replace ': ' inside m="..." strings with ' — ' so strict YAML parsers never split mapping keys."""
    import re
    def repl(m: re.Match) -> str:
        return 'm="' + m.group(1).replace(": ", " — ") + '"'
    return re.sub(r'm="([^"]+)"', repl, yml)


def main() -> int:
    (SKILLS_DIR / "trip_boss_common.yml").write_text(sanitize_yaml_messages(COMMON_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4a.yml").write_text(sanitize_yaml_messages(SKILLS_4A_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4b.yml").write_text(sanitize_yaml_messages(SKILLS_4B_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4c.yml").write_text(sanitize_yaml_messages(SKILLS_4C_YML).strip() + "\n", encoding="utf-8")
    (SKILLS_DIR / "trip_boss_skills_4d.yml").write_text(sanitize_yaml_messages(SKILLS_4D_YML).strip() + "\n", encoding="utf-8")

    # Immediately verify every single state{mid=...;s=...} against actual .bbmodel animations!
    import re
    import yaml

    bm = load_bm_anims()
    total_skills = 0
    bad_states = []
    for p in sorted(SKILLS_DIR.glob("*.yml")):
        txt = p.read_text(encoding="utf-8")
        doc = yaml.safe_load(txt) or {}
        total_skills += len(doc)
        for mid, anim in set(re.findall(r"state\{mid=([A-Za-z0-9_]+);s=([A-Za-z0-9_.\-]+)", txt)):
            if mid not in bm or anim not in bm[mid]:
                bad_states.append((p.name, mid, anim))

    if bad_states:
        print("[ERROR] Invalid animation states:", bad_states)
        return 1

    print(f"[OK] Upgraded all 5 MythicMobs skill files ({total_skills} skills across 22 Bosses, 0 missing animations!)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
