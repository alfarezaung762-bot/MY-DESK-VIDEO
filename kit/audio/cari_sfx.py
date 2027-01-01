#!/usr/bin/env python3
"""Cari & unduh efek suara CC0 nyata dari Robj1925/free-sfx-library (7.863 file).

Murni Python stdlib (tanpa dependensi eksternal). Cache katalog disimpan di:
  <repo_root>/explore/cache/free-sfx/CATALOG.csv  (TTL 7 hari, aman dari Git)

Contoh CLI:
  uv run python kit/audio/cari_sfx.py search whoosh fast --max 1.5 -n 10
  uv run python kit/audio/cari_sfx.py search footstep grass --wav-only -n 8
  uv run python kit/audio/cari_sfx.py get 1 3 --out explore/umum/uji-sfx
  uv run python kit/audio/cari_sfx.py categories nature
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

REPO = "Robj1925/free-sfx-library"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/"
MAX_AGE = 7 * 24 * 3600


def _repo_root():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def _cache_dir():
    d = os.path.join(_repo_root(), "explore", "cache", "free-sfx")
    os.makedirs(d, exist_ok=True)
    return d


def _catalog_path(force_refresh=False):
    path = os.path.join(_cache_dir(), "CATALOG.csv")
    if force_refresh or not os.path.isfile(path) or time.time() - os.path.getmtime(path) > MAX_AGE:
        print("Mengunduh katalog CC0 Robj1925/free-sfx-library (~1.4 MB)...", file=sys.stderr)
        part = path + ".part"
        urllib.request.urlretrieve(RAW + "CATALOG.csv", part)
        os.replace(part, path)
    return path


def load_catalog(force_refresh=False):
    """Kembalikan list dict baris CATALOG.csv."""
    with open(_catalog_path(force_refresh=force_refresh), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().lower()


def download_sfx(paths, out_dir, verify_sha=True):
    """Unduh daftar path relatif `sounds/...` ke `out_dir` dan verifikasi SHA256 terhadap katalog.

    Kembalikan dict: {rel_path: {"local": local_path, "duration_s": float, "sha256": str, "category": str, "source": str}}.
    """
    os.makedirs(out_dir, exist_ok=True)
    rows = load_catalog()
    by_path = {r["path"]: r for r in rows}
    hasil = {}

    for raw_p in paths:
        rel = raw_p if raw_p.startswith("sounds/") else "sounds/" + raw_p
        if rel not in by_path:
            raise FileNotFoundError(f"Path tidak ditemukan di CATALOG.csv: {rel}")
        meta = by_path[rel]
        dest = os.path.join(out_dir, os.path.basename(rel))
        expected = (meta.get("sha256") or "").lower()

        need_dl = True
        if os.path.isfile(dest) and os.path.getsize(dest) > 0:
            if not verify_sha or not expected or _sha256(dest) == expected:
                need_dl = False

        if need_dl:
            url = RAW + urllib.parse.quote(rel)
            part = dest + ".part"
            last_err = None
            for attempt in range(3):
                try:
                    urllib.request.urlretrieve(url, part)
                    os.replace(part, dest)
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
                    if os.path.exists(part):
                        os.remove(part)
                    time.sleep(0.6 * (attempt + 1))
            if last_err is not None:
                raise RuntimeError(f"Gagal mengunduh {rel}: {last_err}")

        actual = _sha256(dest) if verify_sha else expected
        if verify_sha and expected and actual != expected:
            os.remove(dest)
            raise ValueError(f"SHA256 tidak cocok untuk {rel}: {actual} != {expected}")

        hasil[rel] = {
            "local": dest,
            "duration_s": float(meta.get("duration_s") or 0.0),
            "sha256": actual,
            "category": meta.get("category", ""),
            "source": meta.get("source", ""),
        }
    return hasil


def _words(text):
    return [w for w in re.split(r"[^a-z0-9]+", text.lower()) if w]


def _score(row, terms):
    name = os.path.splitext(os.path.basename(row["path"]))[0]
    name_w = set(_words(name))
    cat_w = set(_words(row["category"]))
    path_w = set(_words(row["path"]))
    total = 0.0
    for t in terms:
        if t in name_w:
            total += 3.0
        elif t in cat_w:
            total += 2.0
        elif t in path_w:
            total += 1.0
        elif any(t in w for w in path_w):
            total += 0.5
        else:
            return 0.0
    return total


def _fmt(row):
    return f"{float(row['duration_s'] or 0):6.2f}s  {row['category'][:26]:<26}  {row['path']}"


def _cmd_search(a):
    terms = [t for q in a.query for t in _words(q)]
    hits = []
    for r in load_catalog():
        d = float(r["duration_s"] or 0.0)
        if a.max is not None and d > a.max:
            continue
        if a.min is not None and d < a.min:
            continue
        if a.source and r["source"] != a.source:
            continue
        if a.wav_only and not r["path"].lower().endswith(".wav"):
            continue
        s = _score(r, terms) if terms else 1.0
        if s > 0:
            hits.append((s, -abs(d - 1.0), r))
    hits.sort(key=lambda h: (h[0], h[1]), reverse=True)
    top = [h[2] for h in hits[:a.n]]
    last_file = os.path.join(_cache_dir(), "last-search.json")
    with open(last_file, "w", encoding="utf-8") as f:
        json.dump([r["path"] for r in top], f)
    print(f"{len(hits)} hasil untuk '{' '.join(terms)}', menampilkan {len(top)}:")
    for i, r in enumerate(top, 1):
        print(f"{i:3}. {_fmt(r)}")
    if top:
        print("Unduh dengan: uv run python kit/audio/cari_sfx.py get <nomor> --out <folder>")


def _cmd_get(a):
    last_file = os.path.join(_cache_dir(), "last-search.json")
    last = json.load(open(last_file, encoding="utf-8")) if os.path.isfile(last_file) else []
    paths = []
    for item in a.items:
        if item.isdigit():
            idx = int(item)
            if not 1 <= idx <= len(last):
                sys.exit(f"Nomor {idx} tidak ada di hasil pencarian terakhir ({len(last)} hasil).")
            paths.append(last[idx - 1])
        else:
            paths.append(item)
    res = download_sfx(paths, a.out, verify_sha=a.verify_sha)
    for rel, info in res.items():
        tag = "SHA_OK" if a.verify_sha else "OK"
        print(f"[{tag}] {info['local']} ({info['duration_s']:.2f}s | {info['sha256'][:12]})")


def _cmd_categories(a):
    counts = {}
    for r in load_catalog():
        key = f"{r['source']}/{r['category']}"
        counts[key] = counts.get(key, 0) + 1
    word = (a.word or "").lower()
    for k, v in sorted(counts.items()):
        if word in k.lower():
            print(f"{v:5}  {k}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="cari efek suara CC0")
    s.add_argument("query", nargs="*")
    s.add_argument("-n", type=int, default=10)
    s.add_argument("--max", type=float, help="durasi maksimum (detik)")
    s.add_argument("--min", type=float, help="durasi minimum (detik)")
    s.add_argument("--source", help="filter sumber, mis. sfx-kit / plinkfx")
    s.add_argument("--wav-only", action="store_true", help="hanya file .wav")
    s.set_defaults(fn=_cmd_search)

    g = sub.add_parser("get", help="unduh file hasil pencarian atau path langsung")
    g.add_argument("items", nargs="+")
    g.add_argument("--out", default="explore/cache/free-sfx/dl")
    g.add_argument("--verify-sha", action="store_true", default=True)
    g.add_argument("--no-verify-sha", dest="verify_sha", action="store_false")
    g.set_defaults(fn=_cmd_get)

    c = sub.add_parser("categories", help="daftar kategori beserta jumlah file")
    c.add_argument("word", nargs="?")
    c.set_defaults(fn=_cmd_categories)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
