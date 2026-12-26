"""Draw a country map with every region outlined and one region filled in.

python3 locator_map.py DATA_DIR ISO_A3 REGION_CODE OUT.png [--disputed "CODE,CODE"] [--list]

Regions are chosen by ISO 3166-2 code (e.g. RU-PRI), because names in the data can be
duplicated or missing. --list prints the codes and names.

Only the country itself is drawn, never its neighbours. The background is transparent
unless --background is given. DATA_DIR holds ne_10m_admin_1_states_provinces.geojson
from Natural Earth (public domain).

With --city "Name,lon,lat" the region gets a light tint and a zoomed inset of the region
is added on the right, with the city's built-up area (ne_10m_urban_areas.geojson) filled in.
--max-km (default 6) limits how far the nearest built-up area may be from the city's
coordinates, so a neighbouring town is never highlighted by mistake.
"""
import argparse, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from pyproj import CRS, Transformer
from shapely.geometry import shape, box, Point
from shapely.ops import transform, unary_union

COUNTRY, DISPUTED, BORDER, HILITE = "#8E1B22", "#D3A3A5", "#F6DEDF", "#F2A900"
TINT = "#FBE3A6"

ap = argparse.ArgumentParser()
ap.add_argument("data"); ap.add_argument("iso"); ap.add_argument("region"); ap.add_argument("out")
ap.add_argument("--disputed", default="", help="comma-separated codes to hatch as disputed")
ap.add_argument("--background", default="none", help="background colour, e.g. white")
ap.add_argument("--city", help='"Name,lon,lat"')
ap.add_argument("--max-km", type=float, default=6)
ap.add_argument("--list", action="store_true", help="print region codes and names, then exit")
a = ap.parse_args()

def load(name):
    with open(os.path.join(a.data, name + ".geojson"), encoding="utf-8") as f:
        return json.load(f)["features"]

feats = [f for f in load("ne_10m_admin_1_states_provinces") if f["properties"]["adm0_a3"] == a.iso]
if a.list:
    for p in sorted((f["properties"] for f in feats), key=lambda p: p["iso_3166_2"]):
        print(p["iso_3166_2"], p.get("name"), p.get("name_en"), p.get("type_en"), sep=" | ")
    raise SystemExit
regions = [(f["properties"]["iso_3166_2"], shape(f["geometry"]).buffer(0)) for f in feats]
names = [n for n, _ in regions]
disputed = {d.strip() for d in a.disputed.split(",") if d.strip()}
for wanted in {a.region} | disputed:
    if names.count(wanted) != 1:
        raise SystemExit(f"Region {wanted!r} matches {names.count(wanted)} shapes; run with --list")

# Centre on the country, measuring longitudes across the 180 degree meridian if needed.
bounds = [g.bounds for _, r in regions for g in getattr(r, "geoms", [r])]
wraps = min(b[0] for b in bounds) < -170 and max(b[2] for b in bounds) > 170
fix = (lambda x: x + 360 if x < 0 else x) if wraps else (lambda x: x)
lons = [fix(x) for b in bounds for x in (b[0], b[2])]
lats = [y for b in bounds for y in (b[1], b[3])]
lon0, lat0 = (min(lons) + max(lons)) / 2, (min(lats) + max(lats)) / 2
span = max(lats) - min(lats)
if abs(lat0) > 20:
    proj = f"+proj=lcc +lat_1={min(lats)+span/6} +lat_2={max(lats)-span/6} +lat_0={lat0} +lon_0={lon0}"
else:
    proj = f"+proj=laea +lat_0={lat0} +lon_0={lon0}"
to_xy = Transformer.from_crs("EPSG:4326", CRS.from_proj4(proj + " +datum=WGS84 +units=m"), always_xy=True).transform

# Cut shapes on the projection's seam so none smear across the map.
seam = (lon0 + 180 + 180) % 360 - 180
cut = box(seam - .05, -90, seam + .05, 90)
keep = box(-180, max(-85, lat0 - 60), 180, min(89, lat0 + 60))
def project(g):
    return transform(to_xy, g.intersection(keep).difference(cut).segmentize(1.0)).buffer(0)

def patch(g, ax=None, **kw):
    ax = ax or main
    verts, codes = [], []
    for poly in getattr(g, "geoms", [g]):
        if poly.geom_type != "Polygon" or poly.is_empty: continue
        for ring in [poly.exterior, *poly.interiors]:
            c = list(ring.coords); verts += c
            codes += [Path.MOVETO] + [Path.LINETO] * (len(c) - 2) + [Path.CLOSEPOLY]
    if verts: ax.add_patch(PathPatch(Path(verts, codes), **kw))

shapes = [(n, project(g)) for n, g in regions]
x0, y0, x1, y1 = unary_union([g for _, g in shapes]).bounds
px, py = (x1 - x0) * .04, (y1 - y0) * .06
w, h = x1 - x0 + 2 * px, y1 - y0 + 2 * py
fig = plt.figure(figsize=(12, 12 * h / w)); main = fig.add_axes([0, 0, 1, 1])
main.set_xlim(x0 - px, x1 + px); main.set_ylim(y0 - py, y1 + py); main.set_aspect("equal"); main.axis("off")
for n, g in shapes:
    if n in disputed: patch(g, fc=DISPUTED, ec="white", lw=.5, hatch="////")
    else: patch(g, fc=COUNTRY, ec=BORDER, lw=.6)
patch(dict(shapes)[a.region], fc=TINT if a.city else HILITE, ec="white", lw=1.4, zorder=5)

if a.city:
    name, lon, lat = a.city.rsplit(",", 2)
    region = dict(shapes)[a.region]
    centre = project(Point(float(lon), float(lat)).buffer(.0001)).centroid
    urban = [project(shape(f["geometry"]).buffer(0)) for f in load("ne_10m_urban_areas")
             if shape(f["geometry"]).distance(Point(float(lon), float(lat))) < .5]
    best = min(urban, key=centre.distance, default=None)
    if best is None or centre.distance(best) > a.max_km * 1000:
        km = "none nearby" if best is None else f"{centre.distance(best) / 1000:.0f} km away"
        raise SystemExit(f"No built-up area shape for {name} (nearest: {km})")
    city = best
    patch(city, fc=HILITE, ec=HILITE, lw=.8, zorder=6)
    # Widen the figure and put the inset in the new space on the right.
    fw, fh = fig.get_size_inches(); side = 5.2
    fig.set_size_inches(fw + side, fh); main.set_position([0, 0, fw / (fw + side), 1])
    inset = fig.add_axes([(fw + .1) / (fw + side), .1, (side - .3) / (fw + side), .8]); inset.axis("off")
    # Zoom to the region, but no wider than 14 times the city so its shape stays visible.
    bx0, by0, bx1, by1 = city.bounds; size = max(bx1 - bx0, by1 - by0)
    rx0, ry0, rx1, ry1 = region.union(city).bounds
    half = min(max(rx1 - rx0, ry1 - ry0) * .54, size * 7)
    cx, cy = ((rx0 + rx1) / 2, (ry0 + ry1) / 2) if half < size * 7 else ((bx0 + bx1) / 2, (by0 + by1) / 2)
    patch(region, inset, fc=TINT, ec="#B98A2E", lw=1.2)
    patch(city, inset, fc=HILITE, ec="#7A4E00", lw=1.2, zorder=6)
    inset.set_xlim(cx - half, cx + half); inset.set_ylim(cy - half, cy + half); inset.set_aspect("equal")
    inset.annotate(name, ((bx0 + bx1) / 2, by1), xytext=(0, 5), textcoords="offset points", ha="center",
                   fontsize=20, fontweight="bold", color="#2A1416", zorder=7)

fig.savefig(a.out, dpi=200, facecolor=a.background)
print(f"{len(regions)} regions, {len(disputed)} disputed, highlighted {a.region}")
