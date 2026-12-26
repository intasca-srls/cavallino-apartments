# Disegna sito/img/mappa.svg dalle strade di OpenStreetMap (licenza ODbL: la fonte va sempre citata sotto la mappa).
# Uso: python -E -P strumenti/mappa.py <osm.json>   (osm.json = risposta di Overpass con "out geom")
import json, sys, os, math
LON0, LON1, LAT0 = 14.2155, 14.2373, 40.8547
W, H = 900, 600
KX = W / (LON1 - LON0); KY = KX / math.cos(math.radians(40.86))
def xy(p): return ((p["lon"] - LON0) * KX, H - (p["lat"] - LAT0) * KY)
def path(g): return "M" + "L".join("%d %d" % (round(x), round(y)) for x, y in map(xy, g))
E = json.load(open(sys.argv[1], encoding="utf-8"))["elements"]
def inside(e): return any(-60 < x < W + 60 and -60 < y < H + 60 for x, y in map(xy, e["geometry"]))
ways = [e for e in E if e["type"] == "way" and inside(e)]
hw = lambda *k: "".join(path(e["geometry"]) for e in ways if e["tags"].get("highway") in k)
area = lambda k, v: "".join(path(e["geometry"]) + "Z" for e in ways if e["tags"].get(k) == v)
big, mid = hw("motorway", "motorway_link", "trunk", "trunk_link", "primary"), hw("secondary", "tertiary")
small = hw("residential", "unclassified", "living_street", "pedestrian")
via = "".join(path(e["geometry"]) for e in ways if e["tags"].get("name") == "Via Bernardo Cavallino")
R = 375 * KX / (111320 * math.cos(math.radians(40.86)))   # 375 m: copre tutta la via, il civico non si indica
cx, cy = xy({"lon": 14.2286, "lat": 40.8603})
def stop(lat, lon, name):
    x, y = xy({"lat": lat, "lon": lon})
    return ('<g transform="translate(%d %d)"><circle r="15" fill="#12314e" stroke="#fff" stroke-width="3"/><text y="7" text-anchor="middle" font-size="19" fill="#fff" stroke="none">M</text>'
            '<text x="22" y="9">%s</text></g>' % (x, y, name))
def label(lat, lon, name):
    x, y = xy({"lat": lat, "lon": lon}); return '<text x="%d" y="%d" text-anchor="middle" fill="#515b66" font-size="22">%s</text>' % (x, y, name)
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"><rect width="%d" height="%d" fill="#f1e9da"/>'
 '<path d="%s" fill="#d5e0cf"/><path d="%s" fill="#ecdcd3"/>'
 '<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="%s" stroke="#fff" stroke-width="6"/><path d="%s" stroke="#fff" stroke-width="11"/><path d="%s" stroke="#e9cd8a" stroke-width="10"/>'
 '<circle cx="%d" cy="%d" r="%d" fill="#c9962e" fill-opacity=".26" stroke="#7a5710" stroke-width="3"/><path d="%s" stroke="#1d4a73" stroke-width="8"/></g>'
 '<g font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-weight="600" font-size="25" fill="#12314e" stroke="#fffdf8" stroke-width="6" stroke-linejoin="round" paint-order="stroke">%s%s%s</g></svg>\n'
 % (W, H, W, H, area("leisure", "park"), area("amenity", "hospital"), small, mid, big, cx, cy, R, via,
    stop(40.8611696, 14.22023, "Rione Alto"), stop(40.8559498, 14.2250259, "Montedonzelli"),
    '<text x="%d" y="%d" text-anchor="middle" font-size="27">Via B. Cavallino</text>' % (cx, cy + 9)))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sito", "img", "mappa.svg")
open(out, "w", encoding="utf-8", newline="\n").write(svg); print(len(svg))
