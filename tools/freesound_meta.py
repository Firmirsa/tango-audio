"""Fetch Freesound metadata (author, license, description, tags) and the HQ preview of a sound.

No API key needed: reads the public sound page and downloads the public HQ Ogg preview.
The license is re-checked on every fetch; anything that is not CC0 raises an error.
"""
import json, os, re, sys, time
import requests
from bs4 import BeautifulSoup

UA = {"User-Agent": "tango-audio-builder/1.0 (+https://github.com/leguiber/tango-audio)"}
CC0 = "creativecommons.org/publicdomain/zero/1.0"


def fetch_meta(sound_id):
    r = requests.get(f"https://freesound.org/s/{sound_id}/", headers=UA, timeout=30)
    r.raise_for_status()
    s = BeautifulSoup(r.text, "html.parser")
    lic = s.find("a", title="Go to the full license text")
    lic_url = lic["href"] if lic else ""
    player = s.select_one(f'[data-sound-id="{sound_id}"]')
    og = lambda p: (s.find("meta", property=p) or {}).get("content", "")
    desc = s.select_one("#soundDescriptionSection")
    tags = [a.get_text(strip=True) for a in s.select('#soundDescriptionSection a[href^="/browse/tags/"]')]
    return {
        "id": int(sound_id),
        "title": og("og:audio:title"),
        "author": og("og:audio:artist"),
        "url": og("og:url") or r.url,
        "license": "CC0 1.0" if CC0 in lic_url else (lic.get_text(strip=True) if lic else "UNKNOWN"),
        "license_url": lic_url.replace("http://", "https://"),
        "description": re.sub(r"\s+", " ", desc.get_text(" ", strip=True)) if desc else "",
        "tags": tags,
        "duration": float(player["data-duration"]) if player else None,
        "remix_group": bool(player) and player.get("data-remix-group") == "true",
        "preview": player["data-ogg"].replace("-lq.ogg", "-hq.ogg") if player else None,
    }


def fetch(sound_id, cache_dir):
    os.makedirs(cache_dir, exist_ok=True)
    meta_path = os.path.join(cache_dir, f"fs_{sound_id}.json")
    audio_path = os.path.join(cache_dir, f"fs_{sound_id}.ogg")
    if os.path.exists(meta_path) and os.path.exists(audio_path):
        meta = json.load(open(meta_path))
        if "remix_group" in meta:
            return meta, audio_path
    meta = fetch_meta(sound_id)
    if meta["license"] != "CC0 1.0":
        raise RuntimeError(f"Freesound {sound_id} is not CC0 ({meta['license']}) - refusing")
    if not os.path.exists(audio_path):
        a = requests.get(meta["preview"], headers=UA, timeout=120)
        a.raise_for_status()
        open(audio_path + ".part", "wb").write(a.content)
        os.replace(audio_path + ".part", audio_path)
    json.dump(meta, open(meta_path, "w"), indent=1, ensure_ascii=False)
    time.sleep(0.5)
    return meta, audio_path


if __name__ == "__main__":
    cache = sys.argv[1]
    for sid in sys.argv[2:]:
        try:
            m, _ = fetch(sid, cache)
            print(f'{sid:>7} {m["duration"] or 0:6.1f}s {m["license"]:8} {m["author"]:<20} {m["title"]} | {m["description"][:150]}')
        except Exception as e:
            print(f"{sid:>7} ERROR {e}")
