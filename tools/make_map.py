#!/usr/bin/env python3
"""Make the 'Where' route map from OpenStreetMap data.

Inputs (kept in the repo so the map can be rebuilt offline):
  src/map/osm.json    roads around Bazargaon from the Overpass API (ODbL, (c) OpenStreetMap contributors)
  src/map/route.json  driving route Nagpur -> Ambika Farms 2 main entrance from the OSRM demo server
                      (built on OSM data). OSM has no roads inside the layout that reach the villa, so the
                      last stretch, entrance -> villa, is drawn as a dashed line, not as turns.
Output:
  src/map/map.json    viewBox, road paths, route path, turn points (as fractions of the route), label anchors

Run: python3 tools/make_map.py   (then python3 tools/build.py)
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, "src", "map")

# Map extent (lat/lon) and the villa point from the owner's shared location (Plus Code 7JHW4QCC+8VW)
LAT_MIN, LAT_MAX, LON_MIN, LON_MAX = 21.1180, 21.1410, 78.7640, 78.7860
VILLA = (21.120863, 78.772203)
# Ambika Farms 2 main entrance, from the owner (the southern lane off SH 250 is fenced)
ENTRANCE = (21.126258629118052, 78.77327053856587)
LAT0 = (LAT_MIN + LAT_MAX) / 2
K = 0.5  # viewBox units per metre

def xy(lat, lon):
    x = (lon - LON_MIN) * math.cos(math.radians(LAT0)) * 111320 * K
    y = (LAT_MAX - lat) * 110574 * K
    return round(x, 1), round(y, 1)

W, H = xy(LAT_MIN, LON_MAX)

def inside(lat, lon, pad=0.002):
    return LAT_MIN - pad <= lat <= LAT_MAX + pad and LON_MIN - pad <= lon <= LON_MAX + pad

def path(points):
    return "M" + " L".join(f"{x} {y}" for x, y in points)

def main():
    osm = json.load(open(os.path.join(MAP, "osm.json")))["elements"]
    roads = {"trunk": [], "main": [], "minor": []}
    for e in osm:
        t = e.get("tags", {})
        hw = t.get("highway")
        if e["type"] != "way" or not hw or "geometry" not in e:
            continue
        if not any(inside(g["lat"], g["lon"]) for g in e["geometry"]):
            continue
        cls = "trunk" if hw.startswith("trunk") else "main" if hw in ("primary", "secondary", "tertiary") else "minor"
        roads[cls].append(path([xy(g["lat"], g["lon"]) for g in e["geometry"]]))

    route = json.load(open(os.path.join(MAP, "route.json")))["routes"][0]
    coords = [(c[1], c[0]) for c in route["geometry"]["coordinates"]]
    first = next(i for i, (la, lo) in enumerate(coords) if inside(la, lo, pad=0))
    outer = [xy(la, lo) for la, lo in coords[first:]]
    vx, vy = xy(*VILLA)
    inner = [outer[-1], (vx, vy)]
    pts = outer + [(vx, vy)]
    # cumulative length so each turn can be placed as a fraction of the whole drive (outer + inner)
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    total = cum[-1]
    outer_frac = round(cum[len(outer) - 1] / total, 4)

    def frac_at(lat, lon):
        px, py = xy(lat, lon)
        i = min(range(len(pts)), key=lambda k: (pts[k][0] - px) ** 2 + (pts[k][1] - py) ** 2)
        return round(cum[i] / total, 4), pts[i]

    steps = route["legs"][0]["steps"]
    turns = []
    for s in steps[-3:-1]:  # left onto SH 250, right into the main entrance
        la, lo = s["maneuver"]["location"][1], s["maneuver"]["location"][0]
        f, p = frac_at(la, lo)
        turns.append({"at": f, "x": p[0], "y": p[1], "type": s["maneuver"]["type"], "modifier": s["maneuver"].get("modifier", "")})
    turns.append({"at": 1.0, "x": vx, "y": vy, "type": "arrive", "modifier": ""})

    # SH 250 label: beside the road, at the point 60% along the drive
    k = min(range(len(cum)), key=lambda i: abs(cum[i] / total - 0.60))
    sh250_label = (round(100 * pts[k][0] / W + 21, 2), round(100 * pts[k][1] / H, 2))
    pct = lambda x, y: (round(100 * x / W, 2), round(100 * y / H, 2))
    def road_label_anchor(cls, lat, lon):
        return pct(*xy(lat, lon))

    out = {
        "viewBox": [W, H],
        "roads": roads,
        "route": path(outer),
        "inner": path(inner),
        "motion": path(pts),
        "outerFrac": outer_frac,
        "routeLength": round(total, 1),
        "turns": turns,
        "villa": [vx, vy],
        "labels": {
            # anchors in % of the map box; text comes from the language strings
            "nh53": pct(*xy(21.1392, 78.7805)),
            "sh250": sh250_label,
            "village": pct(*xy(21.1396, 78.7702)),
            "nagpur": pct(*xy(21.1355, 78.7852)),
            "villa": pct(vx, vy),
            "gate": pct(*xy(*ENTRANCE)),
        },
    }
    with open(os.path.join(MAP, "map.json"), "w") as f:
        json.dump(out, f)
    print(f"map {W}x{H} units, roads {sum(len(v) for v in roads.values())}, route {total:.0f} units, turns at {[t['at'] for t in turns]}")

if __name__ == "__main__":
    main()
