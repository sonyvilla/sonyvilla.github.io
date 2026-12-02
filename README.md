# Sony Villa Ambika 2

Website for Sony Villa Ambika 2, a private 3BHK villa with a swimming pool at Ambika Farms 2, Bazargaon, Nagpur. Live at https://sonyvilla.github.io (GitHub Pages, served from `docs/`).

## Updating the site

- Text in English, Hindi and Marathi: edit `src/strings/en.json`, `hi.json`, `mr.json`.
- Layout: `src/template.html`. Styles: `docs/assets/css/site.css`. Script: `docs/assets/js/site.js`.
- Photos and clips: put the originals in `photos/` (not committed), say which goes where in `src/media.json`, then run `python3 tools/media.py` (needs macOS, `cwebp`, and `swiftc -O tools/clip.swift -o tools/.clip` once). It writes resized WebP photos, H.264 clips with posters, and the share image `og.jpg`.
- Rebuild the three pages after any change: `python3 tools/build.py`.
- Route map: `python3 tools/make_map.py` regenerates `src/map/map.json` from the OpenStreetMap data in `src/map/`.

Map data © OpenStreetMap contributors (ODbL). Fonts: see `docs/assets/fonts/LICENSE.md`.
