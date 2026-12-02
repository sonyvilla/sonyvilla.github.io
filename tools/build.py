#!/usr/bin/env python3
"""Build the static site into docs/ from src/.

Usage: python3 tools/build.py

Reads src/template.html, src/strings/{en,hi,mr}.json, src/icons/*.path and
src/photos.json (optional), and writes docs/index.html, docs/hi/index.html and
docs/mr/index.html. Photos are looked up in docs/assets/img/ as
<key>-<width>.webp (see tools/photos.py); a missing photo renders a labeled
placeholder.
"""
import html
import json
import os
import re
import time
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "docs")
BASE = "https://sonyvilla.github.io"
WA_NUMBER = "919420137959"
LANGS = [("en", "English", "/"), ("hi", "हिंदी", "/hi/"), ("mr", "मराठी", "/mr/")]
WIDTHS = [480, 960, 1600]
IG = "https://www.instagram.com/sony_villa_bazaragaon_nagpur/"


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def esc(s):
    return html.escape(s, quote=True)


def icon(name, cls):
    d = read(SRC, "icons", f"{name}.path").strip()
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{d}"/></svg>'


def photos_meta():
    p = os.path.join(SRC, "photos.json")
    return json.loads(read(p)) if os.path.exists(p) else {}


def photo(key, label, lang, meta, cls="photo"):
    have = [w for w in WIDTHS if os.path.exists(os.path.join(OUT, "assets", "img", f"{key}-{w}.webp"))]
    if not have:
        return (f'<figure class="{cls} ph" role="img" aria-label="{esc(label)}">'
                f'<span>{esc(label)}</span></figure>')
    alt = meta.get(key, {}).get("alt", {}).get(lang) or meta.get(key, {}).get("alt", {}).get("en", "")
    srcset = ", ".join(f"/assets/img/{key}-{w}.webp {w}w" for w in have)
    eager = ' fetchpriority="high"' if key == "hero" else ' loading="lazy"'
    return (f'<figure class="{cls}"><img src="/assets/img/{key}-{have[-1]}.webp" srcset="{srcset}" '
            f'sizes="(min-width: 900px) 1040px, 100vw" alt="{esc(alt)}" decoding="async"{eager}></figure>')


def gallery(lang, s, meta):
    items = meta.get("gallery", [])
    if not items:
        return ""
    figs = "\n".join(f"      <li>{photo(k, k, lang, meta, 'shot')}</li>" for k in items)
    return (f'  <section class="gallery" aria-labelledby="gal-h">\n    <h2 id="gal-h">{esc(s["gallery_h"])}</h2>\n'
            f'    <ul>\n{figs}\n    </ul>\n  </section>\n')


def route_map(s):
    p = os.path.join(SRC, "map", "map.json")
    if not os.path.exists(p):
        return ""
    m = json.loads(read(p))
    W, H = m["viewBox"]
    roads = "".join(f'<path class="rd {cls}" d="{d}"/>' for cls in ("minor", "main", "trunk") for d in m["roads"][cls])
    L = m["labels"]
    def lbl(key, cls, text):
        x, y = L[key]
        return f'<span class="lbl {cls}" style="left:{x}%;top:{y}%">{esc(text)}</span>'
    turns = "".join(
        f'<span class="turn" data-at="{t["at"]}" style="left:{100 * t["x"] / W:.2f}%;top:{100 * t["y"] / H:.2f}%"></span>'
        for t in m["turns"][:-1])
    vx, vy = m["villa"]
    return (f'<figure class="map" style="aspect-ratio:{W} / {H}">'
            f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(s["map_alt"])}" focusable="false">'
            f'<g class="roads">{roads}</g>'
            f'<path class="route-all" d="{m["route"]}"/>'
            f'<path class="route-done" d="{m["route"]}" pathLength="1"/>'
            f'</svg>{turns}'
            f'<span class="villa-pin" style="left:{100 * vx / W:.2f}%;top:{100 * vy / H:.2f}%"></span>'
            + lbl("nh53", "road", s["lbl_nh53"]) + lbl("sh250", "road", s["lbl_sh250"])
            + lbl("village", "place", s["lbl_village"]) + lbl("nagpur", "dir", s["lbl_nagpur"])
            + lbl("villa", "home", s["lbl_villa"])
            + '<span class="car" aria-hidden="true"><svg viewBox="0 0 30 16" focusable="false">'
              '<rect x="1" y="2" width="28" height="12" rx="4" class="body"/>'
              '<rect x="17" y="4" width="6" height="8" rx="1.5" class="glass"/>'
              '<rect x="6" y="4" width="5" height="8" rx="1.5" class="glass"/>'
              '<rect x="26.5" y="3" width="2" height="3" rx="1" class="lamp"/><rect x="26.5" y="10" width="2" height="3" rx="1" class="lamp"/>'
              '</svg></span>'
            + f'<figcaption class="credit">{esc(s["map_credit"])} © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a></figcaption>'
            + '</figure>')


def langs(cur):
    out = []
    for code, label, path in LANGS:
        attr = ' aria-current="page"' if code == cur else ""
        out.append(f'<a href="{path}" lang="{code}" hreflang="{code}"{attr}>{label}</a>')
    return "".join(out)


def ld(s, url):
    data = {
        "@context": "https://schema.org",
        "@type": "LodgingBusiness",
        "name": "Sony Villa Ambika 2",
        "description": s["desc"],
        "url": url,
        "telephone": ["+91-9373536580", "+91-9420137959"],
        "address": {"@type": "PostalAddress", "streetAddress": "Ambika Farms 2, Bazargaon",
                    "addressLocality": "Nagpur", "addressRegion": "Maharashtra", "addressCountry": "IN"},
        "sameAs": [IG],
    }
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build():
    tpl = read(SRC, "template.html")
    meta = photos_meta()
    v = time.strftime("%Y%m%d%H%M")
    alternates = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{p}">' for c, _, p in LANGS)
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    og = os.path.join(OUT, "assets", "img", "og.jpg")
    og_tag = f'<meta property="og:image" content="{BASE}/assets/img/og.jpg">' if os.path.exists(og) else ""
    mp = os.path.join(SRC, "map", "map.json")
    turn_at = [t["at"] for t in json.loads(read(mp))["turns"]] if os.path.exists(mp) else [0, 0, 0]
    for code, _, path in LANGS:
        s = json.loads(read(SRC, "strings", f"{code}.json"))
        url = BASE + path
        rep = {
            "@url": url, "@alternates": alternates, "@og_image": og_tag, "@v": v,
            "@dispfont": "YatraOne-400-latin" if code == "en" else "Kalam-700-devanagari",
            "@ld": ld(s, url), "@langs": langs(code),
            "@wa_href": esc(f"https://wa.me/{WA_NUMBER}?text={quote(s['wa_text'])}"),
            "@pin_href": esc(f"https://wa.me/{WA_NUMBER}?text={quote(s['pin_text'])}"),
            "@wa_icon": icon("whatsapp", "i-wa"), "@ig_icon": icon("instagram", "i-ig"),
            "@gallery": gallery(code, s, meta),
            "@map": route_map(s),
            "@nav_icon": icon("navigate", "i-nav"), "@replay_icon": icon("replay", "i-replay"),
            "@t1": str(turn_at[0]), "@t2": str(turn_at[1]), "@t3": str(turn_at[2]),
        }

        def sub(m):
            key = m.group(1)
            if key.startswith("@photo:"):
                _, k, label = key.split(":", 2)
                return photo(k, label, code, meta)
            if key in rep:
                return rep[key]
            if key not in s:
                raise KeyError(f"{code}: missing string {key}")
            return esc(s[key])

        page = re.sub(r"\{\{([^}]+)\}\}", sub, tpl)
        dest = os.path.join(OUT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(page)
        print("wrote", os.path.relpath(dest, ROOT))


if __name__ == "__main__":
    build()
