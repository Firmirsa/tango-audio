#!/usr/bin/env python3
"""Validate every file listed in tools/manifest.json (format, channels, loudness, peaks, durations)."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = {"ambience": -16, "loop": -12, "sfx": -12, "stinger": -12}
problems = 0
for e in json.load(open(os.path.join(ROOT, "tools", "manifest.json"))):
    p = os.path.join(ROOT, "audio", e["out"])
    pr = json.loads(subprocess.run(["ffprobe", "-v", "quiet", "-show_streams", "-show_format", "-of", "json", p],
                                   capture_output=True, text=True).stdout)
    s, d = pr["streams"][0], float(pr["format"]["duration"])
    err = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "apad=pad_dur=3,ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    su = err[err.rfind("Summary:"):]
    i = float(re.search(r"I:\s+(-?[\d.]+)", su).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+)", su).group(1))
    kind, flags = e["kind"], []
    ch = 2 if kind in ("ambience", "stinger") else 1
    if (s["codec_name"], s["sample_rate"], s["channels"]) != ("vorbis", "44100", ch):
        flags.append(f"format {s['codec_name']} {s['sample_rate']} Hz {s['channels']} ch")
    if kind in ("ambience", "loop") and abs(i - TARGET[kind]) > 1.5:
        flags.append(f"loudness {i} LUFS")
    if kind in ("sfx", "stinger") and i > TARGET[kind] + 1.0:
        flags.append(f"too loud {i} LUFS")
    if tp > -0.5:
        flags.append(f"true peak {tp} dBFS")
    if kind == "ambience" and not 60 <= d <= 120:
        flags.append(f"duration {d:.1f} s")
    if kind == "stinger" and not 2.5 <= d <= 8.5:  # two stingers are ~3 s with their natural tail
        flags.append(f"duration {d:.1f} s")
    if flags:
        problems += 1
        print(f"{e['out']}: " + "; ".join(flags))
print(f"{problems} problem(s)")
sys.exit(1 if problems else 0)
