"""Download and unpack a Kenney asset pack (all Kenney assets are CC0 1.0)."""
import os, re, sys, zipfile
import requests

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) tango-audio-builder/1.0"}


def fetch_pack(slug, cache_dir):
    dest = os.path.join(cache_dir, "kenney", slug)
    if os.path.isdir(dest):
        return dest
    s = requests.Session()
    s.headers.update(UA)
    page = s.get(f"https://kenney.nl/assets/{slug}", timeout=30).text
    if "creativecommons.org/publicdomain/zero/1.0" not in page:
        raise RuntimeError(f"Kenney pack {slug}: CC0 notice not found - refusing")
    dl_id = re.search(r"data-download-id=['\"]([^'\"]+)", page).group(1)
    url = s.get(f"https://kenney.nl/download-link/{dl_id}", headers={"Referer": f"https://kenney.nl/assets/{slug}"}, timeout=30).json()["url"]
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    zpath = dest + ".zip"
    open(zpath, "wb").write(s.get(url, timeout=120).content)
    zipfile.ZipFile(zpath).extractall(dest)
    lic = open(os.path.join(dest, "License.txt"), errors="ignore").read()
    if "creativecommons.org/publicdomain/zero/1.0" not in lic:
        raise RuntimeError(f"Kenney pack {slug}: License.txt is not CC0 - refusing")
    return dest


if __name__ == "__main__":
    print(fetch_pack(sys.argv[1], sys.argv[2]))
