#!/usr/bin/env python3
"""sfx_synth.py - Pure-Python 4-layer anime RPG SFX synthesizer & sounds.json builder.

Layers modeled after high-impact MCModels class packs:
  1. windup  - Rising filtered sweep / energy charge (anticipation)
  2. slash   - Razor high-frequency metallic air slice (transient sharpness)
  3. impact  - Punchy sub-bass drop (110Hz -> 36Hz) + transient crack (weight)
  4. shatter - Crystalline / arcane harmonic shimmer tail (resonance)

Encodes .ogg Vorbis when soundfile, ffmpeg, or oggenc is available; otherwise writes .wav
with a clear conversion warning so Minecraft pack packaging always has inspectable audio.

CLI:
    python3 sfx_synth.py --namespace my_pack --out path/to/resourcepack \
        [--skills slash,lance,tempest,ultimate] [--theme crystal|flame|void|steel]
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100

THEME_PARAMS = {
    "crystal": {"base_hz": 1180.0, "harmonics": (1.0, 1.5, 2.02, 2.98, 4.15), "sub_hi": 115.0, "sub_lo": 38.0, "grit": 0.22},
    "flame":   {"base_hz": 520.0,  "harmonics": (1.0, 1.33, 2.0, 2.67),       "sub_hi": 130.0, "sub_lo": 34.0, "grit": 0.55},
    "void":    {"base_hz": 360.0,  "harmonics": (1.0, 1.41, 1.97, 3.05),      "sub_hi": 98.0,  "sub_lo": 28.0, "grit": 0.42},
    "steel":   {"base_hz": 1480.0, "harmonics": (1.0, 1.73, 2.41, 3.37, 4.82), "sub_hi": 120.0, "sub_lo": 42.0, "grit": 0.30},
}

DEFAULT_SKILLS = ("slash", "lance", "tempest", "ultimate")


def _normalize(sig, peak=0.88):
    m = float(np.max(np.abs(sig))) if sig.size else 0.0
    if m < 1e-9:
        return sig
    return (sig / m) * peak


def _bandpass_fft(noise, low_hz, high_hz):
    n = len(noise)
    spec = np.fft.rfft(noise)
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    mask = (freqs >= low_hz) & (freqs <= high_hz)
    # Soft rolloff edges
    filt = np.zeros_like(freqs)
    filt[mask] = 1.0
    return np.fft.irfft(spec * filt, n=n)


def gen_windup(duration=0.35, theme="crystal", seed=1):
    p = THEME_PARAMS.get(theme, THEME_PARAMS["crystal"])
    rng = np.random.default_rng(seed)
    n = int(SR * duration)
    t = np.linspace(0.0, duration, n, endpoint=False)
    env = np.power(t / max(duration, 1e-6), 1.8) * np.exp(-np.maximum(0.0, t - duration * 0.90) * 60.0)
    f0 = p["base_hz"] * 0.25
    f1 = p["base_hz"] * 1.45
    phase = 2.0 * math.pi * (f0 * t + 0.5 * (f1 - f0) * t * t / max(duration, 1e-6))
    tone = np.sin(phase) * 0.55 + np.sin(phase * 1.5) * 0.25
    rush = _bandpass_fft(rng.standard_normal(n), 800.0, 5200.0) * p["grit"] * 0.5
    return _normalize((tone + rush) * env, peak=0.78)


def gen_slash(duration=0.28, theme="crystal", seed=2):
    p = THEME_PARAMS.get(theme, THEME_PARAMS["crystal"])
    rng = np.random.default_rng(seed)
    n = int(SR * duration)
    t = np.linspace(0.0, duration, n, endpoint=False)
    attack = np.minimum(1.0, t / 0.008)
    decay = np.exp(-t * 14.0)
    env = attack * decay
    # Razor high-frequency air slice sweeping downward
    f_start = max(2400.0, p["base_hz"] * 3.0)
    f_end = max(420.0, p["base_hz"] * 0.65)
    sweep_phase = 2.0 * math.pi * np.cumsum(np.linspace(f_start, f_end, n)) / SR
    slice_noise = _bandpass_fft(rng.standard_normal(n), 1800.0, 9500.0)
    blade_ring = (np.sin(sweep_phase) * 0.45 + np.sin(sweep_phase * 2.03) * 0.22) * np.exp(-t * 18.0)
    return _normalize((slice_noise * 0.72 + blade_ring) * env, peak=0.90)


def gen_impact(duration=0.45, theme="crystal", seed=3):
    p = THEME_PARAMS.get(theme, THEME_PARAMS["crystal"])
    rng = np.random.default_rng(seed)
    n = int(SR * duration)
    t = np.linspace(0.0, duration, n, endpoint=False)
    # Sub-bass drop
    freqs = p["sub_lo"] + (p["sub_hi"] - p["sub_lo"]) * np.exp(-t * 16.0)
    sub_phase = 2.0 * math.pi * np.cumsum(freqs) / SR
    sub = np.sin(sub_phase) * np.exp(-t * 5.8)
    sub = np.tanh(sub * 1.45)
    # Transient crack
    crack = _bandpass_fft(rng.standard_normal(n), 900.0, 7200.0) * np.exp(-t * 65.0) * 0.65
    return _normalize(sub * 0.85 + crack, peak=0.92)


def gen_shatter(duration=0.65, theme="crystal", seed=4):
    p = THEME_PARAMS.get(theme, THEME_PARAMS["crystal"])
    rng = np.random.default_rng(seed)
    n = int(SR * duration)
    t = np.linspace(0.0, duration, n, endpoint=False)
    sig = np.zeros(n, dtype=np.float64)
    for idx, mult in enumerate(p["harmonics"]):
        detune = 1.0 + rng.uniform(-0.015, 0.015)
        onset = idx * 0.028
        dt = np.maximum(0.0, t - onset)
        active = (t >= onset).astype(np.float64)
        freq = p["base_hz"] * mult * detune
        env = np.exp(-dt * (5.2 + idx * 1.6)) * active
        sig += np.sin(2.0 * math.pi * freq * dt) * env * (0.45 / (idx * 0.45 + 1.0))
    sparkle = _bandpass_fft(rng.standard_normal(n), 3200.0, 12000.0) * np.exp(-t * 9.0) * 0.22
    return _normalize(sig + sparkle, peak=0.80)


def mix_layers(parts, offsets_sec):
    total_len = max(int(off * SR) + len(sig) for sig, off in zip(parts, offsets_sec))
    out = np.zeros(total_len, dtype=np.float64)
    for sig, off in zip(parts, offsets_sec):
        i0 = int(off * SR)
        out[i0:i0 + len(sig)] += sig
    return _normalize(out, peak=0.90)


def _write_wav(path, sig):
    pcm = np.clip(sig * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def _save_audio(base_path_no_ext, sig):
    """Write .ogg Vorbis via soundfile / ffmpeg / oggenc if available; fallback to .wav."""
    # 1. Try soundfile
    try:
        import soundfile as sf  # type: ignore
        out_ogg = Path(str(base_path_no_ext) + ".ogg")
        sf.write(str(out_ogg), sig.astype(np.float32), SR, format="OGG", subtype="VORBIS")
        return out_ogg, "ogg"
    except Exception:
        pass

    wav_path = Path(str(base_path_no_ext) + ".wav")
    _write_wav(wav_path, sig)

    # 2. Try ffmpeg
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        out_ogg = Path(str(base_path_no_ext) + ".ogg")
        proc = subprocess.run(
            [ffmpeg, "-y", "-loglevel", "error", "-i", str(wav_path), "-c:a", "libvorbis", "-q:a", "5", str(out_ogg)],
            capture_output=True, text=True,
        )
        if proc.returncode == 0 and out_ogg.exists():
            wav_path.unlink(missing_ok=True)
            return out_ogg, "ogg"

    # 3. Try oggenc
    oggenc = shutil.which("oggenc")
    if oggenc:
        out_ogg = Path(str(base_path_no_ext) + ".ogg")
        proc = subprocess.run([oggenc, "-Q", "-q", "5", "-o", str(out_ogg), str(wav_path)], capture_output=True, text=True)
        if proc.returncode == 0 and out_ogg.exists():
            wav_path.unlink(missing_ok=True)
            return out_ogg, "ogg"

    return wav_path, "wav"


def synth_pack_sfx(namespace, rp_dir, skills=DEFAULT_SKILLS, theme="crystal"):
    import re
    if not re.fullmatch(r"[a-z0-9_][a-z0-9_.-]*", namespace) or not all(
            re.fullmatch(r"[a-z0-9_][a-z0-9_.-]*", s.strip().lower()) for s in skills):
        raise ValueError("Invalid namespace or skill ID")
    rp = Path(rp_dir)
    ns_dir = rp / "assets" / namespace
    sounds_dir = ns_dir / "sounds" / "skills"
    sounds_dir.mkdir(parents=True, exist_ok=True)

    existing = ns_dir / "sounds.json"
    sounds_json = json.loads(existing.read_text(encoding="utf-8")) if existing.exists() else {}
    if any(f"skill.{s.strip().lower()}.{tag}" in sounds_json for s in skills
           for tag in ("slash","windup","impact","shatter","full")):
        raise ValueError("Sound ID already exists. Generate in a fresh directory and merge explicitly.")
    used_wav_fallback = False
    written_files = []

    for idx, skill in enumerate(skills):
        skill = skill.strip().lower()
        if not skill:
            continue
        layers = {
            "windup":  gen_windup(0.32 + 0.04 * (idx % 3), theme=theme, seed=10 + idx * 4),
            "slash":   gen_slash(0.26, theme=theme, seed=11 + idx * 4),
            "impact":  gen_impact(0.45 + 0.08 * (idx % 2), theme=theme, seed=12 + idx * 4),
            "shatter": gen_shatter(0.62, theme=theme, seed=13 + idx * 4),
        }
        # Save individual layers for staggered MythicMobs tick sync
        for layer_name, sig in layers.items():
            rel = f"skills/{skill}_{layer_name}"
            out_path, fmt = _save_audio(sounds_dir / f"{skill}_{layer_name}", sig)
            if fmt == "wav":
                used_wav_fallback = True
            written_files.append(str(out_path))
            event_key = f"skill.{skill}.{layer_name}"
            sounds_json[event_key] = {
                "subtitle": f"{skill.replace('_', ' ').title()} {layer_name}",
                "sounds": [
                    {"name": f"{namespace}:{rel}", "volume": 0.9, "pitch": 1.0},
                ],
            }

        # Also emit a combined 4-layer composite event (0ms windup -> 180ms slash -> 220ms impact -> 260ms shatter)
        comp = mix_layers(
            [layers["windup"], layers["slash"], layers["impact"], layers["shatter"]],
            [0.0, 0.18, 0.22, 0.26],
        )
        comp_rel = f"skills/{skill}_full"
        comp_path, fmt = _save_audio(sounds_dir / f"{skill}_full", comp)
        if fmt == "wav":
            used_wav_fallback = True
        written_files.append(str(comp_path))
        sounds_json[f"skill.{skill}.full"] = {
            "subtitle": f"{skill.replace('_', ' ').title()} cast",
            "sounds": [
                {"name": f"{namespace}:{comp_rel}", "volume": 1.0, "pitch": 1.0},
            ],
        }

    sj_path = ns_dir / "sounds.json"
    sj_path.parent.mkdir(parents=True, exist_ok=True)
    with open(sj_path, "w", encoding="utf-8") as f:
        json.dump(sounds_json, f, indent=2)

    return {
        "sounds_json": str(sj_path),
        "events": len(sounds_json),
        "files": written_files,
        "wav_fallback": used_wav_fallback,
    }


def validate_sounds_json(rp_dir):
    """Validate all assets/<ns>/sounds.json files in a resource pack directory."""
    rp = Path(rp_dir)
    errors, warns = [], []
    assets = rp / "assets"
    if not assets.exists():
        return errors, warns

    for sj in sorted(assets.glob("*/sounds.json")):
        ns = sj.parent.name
        try:
            data = json.loads(Path(sj).read_text(encoding="utf-8-sig"))
        except Exception as exc:
            errors.append(f"{sj.relative_to(rp)}: invalid JSON: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{sj.relative_to(rp)}: root must be a JSON object")
            continue
        for event_name, entry in data.items():
            if not isinstance(entry, dict) or not isinstance(entry.get("sounds"), list):
                errors.append(f"{sj.relative_to(rp)}[{event_name}]: missing 'sounds' list")
                continue
            for item in entry["sounds"]:
                if isinstance(item, str):
                    sref = item
                    stype = "file"
                elif isinstance(item, dict):
                    sref = item.get("name", "")
                    stype = item.get("type", "file")
                else:
                    errors.append(f"{sj.relative_to(rp)}[{event_name}]: invalid sound entry {item!r}")
                    continue
                if stype == "event":
                    warns.append(f"Check linked sound event {sref}")
                    continue
                if not sref:
                    errors.append(f"{event_name}: missing sound reference")
                    continue
                if ":" in sref:
                    sns, spath = sref.split(":", 1)
                else:
                    sns, spath = ns, sref
                ogg_file = assets / sns / "sounds" / f"{spath}.ogg"
                wav_file = assets / sns / "sounds" / f"{spath}.wav"
                from model_checks import resource_id
                resource_id(f"{sns}:{spath}")
                if ogg_file.is_file():
                    with ogg_file.open("rb") as fh:
                        header = fh.read(128)
                    if not header.startswith(b"OggS") or b"\x01vorbis" not in header:
                        errors.append(f"{ogg_file}: expected Ogg Vorbis header")
                elif sns == "minecraft":
                    warns.append(f"Check vanilla sound {sref} in client")
                else:
                    if wav_file.exists():
                        errors.append(
                            f"{sj.relative_to(rp)}[{event_name}]: found .wav fallback '{wav_file.relative_to(rp)}' "
                            f"(Minecraft Java requires .ogg Vorbis)"
                        )
                    else:
                        errors.append(
                            f"{sj.relative_to(rp)}[{event_name}]: missing sound file '{ogg_file.relative_to(rp)}'"
                        )
    return errors, warns


def main():
    ap = argparse.ArgumentParser(description="4-layer anime RPG SFX synthesizer & sounds.json generator")
    ap.add_argument("--namespace", required=True)
    ap.add_argument("--out", required=True, help="Resource pack root directory (writes assets/<ns>/sounds.json)")
    ap.add_argument("--skills", default=",".join(DEFAULT_SKILLS), help="Comma-separated skill names")
    ap.add_argument("--theme", default="crystal", choices=list(THEME_PARAMS.keys()))
    args = ap.parse_args()

    skills = [s.strip() for s in args.skills.split(",") if s.strip()]
    res = synth_pack_sfx(args.namespace, args.out, skills=skills, theme=args.theme)
    print(f"Wrote {res['sounds_json']} ({res['events']} events, {len(res['files'])} audio files)")
    if res["wav_fallback"]:
        print(
            "WARN: No Vorbis encoder (soundfile / ffmpeg / oggenc) found; wrote .wav files. "
            "Install `pip install soundfile` or `ffmpeg` and re-run to emit Minecraft-ready .ogg Vorbis.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
