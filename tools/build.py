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


def media():
    p = os.path.join(SRC, "media.json")
    return json.loads(read(p)) if os.path.exists(p) else {"photos": {}, "gallery": [], "videos": []}


def widths_for(key):
    d = os.path.join(OUT, "assets", "img")
    if not os.path.isdir(d):
        return []
    ws = []
    for f in os.listdir(d):
        m = re.fullmatch(re.escape(key) + r"-(\d+)\.webp", f)
        if m:
            ws.append(int(m.group(1)))
    return sorted(ws)


def img_tag(key, lang, meta, cls="", eager=False, sizes="(min-width: 900px) 1040px, 100vw"):
    have = widths_for(key)
    p = meta["photos"].get(key, {})
    alt = p.get("alt", {}).get(lang) or p.get("alt", {}).get("en", "")
    srcset = ", ".join(f"/assets/img/{key}-{w}.webp {w}w" for w in have)
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    pos = f' style="object-position:{p["pos"]}"' if p.get("pos") else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/assets/img/{key}-{have[-1]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'alt="{esc(alt)}" decoding="async"{load}{pos}>')


def photo(key, label, lang, meta, cls="photo"):
    if not widths_for(key):
        return (f'<figure class="{cls} ph" role="img" aria-label="{esc(label)}">'
                f'<span>{esc(label)}</span></figure>')
    return f'<figure class="{cls}">{img_tag(key, lang, meta, sizes="(min-width: 900px) 600px, 100vw")}</figure>'


def hero(lang, meta):
    keys = [k for k in meta.get("hero_set", ["hero"]) if widths_for(k)]
    if not keys:
        return photo("hero", "Photo · pool at night", lang, meta)
    if len(keys) == 1:
        return f'<figure class="photo hero-photo">{img_tag(keys[0], lang, meta, eager=True)}</figure>'
    items = "".join(
        f'<li><figure class="photo">{img_tag(k, lang, meta, eager=(i == 0), sizes="(min-width: 900px) 320px, 86vw")}</figure></li>'
        for i, k in enumerate(keys))
    return f'<ul class="hero-strip">{items}</ul>'


def gallery(lang, s, meta):
    shots = [k for k in meta.get("gallery", []) if widths_for(k)]
    vids = [v for v in meta.get("videos", []) if os.path.exists(os.path.join(OUT, "assets", "media", v["key"] + ".mp4"))]
    if not shots and not vids and not meta.get("film"):
        return ""
    out = f'  <section class="gallery" aria-labelledby="gal-h">\n    <h2 id="gal-h">{esc(s["gallery_h"])}</h2>\n'
    fm = meta.get("film")
    if fm and os.path.exists(os.path.join(OUT, "assets", "media", fm["key"] + ".mp4")):
        cap = esc(fm["cap"].get(lang, fm["cap"]["en"]))
        out += (f'    <figure class="tour-film"><video src="/assets/media/{fm["key"]}.mp4" poster="/assets/media/{fm["key"]}.webp" '
                f'muted playsinline loop preload="none" controls aria-label="{cap}"></video><figcaption>{cap}</figcaption></figure>\n')
    if shots:
        lis = "".join(f'<li><figure class="shot">{img_tag(k, lang, meta, sizes="(min-width: 900px) 340px, 50vw")}</figure></li>' for k in shots)
        out += f'    <ul class="shots n{len(shots)}">{lis}</ul>\n'
    if vids:
        lis = "".join(
            f'<li><figure class="clip"><video src="/assets/media/{v["key"]}.mp4" poster="/assets/media/{v["key"]}.webp" '
            f'muted playsinline loop preload="none" controls aria-label="{esc(v["cap"].get(lang, v["cap"]["en"]))}"></video>'
            f'<figcaption>{esc(v["cap"].get(lang, v["cap"]["en"]))}</figcaption></figure></li>'
            for v in vids)
        out += f'    <h3 class="tour-h">{esc(s["tour_h"])}</h3>\n    <ul class="tour">{lis}</ul>\n'
    return out + "  </section>\n"


def reviews(lang, s):
    """Guest quotes from src/reviews.json: one lead quote, then the rest. Real Google reviews only."""
    p = os.path.join(SRC, "reviews.json")
    if not os.path.exists(p):
        return ""
    r = json.loads(read(p))
    star = icon("star", "i-star")
    stars = f'<span class="stars" role="img" aria-label="{esc(s["said_stars"])}">{star * 5}</span>'

    def quote_of(q, cls):
        return (f'<figure class="{cls}"><blockquote><p>{esc(q.get(lang) or q["en"])}</p></blockquote>'
                f'<figcaption>{stars}<span class="said-name">{esc(q["name"])}</span></figcaption></figure>')
    lis = "".join(f"<li>{quote_of(q, 'said-q')}</li>" for q in r["list"])
    return (f'  <section class="said" aria-labelledby="said-h">\n    <h2 id="said-h">{esc(s["said_h"])}</h2>\n'
            f'    {quote_of(r["lead"], "said-lead")}\n'
            f'    <ul class="said-list">{lis}</ul>\n'
            f'    <p class="said-src">{esc(s["said_src"])} <a href="{esc(r["listing"])}">{esc(s["said_more"])}</a></p>\n'
            f'  </section>\n')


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
            + (f'<path class="route-inner" d="{m["inner"]}"/>' if m.get("inner") else '') +
            f'<path class="route-motion" d="{m["motion"]}" data-outer="{m["outerFrac"]}"/>'
            f'</svg>{turns}'
            f'<span class="villa-pin" style="left:{100 * vx / W:.2f}%;top:{100 * vy / H:.2f}%"></span>'
            + lbl("nh53", "road", s["lbl_nh53"]) + lbl("sh250", "road", s["lbl_sh250"])
            + lbl("village", "place", s["lbl_village"]) + lbl("nagpur", "dir", s["lbl_nagpur"])
            + lbl("villa", "home", s["lbl_villa"]) + lbl("gate", "gate", s["lbl_gate"])
            + '<span class="car" aria-hidden="true"><svg viewBox="0 0 30 16" focusable="false">'
              '<rect x="1" y="2" width="28" height="12" rx="4" class="body"/>'
              '<rect x="17" y="4" width="6" height="8" rx="1.5" class="glass"/>'
              '<rect x="6" y="4" width="5" height="8" rx="1.5" class="glass"/>'
              '<rect x="26.5" y="3" width="2" height="3" rx="1" class="lamp"/><rect x="26.5" y="10" width="2" height="3" rx="1" class="lamp"/>'
              '</svg></span>'
            + f'<figcaption class="credit">{esc(s["map_credit"])} © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a></figcaption>'
            + '</figure>')


HEAD_SCRIPT = (
    # Before first paint on "/": send a returning visitor to their saved language,
    # or mark a first visit so the language chooser covers the page.
    "<script>(function(){try{var v=localStorage.getItem('sv-lang');"
    "if(v==='hi'||v==='mr'){location.replace('/'+v+'/');return}"
    "if(!v&&!location.hash)document.documentElement.classList.add('choosing')}catch(e){}})();</script>\n"
)


def chooser(strand_l, strand_r):
    opts = [("en", "/", "English", "Continue in English"),
            ("hi", "/hi/", "हिंदी", "हिंदी में देखें"),
            ("mr", "/mr/", "मराठी", "मराठीत पाहा")]
    items = "".join(
        f'<li><a href="{path}" lang="{code}" hreflang="{code}"><b>{label}</b><small>{sub}</small></a></li>'
        for code, path, label, sub in opts)
    return ('<div class="chooser" role="dialog" aria-modal="true" aria-labelledby="choose-h">\n'
            '  <div class="string" aria-hidden="true"></div>\n'
            f'  {strand_l}\n  {strand_r}\n'
            '  <p class="choose-name"><span class="n1">Sony Villa</span> <span class="n2">Ambika 2</span></p>\n'
            '  <h2 class="choose-h" id="choose-h"><span lang="en">Choose your language</span> '
            '<span lang="hi">अपनी भाषा चुनें</span> <span lang="mr">तुमची भाषा निवडा</span></h2>\n'
            f'  <ul class="choose-list">{items}</ul>\n'
            '</div>\n')


def langs(cur, suffix=""):
    out = []
    for code, label, path in LANGS:
        attr = ' aria-current="page"' if code == cur else ""
        out.append(f'<a href="{path}{suffix}" lang="{code}" hreflang="{code}"{attr}>{label}</a>')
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
        "hasMap": "https://maps.app.goo.gl/MBNQB7gGDncr3UQR6",
        "geo": {"@type": "GeoCoordinates", "latitude": 21.121536, "longitude": 78.771468},
    }
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build():
    tpl = read(SRC, "template.html")
    rules_tpl = read(SRC, "rules.html")
    strands = re.findall(r'<svg class="strand [lr]".*?</svg>', tpl)
    meta = media()
    v = time.strftime("%Y%m%d%H%M")
    def alts(suffix=""):
        a = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{p}{suffix}">' for c, _, p in LANGS)
        return a + f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/{suffix}">'
    alternates = alts()
    og = os.path.join(OUT, "assets", "img", "og.jpg")
    og_tag = f'<meta property="og:image" content="{BASE}/assets/img/og.jpg">' if os.path.exists(og) else ""
    mp = os.path.join(SRC, "map", "map.json")
    turn_at = [t["at"] for t in json.loads(read(mp))["turns"]] if os.path.exists(mp) else [0, 0, 0, 1]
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
            "@reviews": reviews(code, s),
            "@hero": hero(code, meta),
            "@head_script": HEAD_SCRIPT if code == "en" else "",
            "@chooser": chooser(*strands) if code == "en" else "",
            "@map": route_map(s),
            "@nav_icon": icon("navigate", "i-nav"), "@replay_icon": icon("replay", "i-replay"),
            "@rules": path + "rules/", "@home": path,
            "@t1": str(turn_at[0]), "@t2": str(turn_at[1]), "@t3": str(turn_at[2]),
        }

        def sub(m):
            key = m.group(1)
            if key.startswith("@ic:"):
                return icon("fac-" + key[4:], "i-fac")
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
        # Rules and guidelines page for this language
        rep.update({"@url": url + "rules/", "@alternates": alts("rules/"), "@langs": langs(code, "rules/"),
                    "@head_script": "", "@chooser": ""})
        page = re.sub(r"\{\{([^}]+)\}\}", sub, rules_tpl)
        dest = os.path.join(OUT, path.strip("/"), "rules", "index.html")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(page)
        print("wrote", os.path.relpath(dest, ROOT))


if __name__ == "__main__":
    build()
