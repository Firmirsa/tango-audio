#!/usr/bin/env python3
"""Reproducible build of the TANGO sound bank.

    python3 tools/build.py            # fetch sources, process every entry, regenerate README/LICENSES
    python3 tools/build.py --only tango_bark   # rebuild matching entries only
    python3 tools/build.py --docs-only

Pipeline per entry (ffmpeg only):
  1. fetch source(s) (Freesound HQ preview / Kenney pack), re-check CC0
  2. cut segment (start/end in seconds, or n-th detected sound event), mix layers, resample 44.1 kHz,
     downmix to mono for effects
  3. measure integrated loudness (EBU R128) and true peak, apply linear gain to target
     (-16 LUFS ambiences, -12 LUFS effects), brick-wall limit at -1 dBFS only when needed
  4. effects: strip leading/trailing silence, 5 ms fade-in / 30 ms fade-out
     loops: equal-power crossfade of the segment tail into its head -> seamless loop
  5. encode Ogg Vorbis (q6)
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freesound_meta, kenney  # noqa: E402

CACHE = os.path.join(ROOT, ".cache")
AUDIO = os.path.join(ROOT, "audio")
MANIFEST = os.path.join(ROOT, "tools", "manifest.json")

KINDS = {  # channels, target LUFS, loop, trim silence
    "ambience": dict(ch=2, lufs=-16.0, loop=True, trim=False, limit=True, xfade=4.0),
    "loop": dict(ch=1, lufs=-12.0, loop=True, trim=False, limit=True, xfade=1.0),
    "sfx": dict(ch=1, lufs=-12.0, loop=False, trim=True, limit=False),
    "stinger": dict(ch=2, lufs=-12.0, loop=False, trim=True, limit=False, trim_db=85),
}
SR = 44100
CEIL_DB = -1.5  # true-peak ceiling before Vorbis encoding (lossy encoding adds ~0.5 dB)


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(" ".join(cmd) + "\n" + p.stderr[-3000:])
    return p


def resolve(src):
    kind, ref = src.split(":", 1)
    if kind == "fs":
        meta, path = freesound_meta.fetch(ref, os.path.join(CACHE, "freesound"))
        return path, meta
    if kind == "kenney":
        slug, rel = ref.split("/", 1)
        path = os.path.join(kenney.fetch_pack(slug, CACHE), rel)
        meta = dict(id=f"{slug}/{os.path.basename(rel)}", title=f"{os.path.basename(rel)} (pack « {slug} »)",
                    author="Kenney (kenney.nl)", url=f"https://kenney.nl/assets/{slug}",
                    license="CC0 1.0", license_url="https://creativecommons.org/publicdomain/zero/1.0/")
        return path, meta
    raise ValueError(src)


def detect_events(path, rel=30.0, gap=0.12, minlen=0.05):
    """Deterministic onset/offset detection on a 10 ms RMS envelope."""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "22050",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    h = 220
    w = h / 22050  # window length in seconds (~10 ms)
    n = len(x) // h
    db = 10 * np.log10(np.mean(x[: n * h].reshape(n, h) ** 2, axis=1) + 1e-12)
    on = db > db.max() - rel
    g = int(gap / w)
    ev, i = [], 0
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j:j + g].any():
                j += 1
            if (j - i) * w >= minlen:
                ev.append((i * w, j * w))
            i = j
        else:
            i += 1
    return ev, len(x) / 22050


def segment(layer, path):
    if "event" in layer:
        ev, total = detect_events(path, layer.get("rel", 30.0), layer.get("gap", 0.12))
        k = layer["event"] - 1
        a, b = ev[k]
        nxt = ev[k + 1][0] if k + 1 < len(ev) else total
        return max(0.0, a - 0.03), min(nxt - 0.01, b + layer.get("tail", 0.35))
    return layer.get("start", 0.0), layer.get("end")


def loudness(wav):
    err = run(["ffmpeg", "-nostats", "-i", wav, "-af", "apad=pad_dur=3,ebur128=peak=true", "-f", "null", "-"]).stderr
    summ = err[err.rfind("Summary:"):]
    i = float(re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", summ).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summ).group(1))
    return i, tp


def peak_db(wav):
    err = run(["ffmpeg", "-nostats", "-i", wav, "-af", "volumedetect", "-f", "null", "-"]).stderr
    return float(re.search(r"max_volume:\s+(-?[\d.]+) dB", err).group(1))


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


def layers_of(e):
    return e.get("layers") or [{k: v for k, v in e.items() if k in ("src", "start", "end", "event", "rel", "gap", "tail", "af", "gain")}]


def limit_to(src, dst, gain, lim_db, loop):
    f = (f"volume={gain:.2f}dB,aresample={SR * 4},"
         f"alimiter=limit={10 ** (lim_db / 20):.4f}:attack=5:release=200:level=disabled,aresample={SR}")
    if not loop:
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", f, "-c:a", "pcm_f32le", dst])
        return
    # Limit three back-to-back copies and keep exactly the middle period: the limiter state and its
    # look-ahead delay are then identical on both sides of the loop point, so the seam stays seamless.
    n = int(run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration_ts",
                 "-of", "csv=p=0", src]).stdout)
    fc = (f"[0:a]asplit=3[a][b][c];[a][b][c]concat=n=3:v=0:a=1,{f},"
          f"atrim=start_sample={n}:end_sample={2 * n},asetpts=PTS-STARTPTS[o]")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex", fc, "-map", "[o]", "-c:a", "pcm_f32le", dst])


def provenance(e):
    """Every processing setting of an entry (sources, segment, type, overrides), stored in the Ogg so the docs can be checked against the audio."""
    return json.dumps({k: v for k, v in e.items() if k != "desc"}, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False)


def stored_provenance(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "stream_tags=comment:format_tags=comment",
               "-of", "json", path]).stdout
    j = json.loads(out)
    tags = [t.get("tags", {}) for t in j.get("streams", [])] + [j.get("format", {}).get("tags", {})]
    return next((v for t in tags for k, v in t.items() if k.lower() == "comment"), None)


def build_entry(e, tmp):
    k = KINDS[e["kind"]]
    out = os.path.join(AUDIO, e["out"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    layers = layers_of(e)
    xfade = e.get("xfade", k.get("xfade", 0))
    cmd, chains = ["ffmpeg", "-y", "-v", "error"], []
    for n, L in enumerate(layers):
        path, _ = resolve(L["src"])
        ss, to = segment(L, path)
        cmd += ["-ss", f"{ss:.3f}"] + (["-to", f"{to:.3f}"] if to is not None else []) + ["-i", path]
        f = f"[{n}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,volume={L.get('gain', 0)}dB"
        if L.get("af"):
            f += "," + L["af"]
        chains.append(f + f"[l{n}]")
    mix = "".join(f"[l{n}]" for n in range(len(layers)))
    if len(layers) > 1:
        mix += f"amix=inputs={len(layers)}:duration=shortest:dropout_transition=0,volume={len(layers)}"
    else:
        mix += "anull"
    if e.get("af"):
        mix += "," + e["af"]
    mix += ",pan=mono|c0=0.5*c0+0.5*c1" if k["ch"] == 1 else ""
    s1 = os.path.join(tmp, "s1.wav")
    run(cmd + ["-filter_complex", ";".join(chains) + ";" + mix + "[m]", "-map", "[m]", "-c:a", "pcm_f32le", s1])

    if k["trim"]:
        # thresholds are relative to the peak so quiet and loud recordings are trimmed alike
        thr = peak_db(s1) - e.get("trim_db", k.get("trim_db", 50))
        sr = f"silenceremove=start_periods=1:start_threshold={thr:.1f}dB:start_silence=0.005:detection=peak"
        s1t = os.path.join(tmp, "s1t.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", s1, "-af",
             ",".join([sr, "areverse", sr, f"afade=t=in:d={e.get('fade_out', 0.03)}", "areverse", "afade=t=in:d=0.005"]),
             "-c:a", "pcm_f32le", s1t])
        s1 = s1t

    if k["loop"]:
        d = duration(s1)
        L = d - xfade
        fc = (f"[0:a]asplit=3[a][b][c];"
              f"[a]atrim=0:{xfade},asetpts=PTS-STARTPTS,afade=t=in:d={xfade}:curve=qsin[h];"
              f"[b]atrim={L}:{d},asetpts=PTS-STARTPTS,afade=t=out:d={xfade}:curve=qsin[t];"
              f"[h][t]amix=inputs=2:duration=shortest:dropout_transition=0,volume=2[x];"
              f"[c]atrim={xfade}:{L},asetpts=PTS-STARTPTS[m];[x][m]concat=n=2:v=0:a=1[o]")
        s3 = os.path.join(tmp, "s3.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", s1, "-filter_complex", fc, "-map", "[o]", "-c:a", "pcm_f32le", s3])
        s1 = s3

    target = e.get("lufs", k["lufs"])
    s2 = os.path.join(tmp, "s2.wav")
    lufs, tp = loudness(s1)
    gain = target - lufs
    if tp + gain <= CEIL_DB:
        f = [f"volume={gain:.2f}dB"]
    elif not k["limit"]:
        # one-shots keep their transients: peak-normalise instead of squashing them
        f = [f"volume={CEIL_DB - tp:.2f}dB"]
    else:
        f = None
    if f:
        run(["ffmpeg", "-y", "-v", "error", "-i", s1, "-af", ",".join(f), "-c:a", "pcm_f32le", s2])
    else:
        # beds and loops: gentle 4x-oversampled limiter (approximates true-peak limiting),
        # re-measured and corrected until it is within 0.5 LU of the target and under the ceiling
        lim = CEIL_DB
        for _ in range(6):
            limit_to(s1, s2, gain, lim, k["loop"])
            got, tp = loudness(s2)
            if abs(got - target) < 0.5 and tp <= CEIL_DB:
                break
            gain += 1.5 * (target - got)
            lim -= max(0.0, tp - CEIL_DB)
        if tp > CEIL_DB:
            s4 = os.path.join(tmp, "s4.wav")
            run(["ffmpeg", "-y", "-v", "error", "-i", s2, "-af", f"volume={CEIL_DB - tp:.2f}dB", "-c:a", "pcm_f32le", s4])
            s2 = s4

    run(["ffmpeg", "-y", "-v", "error", "-i", s2, "-ar", str(SR), "-ac", str(k["ch"]), "-c:a", "libvorbis",
         "-q:a", "6", "-map_metadata", "-1", "-metadata", f"comment={provenance(e)}", out])
    return out


# ---------------------------------------------------------------- docs

def fmt_dur(s):
    return f"{s:.1f} s" if s < 60 else f"{int(s // 60)} min {s % 60:04.1f} s"


def gen_docs(entries):
    import docs_templates as T
    cats = {}
    lic_rows, sources_seen = [], {}
    for e in entries:
        path = os.path.join(AUDIO, e["out"])
        if not os.path.exists(path):
            continue
        if stored_provenance(path) != provenance(e):
            sys.exit(f"{e['out']} was not built from its current manifest entry - rebuild it: "
                     f"python3 tools/build.py --only {os.path.basename(e['out'])}")
        metas = [resolve(L["src"])[1] for L in layers_of(e)]
        d = duration(path)
        lu, _ = loudness(path)
        src_md = " + ".join(f"[{m['author']} – « {m['title']} »]({m['url']})" for m in metas)
        cat = e["out"].split("/")[0]
        loop = " (boucle)" if KINDS[e["kind"]]["loop"] else ""
        cats.setdefault(cat, []).append(f"| `{os.path.basename(e['out'])}` | {fmt_dur(d)}{loop} | {lu:.1f} | {e['desc']} | {src_md} |")
        for m in metas:
            lic_rows.append(f"| `audio/{e['out']}` | {m['url']} | {m['author']} | [{m['license']}]({m['license_url']}) | {m['title']} |")
            sources_seen[m["url"]] = m
    tables = []
    for cat in ["ambiences", "girl", "tango", "enemies", "vehicle", "objects", "stingers"]:
        if cat in cats:
            tables.append(f"### `audio/{cat}/` — {T.CAT_TITLES[cat]}\n\n| Fichier | Durée | LUFS | Description | Source |\n|---|---|---|---|---|\n" + "\n".join(cats[cat]))
    n_files = sum(len(v) for v in cats.values())
    open(os.path.join(ROOT, "README.md"), "w").write(T.README.format(tables="\n\n".join(tables), n_files=n_files, n_sources=len(sources_seen)))
    open(os.path.join(ROOT, "LICENSES.md"), "w").write(T.LICENSES.format(rows="\n".join(lic_rows), n_sources=len(sources_seen)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--docs-only", action="store_true")
    a = ap.parse_args()
    entries = json.load(open(MANIFEST))
    if not a.docs_only:
        with tempfile.TemporaryDirectory() as tmp:
            for e in entries:
                if a.only and a.only not in e["out"]:
                    continue
                try:
                    build_entry(e, tmp)
                    print("ok  ", e["out"])
                except Exception as ex:
                    print("FAIL", e["out"], ex)
                    raise
    gen_docs(entries)


if __name__ == "__main__":
    main()
