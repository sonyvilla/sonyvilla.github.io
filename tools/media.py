#!/usr/bin/env python3
"""Turn the owner's photos and clips into web files, per src/media.json.

Photos -> docs/assets/img/<key>-<width>.webp (480 and the source width up to 1600; metadata stripped)
Clips  -> docs/assets/media/<key>.mp4 (H.264, 360px wide, 700 kbps, no audio, max 8 s)
          and docs/assets/media/<key>.webp (poster from the first frame)
Share  -> docs/assets/img/og.jpg (1200x630 crop of the hero photo)

Needs macOS tools: sips, qlmanage, cwebp (Homebrew), and tools/.clip (swiftc -O tools/clip.swift -o tools/.clip).
Run: python3 tools/media.py   then   python3 tools/build.py
"""
import json
import os
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "photos")
IMG = os.path.join(ROOT, "docs", "assets", "img")
MED = os.path.join(ROOT, "docs", "assets", "media")
IMPECCABLE = os.path.expanduser("~/.claude/plugins/cache/impeccable/impeccable/4.8.2/skills/impeccable/scripts/impeccable")


def run(*cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def width_of(path):
    out = subprocess.run(["sips", "-g", "pixelWidth", path], capture_output=True, text=True).stdout
    return int(out.split()[-1])


def origin(path, src_name):
    # Provenance for a supplied (not generated) raster: record where it came from.
    if os.path.exists(IMPECCABLE):
        subprocess.run([IMPECCABLE, "embed-prompt", path, "--prompt",
                        f"Origin: photo supplied by the villa owner's family (guest and owner photos, used with permission), "
                        f"source file {src_name}; resized and re-encoded, not generated."],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def webp(src, dst, w, quality=78):
    with tempfile.TemporaryDirectory() as t:
        tmp = os.path.join(t, "r.png")
        run("sips", "-s", "format", "png", "--resampleWidth", str(w), src, "--out", tmp)
        run("cwebp", "-q", str(quality), "-metadata", "none", tmp, "-o", dst)


def main(photos_only=False):
    m = json.load(open(os.path.join(ROOT, "src", "media.json"), encoding="utf-8"))
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(MED, exist_ok=True)
    for key, p in m["photos"].items():
        src = os.path.join(SRC, p["src"])
        sw = width_of(src)
        widths = sorted({min(480, sw), min(sw, 1600)})
        for w in widths:
            dst = os.path.join(IMG, f"{key}-{w}.webp")
            webp(src, dst, w)
            origin(dst, p["src"])
        print("photo", key, widths)

    hero = os.path.join(SRC, m["photos"]["hero"]["src"])
    with tempfile.TemporaryDirectory() as t:
        w = width_of(hero)
        crop = os.path.join(t, "c.jpg")
        h = round(w * 630 / 1200)
        # crop a 1200:630 band around the pool (lower middle of the portrait photo)
        out = subprocess.run(["sips", "-g", "pixelHeight", hero], capture_output=True, text=True).stdout
        H = int(out.split()[-1])
        top = max(0, min(H - h, round(H * 0.62 - h / 2)))
        run("sips", "--cropOffset", str(top), "0", "-c", str(h), str(w), hero, "--out", crop)
        run("sips", "-z", "630", "1200", "-s", "format", "jpeg", "-s", "formatOptions", "82", crop, "--out", os.path.join(IMG, "og.jpg"))
        origin(os.path.join(IMG, "og.jpg"), m["photos"]["hero"]["src"])
    print("share image og.jpg")

    if photos_only:
        return
    clip = os.path.join(ROOT, "tools", ".clip")
    for v in m["videos"]:
        src = os.path.join(SRC, v["src"])
        run(clip, src, os.path.join(MED, f"{v['key']}.mp4"), "360", "700", str(v.get("max", 8)))
        with tempfile.TemporaryDirectory() as t:
            run("qlmanage", "-t", "-s", "720", "-o", t, src)
            thumb = os.path.join(t, os.path.basename(src) + ".png")
            dst = os.path.join(MED, f"{v['key']}.webp")
            webp(thumb, dst, 360, 72)
            origin(dst, v["src"])
        print("clip", v["key"])


def film(m):
    f = m.get("film")
    if not f:
        return
    src = os.path.join(SRC, f["src"])
    run(os.path.join(ROOT, "tools", ".clip"), src, os.path.join(MED, f"{f['key']}.mp4"),
        str(f.get("width", 720)), str(f.get("kbps", 900)), str(f.get("max", 40)), str(f.get("start", 0)))
    with tempfile.TemporaryDirectory() as t:
        run(os.path.join(ROOT, "tools", ".frames"), src, t, str(f.get("poster_at", f.get("start", 0))))
        jpg = next(os.path.join(t, x) for x in os.listdir(t) if x.endswith(".jpg"))
        dst = os.path.join(MED, f"{f['key']}.webp")
        webp(jpg, dst, int(f.get("width", 720)), 74)
        origin(dst, f["src"])
    for x in os.listdir(MED):
        if ".sb-" in x:
            os.remove(os.path.join(MED, x))
    print("film", f["key"])


if __name__ == "__main__":
    import sys
    if "--film-only" in sys.argv:
        film(json.load(open(os.path.join(ROOT, "src", "media.json"), encoding="utf-8")))
    elif "--photos-only" in sys.argv:
        main(photos_only=True)
    else:
        main()
        film(json.load(open(os.path.join(ROOT, "src", "media.json"), encoding="utf-8")))
