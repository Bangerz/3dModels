"""Trees for Stimpson Park and the Moorooka Lions park (Moolabin Creek), to match the satellite's canopy (Ash, 30 November 2026:
"Using street view and satellite make improvements to areas of the model which are not yet recognisable").
python3 parks_bush.py town.json parcels.geojson out.json [--write]   (out.json: the trees planted; --write adds them to town.json.
Run it once: a second run counts the first run's trees as old ones and fills the gaps between them)
Stimpson Park: a row of big gums along Ipswich Road, a dense south-west corner, a looser row along Beaudesert Road, a few in the
open middle (its paths, memorial and shelter stay open). The Lions park: bush along the creek, a clearing round the playground and
its shelters, a grassy strip by Ipswich Road."""
import sys, json, base64, math, random
import numpy as np
from shapely.geometry import shape, Point, Polygon, LineString
from shapely.ops import unary_union
T = json.load(open(sys.argv[1])); names = T['names']; o, mpd = T['meta']['origin'], T['meta']['metresPerDegree']
G = json.load(open(sys.argv[2])); lots = {}
for f in G['features']:
    lp = f['properties']['lotplan']
    if lp in ('506SL4101', '508SL1195', '507SL1195', '717SL4101', '900RP842919'):
        g = shape(f['geometry']); polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
        lots[lp] = unary_union([Polygon([((lo - o[0]) * mpd[0], -(la - o[1]) * mpd[1]) for lo, la in p.exterior.coords]) for p in polys])
stimpson = unary_union([lots['508SL1195'], lots['507SL1195']]); lions = unary_union([lots['506SL4101'], lots['900RP842919'], lots['717SL4101']])
roads = []
for r in T['roads']:
    p = np.array(r[5], float).reshape(-1, 2) / 10
    if len(p) > 1: roads.append((LineString(p), r[3] / 20, r[0], names[r[4]] if 0 <= r[4] < len(names) else ''))
area = unary_union([stimpson, lions]).buffer(30)
road_keep = unary_union([ls.buffer(hw + 3.0) for ls, hw, c, n in roads if ls.distance(area) < 5])
ipswich = unary_union([ls for ls, hw, c, n in roads if n == 'Ipswich Road' and ls.distance(area) < 5])
bb = np.frombuffer(base64.b64decode(T['buildings']), np.int16).astype(np.int64); i = 0; blds = []
while i < len(bb):
    k = int(bb[i]); p = bb[i + 7:i + 7 + 2 * k].reshape(-1, 2) / 10; i += 7 + 2 * k
    if k >= 3:
        P = Polygon(p)
        if P.distance(area) < 5: blds.append(P)
bld_keep = unary_union([P.buffer(4.0) for P in blds])
A = np.frombuffer(base64.b64decode(T['trees']), np.int16).astype(np.int64).reshape(-1, 3)
tx, tz = A[:, 0] / 4, A[:, 1] / 4
near = (tx > -700) & (tx < -250) & (tz > -1160) & (tz < -820); old = list(zip(tx[near], tz[near]))
# Stimpson Park's own things to keep clear: Flick's walk, the pigeon, the bollards along Beaudesert Road
flick = LineString([(-309, -962), (-311, -933), (-330, -933), (-318.4, -946.1), (-309, -962)]).buffer(3.0)
pigeon = Point(-318, -948).buffer(6.0)
keep = unary_union([road_keep, bld_keep, flick, pigeon])
# Stimpson Park's edges (the lot's corners): south-west by Colebrook Avenue and Ipswich Road, south-east, north
SW, SE, N = np.array([-426.0, -866.0]), np.array([-327.0, -848.0]), np.array([-297.0, -1029.0])
west = LineString([SW, N]); east = LineString([SE, N]); south = LineString([SW, SE])
rng = random.Random(20261201); new = []
def free(x, z, gap):
    q = Point(x, z)
    if keep.contains(q): return False
    if any((x - a) ** 2 + (z - b) ** 2 < gap * gap for a, b in old): return False
    if any((x - a) ** 2 + (z - b) ** 2 < gap * gap for a, b, *_ in new): return False
    return True
def plant(x, z, kind, h): new.append((x, z, kind, h))
def gum(): return (0, rng.uniform(13, 20)) if rng.random() < 0.7 else (1, rng.uniform(8.5, 12))
# Stimpson Park, by distance from its west (Ipswich Road) edge and its south-west corner
inner = stimpson.buffer(-2.5)
for gx in np.arange(-430, -290, 6.5):
    for gz in np.arange(-1035, -840, 6.5):
        x, z = gx + rng.uniform(-2.2, 2.2), gz + rng.uniform(-2.2, 2.2); q = Point(x, z)
        if not inner.contains(q): continue
        dw, de, ds, dc = west.distance(q), east.distance(q), south.distance(q), math.hypot(x - SW[0], z - SW[1])
        if dc < 45: p = 0.75            # the dense south-west corner
        elif dw < 13: p = 0.7           # the row of big gums along Ipswich Road
        elif ds < 10 and x < -370: p = 0.5   # along Colebrook Avenue, west half
        elif de < 12 and z < -965: p = 0.35  # along Beaudesert Road, north of the toilet
        else: p = 0.06                  # the open middle: a few
        if rng.random() < p and free(x, z, 6.0): plant(x, z, *gum())
n_st = len(new)
# the Lions park along Moolabin Creek: bush, a clearing round the playground and its shelters, grass by Ipswich Road
inner = lions.buffer(-2.0); play = Point(-486.0, -930.0).buffer(22.0)
for gx in np.arange(-680, -270, 6.0):
    for gz in np.arange(-1145, -880, 6.0):
        x, z = gx + rng.uniform(-2.0, 2.0), gz + rng.uniform(-2.0, 2.0); q = Point(x, z)
        if not inner.contains(q) or play.contains(q) or ipswich.distance(q) < 16: continue
        if rng.random() < 0.8 and free(x, z, 5.0): plant(x, z, *gum())
print('Stimpson Park', n_st, 'Lions park', len(new) - n_st, 'existing nearby', len(old))
json.dump([[round(x, 2), round(z, 2), k, round(h, 1)] for x, z, k, h in new], open(sys.argv[3], 'w'))
if '--write' in sys.argv:
    add = np.array([[round(x * 4), round(z * 4), (k << 8) | int(round(h * 10))] for x, z, k, h in new], np.int16)
    allt = np.concatenate([A.astype(np.int16), add]); T['trees'] = base64.b64encode(allt.tobytes()).decode()
    T['counts']['trees'] = int(len(allt)); json.dump(T, open(sys.argv[1], 'w'), separators=(',', ':'))
    print('written', len(allt), 'trees')
