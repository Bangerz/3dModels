"""Fences and trees off Moorooka's carriageways (Ash, 1 December 2026: "There are some fences on roads and buildings too close to roads
... Fix broken paths, trees on roads").
  python3 off_roads.py <repo> [--write]
A carriageway is a street's centre line (town.json roads, class 5 or less) and half its width either side, which is where the ground plan
draws its asphalt. Fixed:
- house front fences from Street View (MOO_LITE in app.html): one that runs along a street inside its asphalt (the lot line under the
  road where the street is drawn wider than it is: Hansen Street has a 3 m verge and footpath in Street View), or within 0.7 m of its
  edge, is moved back onto the lot, 1.5 m behind the asphalt's edge; one whose end pokes into a side street is cut short there (its
  from/to). Records with no fence are left alone.
- the model's own boundary fences (town.json fences) the same way.
- trees: one standing in a street is moved to the nearest open spot within 6 m (off every carriageway by 1 m and 1.5 m from buildings),
  or taken out; one on a bush track is moved just off the track.
"""
import sys, json, base64, re, math
import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union, nearest_points
from shapely.strtree import STRtree
R = sys.argv[1]; WRITE = '--write' in sys.argv
T = json.load(open(R + '/town3d/moorooka/town.json')); names = T['names']
roads = []
for r in T['roads']:
    if r[0] > 5: continue
    p = np.array(r[5], float).reshape(-1, 2) / 10
    if len(p) > 1: roads.append((LineString(p), r[3] / 20, names[r[4]] if 0 <= r[4] < len(names) else ''))
rt = STRtree([ls for ls, *_ in roads])
TRACK = re.compile(r'(Track|Circuit|Trail)$')
def carriage(g, pad, tracks=True):
    ps = [roads[i][0].buffer(roads[i][1] + pad, cap_style=1) for i in rt.query(g.buffer(40)) if tracks or not TRACK.search(roads[i][2])]
    return unary_union(ps) if ps else Polygon()
def into(g, pad=-0.3):
    best = (-99, None)
    for i in rt.query(g.buffer(30)):
        ls, hw, nm = roads[i]; v = hw + pad - ls.distance(g)
        if v > best[0]: best = (v, i)
    return best
bb = np.frombuffer(base64.b64decode(T['buildings']), np.int16).astype(np.int64); i = 0; bl = []
while i < len(bb):
    k = int(bb[i]); p = bb[i + 7:i + 7 + 2 * k].reshape(-1, 2) / 10; i += 7 + 2 * k
    if k >= 3:
        P = Polygon(p); bl.append(P if P.is_valid else P.buffer(0))
bt = STRtree(bl)
def in_house(g): return any(bl[b].distance(g) < 0.4 for b in bt.query(g.buffer(1)))
log = {}
# ---- house front fences (MOO_LITE)
app = open(R + '/app.html').read(); s0 = app.index('const MOO_LITE = ['); s1 = s0 + app[s0:].index('\n  ];'); blk = app[s0:s1]
num = lambda v: ('%.2f' % v).rstrip('0').rstrip('.') if abs(v - round(v)) > 1e-9 else '%.1f' % v
moved, cut, skipped = [], [], []
def fix(m):
    rec = m.group(0); N = np.array([float(m.group(1)), float(m.group(2))]); S = np.array([float(m.group(3)), float(m.group(4))])
    if ' f: [' not in rec: return rec                    # no fence drawn
    L = float(np.hypot(*(S - N)));
    if L < 0.5: return rec
    u = (S - N) / L; nl = np.array([u[1], -u[0]])     # the model draws the fence 0.25 m this way (into the lot)
    A = float(re.search(r'from: (-?[\d.]+)', rec).group(1)) if 'from:' in rec else 0.0
    B = float(re.search(r'to: (-?[\d.]+)', rec).group(1)) if ' to:' in rec else L
    line = LineString([N + u * A + nl * 0.25, N + u * B + nl * 0.25])
    v, ri = into(line, 0.7)            # within 0.7 m of the asphalt's edge (or on it)
    if v <= 0: return rec
    ls, hw, nm = roads[ri]
    # along the street, or across its end? the street's direction where it's nearest
    q = nearest_points(ls, line)[0]; t = ls.project(q); p0 = ls.interpolate(max(0, t - 1)); p1 = ls.interpolate(min(ls.length, t + 1))
    su = np.array([p1.x - p0.x, p1.y - p0.y]); su /= (np.hypot(*su) or 1); par = abs(float(su @ u)) > 0.85
    C = carriage(line, 1.5, tracks=False)
    inside = line.intersection(carriage(line, 0.7, tracks=False)).length / line.length if line.length else 0
    if par and inside > 0.3:
        # move the whole front back, square off the street, onto the lot: until the fence is 0.8 m clear of every carriageway
        away = nl if float(nl @ (np.array(line.centroid.coords[0]) - np.array(nearest_points(ls, line.centroid)[0].coords[0]))) >= 0 else -nl
        at = lambda k: LineString([c + away * k for c in np.array(line.coords)])
        C0 = carriage(line, 0.0, tracks=False)
        kmin = next((k for k in np.arange(0.2, 8.01, 0.2) if not at(k).intersects(C0)), None)
        kwant = next((k for k in np.arange(0.2, 8.01, 0.2) if not at(k).intersects(C)), None)
        if kmin is None or kwant is None: return rec
        # as far as wanted, but never into the house behind: back off towards the least that clears the asphalt
        k = next((k for k in np.arange(kwant, kmin - 0.01, -0.2) if not in_house(at(k))), None)
        if k is None: skipped.append((nm, rec[rec.find('//'):].strip())); return rec
        N2, S2 = N + away * k, S + away * k; moved.append((round(float(k), 1), nm, rec[rec.find('//'):].strip()))
        return rec.replace(m.group(0)[:m.end(4) - m.start(0) + 1], '{ N: [%s, %s], S: [%s, %s]' % (num(N2[0]), num(N2[1]), num(S2[0]), num(S2[1])), 1) if False else re.sub(r'^\{ N: \[[^\]]*\], S: \[[^\]]*\]', '{ N: [%s, %s], S: [%s, %s]' % (num(N2[0]), num(N2[1]), num(S2[0]), num(S2[1])), rec)
    # an end in a street: cut it short there
    clear = line.difference(C)
    if clear.is_empty: return rec
    parts = [clear] if clear.geom_type == 'LineString' else list(clear.geoms)
    keep = max(parts, key=lambda g: g.length)
    if keep.length < 1.0: return rec
    a0, a1 = sorted(float((np.array(c) - N - nl * 0.25) @ u) for c in (keep.coords[0], keep.coords[-1]))
    a0, a1 = max(A, a0 + 0.3 if a0 > A + 0.05 else A), min(B, a1 - 0.3 if a1 < B - 0.05 else B)
    if a1 - a0 < 1.0: return rec
    new = rec
    new = re.sub(r'from: -?[\d.]+', 'from: %s' % num(a0), new) if 'from:' in new else (new.replace(' f: [', ' from: %s, f: [' % num(a0), 1) if a0 > A + 0.01 else new)
    if a1 < B - 0.01:
        new = re.sub(r' to: -?[\d.]+', ' to: %s' % num(a1), new) if ' to:' in new else new.replace(' f: [', ' to: %s, f: [' % num(a1), 1)
    if new != rec: cut.append((round(A, 1), round(B, 1), round(a0, 1), round(a1, 1), nm, rec[rec.find('//'):].strip()))
    return new
pat = re.compile(r'\{ N: \[(-?[\d.]+), (-?[\d.]+)\], S: \[(-?[\d.]+), (-?[\d.]+)\][^\n]*')
blk2 = pat.sub(fix, blk)
log['lite moved back'] = moved; log['lite cut short'] = cut; log['lite left (its house is at the road too)'] = skipped
# ---- boundary fences (town.json fences: x0 z0 x1 z1 in dm)
F = np.frombuffer(base64.b64decode(T['fences']), np.int16).astype(np.int64).reshape(-1, 4).copy(); fx = []
for i, (a, b, c, d) in enumerate(F):
    if a == c and b == d: continue
    L = LineString([(a / 10, b / 10), (c / 10, d / 10)]); v, ri = into(L)
    if v <= 0: continue
    C = carriage(L, 0.8, tracks=False); keep = L.difference(C)
    parts = [] if keep.is_empty else ([keep] if keep.geom_type == 'LineString' else list(keep.geoms)); keep = max(parts, key=lambda g: g.length) if parts else None
    if keep is not None and keep.length >= 1.0:
        (x0, z0), (x1, z1) = keep.coords[0], keep.coords[-1]; F[i] = [round(x0 * 10), round(z0 * 10), round(x1 * 10), round(z1 * 10)]
    else: F[i] = [a, b, a, b]                         # gone (zero length: the model skips it), keeping every other fence's index
    fx.append((i, round(L.length, 1), round(keep.length, 1) if keep is not None else 0, roads[ri][2]))
log['boundary fences'] = fx
# ---- trees
A = np.frombuffer(base64.b64decode(T['trees']), np.int16).astype(np.int64).reshape(-1, 3).copy(); keep_t = np.ones(len(A), bool); tmoves = []; tgone = []
for j, (x, z, v0) in enumerate(A):
    q = Point(x / 4, z / 4); v, ri = into(q, 0.3)
    if v <= 0: continue
    ls, hw, nm = roads[ri]
    if TRACK.search(nm):        # a bush track: just off it, square to the track
        c = nearest_points(ls, q)[0]; d = np.array([q.x - c.x, q.y - c.y]); dl = float(np.hypot(*d))
        if dl < 0.05: d = np.array([1.0, 0.0]); dl = 1.0
        nq = np.array([c.x, c.y]) + d / dl * (hw + 0.6)
        A[j, 0], A[j, 1] = round(nq[0] * 4), round(nq[1] * 4); tmoves.append((nm, round(float(dl), 1))); continue
    C = carriage(q, 1.0); best = None
    for rad in np.arange(1.0, 6.01, 0.5):
        for ang in np.arange(0, 2 * math.pi, math.pi / 8):
            p = Point(q.x + rad * math.cos(ang), q.y + rad * math.sin(ang))
            if C.contains(p): continue
            if any(bl[b].distance(p) < 1.5 for b in bt.query(p.buffer(2))): continue
            best = p; break
        if best: break
    if best: A[j, 0], A[j, 1] = round(best.x * 4), round(best.y * 4); tmoves.append((nm, round(best.distance(q), 1)))
    else: keep_t[j] = False; tgone.append(nm)
log['trees moved'] = len(tmoves); log['trees gone'] = tgone
for k, v in log.items(): print(k, len(v) if isinstance(v, list) else v)
for x in moved: print('  moved', x)
for x in cut[:60]: print('  cut', x)
print('  boundary', fx)
if WRITE:
    app2 = app[:s0] + blk2 + app[s1:]; open(R + '/app.html', 'w').write(app2)
    T['fences'] = base64.b64encode(F.astype(np.int16).tobytes()).decode()
    A2 = A[keep_t]; T['trees'] = base64.b64encode(A2.astype(np.int16).tobytes()).decode(); T['counts']['trees'] = int(len(A2))
    json.dump(T, open(R + '/town3d/moorooka/town.json', 'w'), separators=(',', ':'))
    print('written')
