#!/usr/bin/env python3
"""Standalone check of index.json, mirroring what the Meridian/Horizon client requires of an index
(schema 1, https URLs, plain file names with the kind's extension, 64-char lowercase SHA-256,
size 1 byte..64 MiB, key/signature agree), plus that every file URL is on this catalogue's host.

  python tools/check_index.py [index.json | https://...] [--download N]

--download N fetches N release assets and compares their SHA-256 and size with the index.
No third-party packages.
"""
import hashlib, json, random, re, sys, urllib.request

HOST = "https://github.com/10yukine/meridian-mods/releases/download/"
SITE = "https://10yukine.github.io/meridian-mods/"
DEFAULT = SITE + "index.json"
EXT = {"mod": "hmod", "modpack": "hpack", "resourcepack": "zip", "shaderpack": "zip", "datapack": "zip", "shader": "hshader"}
MAX = 64 << 20


def read(at):
    if at.startswith("https://"):
        req = urllib.request.Request(at, headers={"User-Agent": "meridian-mods-check"})
        return urllib.request.urlopen(req, timeout=30).read()
    return open(at, "rb").read()


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "meridian-mods-check"})
    return urllib.request.urlopen(req, timeout=60).read()


def main():
    args = sys.argv[1:]
    n = 0
    if "--download" in args:
        i = args.index("--download")
        n = int(args[i + 1])
        del args[i : i + 2]
    at = args[0] if args else DEFAULT
    index = json.loads(read(at))
    bad = []
    assert index["schema"] == 1, "schema must be 1"
    ids, files = set(), []
    for p in index["projects"]:
        if p["id"] in ids or not re.fullmatch(r"[a-z0-9_]{1,64}", p["id"]):
            bad.append(f"{p['id']}: bad or repeated id")
        ids.add(p["id"])
        if not (p["name"].strip() and p["license"].strip() and p["source"].startswith("https://")):
            bad.append(f"{p['id']}: needs name, licence, https source")
        for key in ("icon", *p.get("screenshots", [])):
            u = p.get(key) if key == "icon" else key
            if u and not u.startswith("https://"):
                bad.append(f"{p['id']}: image {u!r} is not https")
        if not p["versions"]:
            bad.append(f"{p['id']}: no versions")
        for v in p["versions"]:
            f, tag = v["file"], f"{p['id']}-{v['version']}"
            at_ = f"{p['id']} {v['version']}"
            if not f["url"].startswith(HOST):
                bad.append(f"{at_}: url not on {HOST}: {f['url']}")
            if not re.fullmatch(r"[0-9a-f]{64}", f.get("sha256", "")):
                bad.append(f"{at_}: sha256 missing or not lowercase hex")
            if not (1 <= f.get("size", 0) <= MAX):
                bad.append(f"{at_}: size missing or out of range")
            ext = EXT.get(p["kind"])
            if ext and not f["name"].endswith("." + ext):
                bad.append(f"{at_}: {f['name']} is not .{ext}")
            if not re.fullmatch(r"[A-Za-z0-9._+-]{1,128}", f["name"]) or f["name"].startswith("."):
                bad.append(f"{at_}: not a plain file name")
            if f["url"] != f"{HOST}{tag}/{f['name']}":
                bad.append(f"{at_}: url is not <tag>/<file>")
            if bool(p.get("key")) != bool(f.get("signature")):
                bad.append(f"{at_}: key and signature disagree")
            files.append((at_, f))
    print(f"{len(index['projects'])} projects, {len(files)} files checked")
    for at_, f in random.sample(files, min(n, len(files))):
        body = get(f["url"])
        ok = hashlib.sha256(body).hexdigest() == f["sha256"] and len(body) == f["size"]
        print("download", at_, "OK" if ok else "MISMATCH")
        if not ok:
            bad.append(f"{at_}: downloaded file does not match the index")
    for b in bad:
        print("ERROR", b)
    sys.exit(1 if bad else 0)


main()
