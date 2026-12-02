# Sony Villa Ambika 2

Website for Sony Villa Ambika 2, a private 3BHK villa with a swimming pool at Ambika Farms 2, Bazargaon, Nagpur. Live at https://sonyvilla.github.io (GitHub Pages, served from `docs/`).

## Updating the site

- Text in English, Hindi and Marathi: edit `src/strings/en.json`, `hi.json`, `mr.json`.
- Layout: `src/template.html`. Styles: `docs/assets/css/site.css`. Script: `docs/assets/js/site.js`.
- Photos: save them as `docs/assets/img/<key>-<width>.webp` (keys `hero`, `stay`, `party`, `shoot`; widths 480, 960, 1600). A missing photo shows a labeled placeholder.
- Rebuild the three pages after any change: `python3 tools/build.py`.
- Route map: `python3 tools/make_map.py` regenerates `src/map/map.json` from the OpenStreetMap data in `src/map/`.

Map data © OpenStreetMap contributors (ODbL). Fonts: see `docs/assets/fonts/LICENSE.md`.
