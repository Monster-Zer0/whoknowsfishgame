"""Generates the three chart-style maps, the hero landscape and the postcard sheet.

Each map is a designed height field (analytic shapes plus noise), contoured into
depth and height bands and drawn like a nautical chart. Colours come from CSS tokens.
"""
import math
import html
import numpy as np
from contourpy import contour_generator, FillType

N = 240          # grid resolution
KM = 8.0         # map is 8 x 8 km
W = 800.0        # svg units (1 unit = 10 m)
PX = W / KM


def grid():
    a = np.linspace(0, KM, N)
    return np.meshgrid(a, a)


def _vnoise(X, Y, freq, rng):
    gx, gy = X * freq, Y * freq
    x0, y0 = np.floor(gx).astype(int), np.floor(gy).astype(int)
    fx, fy = gx - x0, gy - y0
    sx, sy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    m = int(math.ceil(freq * KM)) + 3
    lat = rng.random((m + 1, m + 1))
    v00, v10 = lat[y0, x0], lat[y0, x0 + 1]
    v01, v11 = lat[y0 + 1, x0], lat[y0 + 1, x0 + 1]
    return (v00 * (1 - sx) + v10 * sx) * (1 - sy) + (v01 * (1 - sx) + v11 * sx) * sy


def fbm(X, Y, rng, base=0.4, octaves=5, gain=0.5):
    out, amp, tot, f = 0.0, 1.0, 0.0, base
    for _ in range(octaves):
        out = out + amp * (2 * _vnoise(X, Y, f, rng) - 1)
        tot += amp
        amp *= gain
        f *= 2.03
    return out / tot


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def catmull(pts, n=18):
    p = np.array(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(p[-2])
    return np.array(out)


def dist_poly(X, Y, line):
    seg = np.diff(line, axis=0)
    slen = np.hypot(seg[:, 0], seg[:, 1])
    cum = np.concatenate([[0], np.cumsum(slen)])
    best = np.full(X.shape, 1e9)
    bs = np.zeros(X.shape)
    for i in range(len(seg)):
        ax, ay = line[i]
        dx, dy = seg[i]
        l2 = dx * dx + dy * dy
        if l2 == 0:
            continue
        t = np.clip(((X - ax) * dx + (Y - ay) * dy) / l2, 0, 1)
        d = np.hypot(X - (ax + t * dx), Y - (ay + t * dy))
        m = d < best
        best = np.where(m, d, best)
        bs = np.where(m, (cum[i] + t * slen[i]) / cum[-1], bs)
    return best, bs


def bump(X, Y, cx, cy, sig):
    return np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * sig * sig))


# ---------------------------------------------------------------- svg helpers
def num(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def rdp(p, eps):
    n = len(p)
    if n < 4:
        return p
    keep = np.zeros(n, bool)
    keep[0] = keep[-1] = True
    stack = [(0, n - 1)]
    while stack:
        a, b = stack.pop()
        if b <= a + 1:
            continue
        seg = p[b] - p[a]
        ln = math.hypot(seg[0], seg[1])
        pts = p[a + 1:b] - p[a]
        if ln == 0:
            d = np.hypot(pts[:, 0], pts[:, 1])
        else:
            d = np.abs(pts[:, 0] * seg[1] - pts[:, 1] * seg[0]) / ln
        i = int(np.argmax(d))
        if d[i] > eps:
            k = a + 1 + i
            keep[k] = True
            stack.append((a, k))
            stack.append((k, b))
    return p[keep]


def ring_d(ring, eps):
    r = rdp(ring, eps)
    if len(r) < 4:
        return ""
    return "M" + " ".join(f"{num(x)},{num(y)}" for x, y in r[:-1]) + "Z"


def filled(cg, lo, hi, cls, eps=0.7, min_area=6.0):
    polys, offs = cg.filled(lo, hi)
    d = []
    for pts, off in zip(polys, offs):
        for a, b in zip(off[:-1], off[1:]):
            ring = pts[a:b]
            if len(ring) < 4:
                continue
            area = 0.5 * abs(np.dot(ring[:-1, 0], ring[1:, 1]) - np.dot(ring[1:, 0], ring[:-1, 1]))
            if area < min_area:
                continue
            d.append(ring_d(ring, eps))
    if not d:
        return ""
    return f'<path class="{cls}" fill-rule="evenodd" d="{"".join(d)}"/>'


def lines(cg, level, cls, eps=0.8, min_len=14):
    d = []
    for ln in cg.lines(level):
        if len(ln) < 3:
            continue
        length = float(np.sum(np.hypot(*np.diff(ln, axis=0).T)))
        if length < min_len:
            continue
        r = rdp(ln, eps)
        d.append("M" + " ".join(f"{num(x)},{num(y)}" for x, y in r))
    if not d:
        return ""
    return f'<path class="{cls}" d="{"".join(d)}"/>'


def cgen(h):
    a = np.linspace(0, W, N)
    return contour_generator(x=a, y=a, z=h, fill_type=FillType.OuterOffset)


def sample(h, xk, yk):
    i = int(round(yk / KM * (N - 1)))
    j = int(round(xk / KM * (N - 1)))
    return float(h[min(max(i, 0), N - 1), min(max(j, 0), N - 1)])


SYM = {
    "town": '<g class="inkf"><rect x="-6" y="-3" width="4" height="4"/><rect x="-1" y="-5" width="4" height="4"/><rect x="3" y="0" width="4" height="4"/></g>',
    "hut": '<rect class="inkf" x="-2.5" y="-2.5" width="5" height="5"/>',
    "light": '<path class="m-acc" d="M0,0 L7,-14 Q10,-20 4,-19 Z" opacity=".85"/><circle class="inkf" r="2.6"/><circle r="1" fill="var(--surface)"/>',
    "wreck": '<g class="s-ink" stroke-width="1.3"><path d="M-8,0H8M-4,-4V4M0,-5V5M4,-4V4"/></g>',
    "whirl": '<path class="s-acc" stroke-width="1.4" d="M0,0 a3,3 0 1 1 3,3 a6,6 0 1 1 -6,-6 a9,9 0 1 1 9,9"/>',
    "peak": '<path class="inkf" d="M0,-5 L4.5,3 H-4.5Z"/>',
    "mast": '<g class="s-ink" stroke-width="1.3"><path d="M0,3V-9M-4,-6L0,-9L4,-6"/></g><circle class="inkf" r="1.6" cy="3"/>',
    "spring": '<circle class="s-ink" r="4" stroke-width="1.2"/><circle class="inkf" r="1.4"/>',
    "dot": '<circle class="inkf" r="2.4"/>',
    "fort": '<path class="s-ink" stroke-width="1.3" d="M-5,4V-4H-2V-1H2V-4H5V4Z"/>',
    "cave": '<path class="s-ink" stroke-width="1.4" d="M-5,3 A5,5 0 0 1 5,3"/>',
    "acc": '<circle class="s-acc" r="5" stroke-width="1.4"/><circle class="m-acc" r="1.6"/>',
    "bird": '<path class="s-ink" stroke-width="1.2" d="M-6,0 Q-3,-4 0,0 Q3,-4 6,0"/>',
    "none": "",
}


def label_svg(lb):
    x, y = lb["x"] * PX, lb["y"] * PX
    dx, dy = lb.get("dx", 8), lb.get("dy", 4)
    anchor = lb.get("anchor", "start")
    cls = "m-water" if lb["kind"] == "water" else "m-land"
    out = [f'<g transform="translate({num(x)},{num(y)})">', SYM[lb.get("sym", "dot" if lb["kind"] == "land" else "none")]]
    if lb.get("lead"):
        lx, ly = lb["lead"]
        out.append(f'<path class="s-ink" stroke-width=".8" d="M0,0L{lx},{ly}"/>')
    parts = lb["text"].split("|")
    for i, t in enumerate(parts):
        out.append(f'<text class="{cls} m-halo" x="{dx}" y="{dy + i * 14}" text-anchor="{anchor}">{html.escape(t)}</text>')
    out.append("</g>")
    return "".join(out)


def label_boxes(labels):
    boxes = []
    for lb in labels:
        x, y = lb["x"] * PX, lb["y"] * PX
        dx, dy = lb.get("dx", 8), lb.get("dy", 4)
        parts = lb["text"].split("|")
        w = max(len(t) for t in parts) * 7.2 + 8
        hgt = 14 * len(parts) + 6
        a = lb.get("anchor", "start")
        x0 = x + dx - (w if a == "end" else w / 2 if a == "middle" else 0)
        boxes.append((x0 - 8, y + dy - 14, w + 16, hgt + 6))
        boxes.append((x - 10, y - 12, 20, 22))
    return boxes


def soundings(h, rng, boxes, step=0.62, min_depth=6):
    out = []
    ys = np.arange(0.4, KM - 0.25, step)
    xs = np.arange(0.4, KM - 0.25, step)
    for yk in ys:
        for xk in xs:
            xj, yj = xk + rng.uniform(-0.17, 0.17), yk + rng.uniform(-0.17, 0.17)
            d = -sample(h, xj, yj)
            if d < min_depth or (d > 900 and rng.random() < 0.72):
                continue
            px, py = xj * PX, yj * PX
            if any(bx - 14 <= px <= bx + bw + 4 and by - 4 <= py <= by + bh + 8 for bx, by, bw, bh in boxes):
                continue
            val = int(round(d)) if d < 100 else int(round(d / 10) * 10)
            out.append(f'<text class="m-snd" x="{num(px)}" y="{num(py)}" text-anchor="middle">{val}</text>')
    return "".join(out)


def frame(title, sub, corner="bl", thumb=False):
    o = ['<rect x="0.6" y="0.6" width="798.8" height="798.8" class="s-ink" stroke-width="1.2"/>']
    if thumb:
        return "".join(o)
    t = []
    for k in range(1, 8):
        v = k * PX
        t.append(f"M{v},0v7M{v},800v-7M0,{v}h7M800,{v}h-7")
    o.append(f'<path class="s-ink" stroke-width="1" d="{"".join(t)}"/>')
    for k in range(2, 8, 2):
        o.append(f'<text class="m-snd" x="{k * PX}" y="790" text-anchor="middle">{k} km</text>')
    # cartouche
    cw, ch = 286, 62
    cx = 14 if corner in ("bl", "tl") else 800 - cw - 14
    cy = 800 - ch - 24 if corner in ("bl", "br") else 14
    o.append(f'<g transform="translate({cx},{cy})"><rect width="{cw}" height="{ch}" fill="var(--surface)" class="s-ink" stroke-width="1.2" style="fill:var(--surface)"/>'
             f'<text x="12" y="27" style="font-family:var(--font-display);font-style:italic;font-size:22px">{html.escape(title)}</text>'
             f'<text class="m-px" x="12" y="45">{html.escape(sub)}</text>'
             f'<text class="m-px m-acc" x="12" y="57" style="font-size:9.5px">NOT FOR NAVIGATION</text></g>')
    return "".join(o)


def compass(x, y, r=26):
    return (f'<g transform="translate({x},{y})"><circle class="s-acc" r="{r}" stroke-width="1"/>'
            f'<path class="m-acc" d="M0,{-r - 8} L5,0 L0,{r * 0.35} L-5,0Z"/>'
            f'<path class="s-acc" stroke-width="1" d="M{-r},0H{r}M0,{-r}V{r}"/>'
            f'<text class="m-px m-acc" y="{-r - 12}" text-anchor="middle">N</text></g>')


def svg_wrap(body, name, desc, thumb=False):
    cls = "map map-thumb" if thumb else "map"
    return (f'<svg class="{cls}" viewBox="0 0 800 800" role="img" aria-label="{html.escape(desc)}">'
            f'<rect class="f0" width="800" height="800"/>{body}</svg>')


# ---------------------------------------------------------------- the fjord
def fjord_field(seed=7):
    rng = np.random.default_rng(seed)
    X, Y = grid()
    n1 = fbm(X, Y, rng, 0.33, 5)
    n2 = fbm(X, Y, rng, 1.1, 4)
    rid = 1 - np.abs(fbm(X, Y, rng, 0.6, 5))
    coast = 2.45 + 0.32 * np.sin(Y * 0.95 + 0.5) + 0.28 * n1
    L = X - coast
    inland = np.clip(L / 5.2, 0, 1)
    land = 960 * inland ** 0.82 + 500 * (rid - 0.62) * inland ** 0.45 + 130 * n2 * inland
    land = np.maximum(land, 45 * np.clip(L, 0, 1))
    off = np.clip(-L / 2.4, 0, 1)
    sea = -(300 * off ** 1.15) + 26 * n2 * off
    sea = np.minimum(sea, -40 * np.clip(-L, 0, 1))
    h = np.where(L > 0, land, sea)

    trunk = catmull([(1.55, 4.45), (2.3, 4.32), (3.05, 4.12), (3.9, 3.72), (4.8, 3.95), (5.7, 3.45), (6.5, 3.0), (7.15, 2.72)])
    north = catmull([(4.12, 3.75), (4.28, 3.0), (4.72, 2.2), (4.9, 1.38), (5.32, 0.78)])
    south = catmull([(3.3, 4.12), (3.5, 4.9), (3.95, 5.7), (4.2, 6.5)])
    glac = catmull([(7.15, 2.72), (7.55, 2.48), (8.3, 2.0)])

    def carve(h, line, width, depth_nodes, slope=1750.0):
        d, s = dist_poly(X, Y, line)
        w = np.interp(s, [n[0] for n in width], [n[1] for n in width])
        dep = np.interp(s, [n[0] for n in depth_nodes], [n[1] for n in depth_nodes])
        inside = -dep * (1 - np.clip(d / w, 0, 1) ** 2.2)
        wall = (d - w) * slope
        prof = np.where(d < w, inside, wall)
        return np.minimum(h, prof), d, s

    h, d_t, s_t = carve(h, trunk, [(0, .34), (.1, .2), (.22, .33), (.8, .3), (1, .2)],
                        [(0, 90), (.1, 32), (.22, 280), (.48, 580), (.8, 300), (.95, 70), (1, 22)])
    h, d_n, s_n = carve(h, north, [(0, .2), (1, .14)], [(0, 170), (.5, 130), (1, 30)])
    h, d_s, s_s = carve(h, south, [(0, .19), (1, .13)], [(0, 150), (.6, 90), (1, 18)])
    d_g, s_g = dist_poly(X, Y, glac)
    h = np.minimum(h, 30 + 260 * s_g + np.maximum(d_g - 0.16, 0) * 1500)

    # skerries, the lighthouse rock and the offshore bank
    for _ in range(46):
        cy = rng.uniform(0.3, 7.7)
        j = int(cy / KM * (N - 1))
        cx = float(coast[j, 0]) - rng.uniform(0.12, 1.15)
        if abs(cy - 4.4) < 0.33 and cx > 1.2:
            continue
        sg = rng.uniform(0.035, 0.1)
        h = h + rng.uniform(45, 150) * bump(X, Y, cx, cy, sg) * smooth(-L / 0.08)
    h = h + 190 * bump(X, Y, 1.55, 3.55, 0.085)
    r = np.hypot(X - 0.9, Y - 6.45)
    h = np.where((L < -0.4), np.maximum(h, -24 - 190 * (r / 0.62) ** 2), h)
    lines_ = {"trunk": trunk, "north": north, "south": south, "glac": glac}
    return h, lines_


def polyline_d(line, close=False):
    return "M" + " ".join(f"{num(x * PX)},{num(y * PX)}" for x, y in line) + ("Z" if close else "")


def fjord_map(thumb=False):
    h, ln = fjord_field()
    cg = cgen(h)
    big = 1e6
    b = []
    b.append(filled(cg, -200, -50, "f1"))
    b.append(filled(cg, -50, -10, "f2"))
    b.append(filled(cg, -10, 0, "f3"))
    if not thumb:
        b.append(lines(cg, -200, "c-sea"))
        b.append(lines(cg, -50, "c-sea"))
    # frozen arm: ice laid along the north arm, the land drawn after covers the overflow
    b.append(f'<path d="{polyline_d(ln["north"][10:])}" stroke="var(--ice)" stroke-width="46" stroke-linecap="round" fill="none"/>')
    b.append(filled(cg, 0, 150, "l0"))
    b.append(filled(cg, 150, 400, "l1"))
    b.append(filled(cg, 400, 700, "l2"))
    b.append(filled(cg, 700, big, "l3"))
    if not thumb:
        for lv in (300, 550, 850):
            b.append(lines(cg, lv, "c-land"))
    b.append(lines(cg, 0, "s-ink", eps=0.6).replace('class="s-ink"', 'class="s-ink" stroke-width=".9"'))
    # glacier tongue and the high lake
    g = ln["glac"]
    b.append(f'<path d="{polyline_d(g)}" stroke="var(--snow)" stroke-width="30" stroke-linecap="butt" fill="none"/>')
    b.append(f'<path d="{polyline_d(g)}" class="icel" stroke-width="30" stroke-dasharray="1.5 7" style="stroke-width:30"/>')
    b.append('<ellipse class="f3 " cx="578" cy="566" rx="20" ry="11"/><ellipse class="s-ink" cx="578" cy="566" rx="20" ry="11" stroke-width=".8"/>')
    if thumb:
        return svg_wrap("".join(b) + frame("", "", thumb=True), "fjord", "The fjord map, thumbnail", True)
    # ice ticks on the frozen arm
    ticks = []
    for x, y in ln["north"][14::7]:
        ticks.append(f"M{num(x * PX - 6)},{num(y * PX)}l5,-4M{num(x * PX + 2)},{num(y * PX + 3)}l5,-4")
    b.append(f'<path class="icel" d="{"".join(ticks)}"/>')
    b.append('<path class="s-ink" stroke-width="1" stroke-dasharray="2 4" d="M420,650 Q470,640 500,600 T560,570"/>')
    labels = [
        dict(kind="water", x=4.85, y=3.93, text="The Trench", anchor="middle", dx=0, dy=5),
        dict(kind="water", x=2.42, y=4.31, text="Sill strait", sym="whirl", anchor="middle", dx=0, dy=30),
        dict(kind="water", x=6.72, y=2.62, text="Glacier front", anchor="end", dx=-4, dy=-16),
        dict(kind="water", x=1.25, y=5.3, text="Skerries|and kelp", anchor="middle", dx=0, dy=0),
        dict(kind="water", x=0.9, y=6.5, text="Offshore bank", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=0.95, y=2.2, text="The wreck", sym="wreck", anchor="middle", dx=0, dy=22),
        dict(kind="water", x=0.72, y=3.05, text="Open sea", anchor="middle", dx=0, dy=4),
        dict(kind="land", x=6.86, y=3.2, text="Cabin village", sym="town", dx=10, dy=14),
        dict(kind="land", x=1.55, y=3.55, text="Outer lighthouse", sym="light", dx=12, dy=4),
        dict(kind="land", x=4.84, y=1.72, text="The frozen arm", sym="hut", dx=14, dy=4),
        dict(kind="land", x=5.78, y=5.66, text="High lake and|mountain farm", sym="none", dx=26, dy=2),
        dict(kind="land", x=7.5, y=2.2, text="Glacier viewpoint|and ice cave", sym="cave", anchor="end", dx=-12, dy=-18),
        dict(kind="land", x=4.3, y=6.62, text="Abandoned|whaling station", sym="hut", dx=10, dy=4),
        dict(kind="land", x=2.95, y=3.5, text="Weather mast", sym="mast", anchor="middle", dx=0, dy=-16),
        dict(kind="land", x=6.05, y=4.2, text="Hot spring", sym="spring", dx=10, dy=4),
    ]
    rng = np.random.default_rng(3)
    boxes = label_boxes(labels) + [(14, 700, 290, 90), (10, 10, 110, 115)]
    b.append(soundings(h, rng, boxes))
    for pk in [(6.3, 1.2), (5.2, 5.0), (7.2, 5.6), (6.6, 7.0), (3.9, 1.3)]:
        hv = sample(h, *pk)
        if hv > 300:
            b.append(f'<g transform="translate({pk[0] * PX},{pk[1] * PX})">{SYM["peak"]}<text class="m-snd m-halo" x="7" y="3" style="fill:var(--map-ink)">{int(round(hv / 10) * 10)}</text></g>')
    b.extend(label_svg(lb) for lb in labels)
    b.append(compass(62, 72, 24))
    b.append(frame("The Fjord", "8 × 8 KM · SOUNDINGS IN METRES", "bl"))
    return svg_wrap("".join(b), "fjord", "Chart of the fjord map: a long glacier-cut inlet with a frozen arm, a sill strait, skerries and an offshore bank")


# ---------------------------------------------------------------- the great lake
def lake_field(seed=11):
    rng = np.random.default_rng(seed)
    X, Y = grid()
    n1 = fbm(X, Y, rng, 0.3, 5)
    n2 = fbm(X, Y, rng, 1.1, 4)
    n3 = fbm(X, Y, rng, 2.4, 3)
    yn = 1.25 + 0.3 * np.sin(X * 1.1 + 0.4) + 0.32 * n1 - 0.95 * np.exp(-((X - 6.45) / 0.85) ** 2)
    ys = 6.2 + 0.26 * np.sin(X * 0.8 + 1.0) + 0.24 * n1 + 0.5 * np.exp(-((X - 1.35) / 0.55) ** 2) - 0.35 * np.exp(-((X - 3.1) / 0.5) ** 2)
    dn, ds = Y - yn, ys - Y
    dshore = np.minimum(dn, ds)
    lake = -(215 * smooth(dshore / 2.3) ** 1.1) + 22 * n2 * smooth(dshore / 1.0)
    lake = np.minimum(lake, -30 * np.clip(dshore, 0, 1))
    north = 110 * np.clip(-dn / 1.3, 0, 1) + 30 * n2 * np.clip(-dn, 0, 1) + 14 * n3 * np.clip(-dn / 0.3, 0, 1)
    north = np.maximum(north, 40 * np.clip(-dn, 0, 1))
    south = 22 * smooth(-ds / 0.07) + 70 * np.clip(-ds / 1.9, 0, 1) + 24 * n2 * np.clip(-ds, 0, 1)
    south = np.maximum(south, 40 * np.clip(-ds, 0, 1))
    h = np.where(dn < 0, north, np.where(ds < 0, south, lake))
    # granite islands along the north shore
    for _ in range(95):
        cx = rng.uniform(0.2, 7.8)
        if 5.5 < cx < 7.4:
            continue
        j = int(cx / KM * (N - 1))
        cy = float(yn[0, j]) + rng.uniform(0.08, 1.45)
        sg = rng.uniform(0.03, 0.105)
        h = h + rng.uniform(22, 75) * bump(X, Y, cx, cy, sg) * smooth(dshore / 0.06)
    # lighthouse island, shipwreck alley shoals
    h = h + 150 * bump(X, Y, 2.1, 3.3, 0.085)
    for cx, cy in [(3.2, 4.45), (3.55, 4.7), (3.9, 4.55), (3.45, 4.95), (4.1, 4.9)]:
        r = np.hypot(X - cx, Y - cy)
        h = np.maximum(h, np.where(dshore > 0.2, -7 - 420 * (r / 0.4) ** 2, -1e9))
    # river and reservoir
    river = catmull([(5.35, 6.0), (5.42, 6.5), (5.75, 6.95), (6.3, 7.2), (6.75, 7.55), (7.3, 8.2)])
    d, s = dist_poly(X, Y, river)
    wid = np.where(s > 0.62, 0.11, 0.065)
    h = np.where(d < wid, -3 - 5 * (1 - d / wid), h)
    return h, {"river": river, "yn": yn, "ys": ys}


def lake_map(thumb=False):
    h, ln = lake_field()
    X, Y = grid()
    cg = cgen(h)
    b = []
    b.append(filled(cg, -150, -50, "f1"))
    b.append(filled(cg, -50, -12, "f2"))
    b.append(filled(cg, -12, 0, "f3"))
    if not thumb:
        b.append(lines(cg, -150, "c-sea"))
        b.append(lines(cg, -50, "c-sea"))
    # frozen north bay
    icef = np.minimum(-h / 40.0, 1 - ((X - 6.45) / 1.15) ** 2 - ((Y - 1.1) / 1.0) ** 2)
    cgi = cgen(icef)
    b.append(filled(cgi, 0, 1e6, "ice"))
    b.append(lines(cgi, 0, "icel"))
    b.append(filled(cg, 0, 40, "l0"))
    b.append(filled(cg, 40, 90, "l1"))
    b.append(filled(cg, 90, 1e6, "l2"))
    if not thumb:
        b.append(lines(cg, 65, "c-land"))
    b.append(lines(cg, 0, "s-ink", eps=0.6).replace('class="s-ink"', 'class="s-ink" stroke-width=".9"'))
    if thumb:
        return svg_wrap("".join(b) + frame("", "", thumb=True), "lake", "The great lake map, thumbnail", True)
    rng = np.random.default_rng(5)
    # city blocks on both banks
    blocks = []
    for gy in np.arange(6.28, 7.3, 0.085):
        for gx in np.arange(4.4, 6.3, 0.085):
            if ((gx - 5.35) / 0.95) ** 2 + ((gy - 6.72) / 0.5) ** 2 > 1:
                continue
            if sample(h, gx + 0.03, gy + 0.03) < 3 or rng.random() < 0.16:
                continue
            blocks.append(f"M{num(gx * PX)},{num(gy * PX)}h5.5v5.5h-5.5z")
    b.append(f'<path class="inkf" opacity=".5" d="{"".join(blocks)}"/>')
    # breakwaters, piers, bridge, dam
    b.append('<path class="s-ink" stroke-width="2.2" d="M508,618 L500,575 L524,558 M562,616 L572,574 L548,558"/>')
    b.append('<path class="s-ink" stroke-width="1.6" d="M498,640h-16M498,648h-16M498,656h-16"/>')
    b.append('<path class="s-ink" stroke-width="3" d="M536,655 L552,655"/>')
    b.append('<path class="s-ink" stroke-width="3.2" d="M640,728 L652,716"/>')
    # ponds and quarry
    for cx, cy, rx, ry in [(246, 722, 9, 6), (338, 752, 8, 5), (132, 742, 7, 5), (412, 762, 6, 4), (735, 664, 11, 8)]:
        b.append(f'<ellipse class="f3" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/><ellipse class="s-ink" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke-width=".8"/>')
    # ice shanties
    sh = []
    for _ in range(16):
        sx, sy = rng.uniform(6.0, 6.95), rng.uniform(0.75, 1.5)
        sh.append(f"M{num(sx * PX)},{num(sy * PX)}h4v4h-4z")
    b.append(f'<path class="inkf" d="{"".join(sh)}"/>')
    # shipping lane and a freighter
    b.append('<path class="s-acc" stroke-width="1.2" stroke-dasharray="9 6" d="M530,548 L0,268 M546,540 L20,262" opacity=".9"/>')
    b.append('<g transform="translate(276,408) rotate(28)"><rect class="inkf" x="-19" y="-3" width="38" height="6"/></g>')
    labels = [
        dict(kind="water", x=5.9, y=3.55, text="Open water", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=1.45, y=3.92, text="Shipping lane", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=3.6, y=4.7, text="Shipwreck alley", sym="wreck", anchor="middle", dx=0, dy=-12),
        dict(kind="water", x=3.4, y=2.25, text="Granite shoals", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=1.3, y=6.08, text="Weed bays", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=5.9, y=5.62, text="Breakwater|and harbor", dx=0, dy=0),
        dict(kind="water", x=6.7, y=0.48, text="Frozen bay", anchor="middle", dx=0, dy=4),
        dict(kind="land", x=4.75, y=7.5, text="Harbor city", sym="none", anchor="middle", dx=0, dy=4),
        dict(kind="land", x=6.5, y=1.75, text="Ice-shanty town", sym="none", anchor="middle", dx=0, dy=6),
        dict(kind="land", x=2.1, y=3.3, text="Lighthouse island", sym="light", dx=12, dy=4),
        dict(kind="land", x=2.46, y=7.22, text="Kettle ponds", sym="none", dx=14, dy=4),
        dict(kind="land", x=7.35, y=6.64, text="Flooded|quarry", sym="none", anchor="middle", dx=0, dy=24),
        dict(kind="land", x=6.46, y=7.22, text="Dam and locks", sym="none", dx=12, dy=-8),
        dict(kind="land", x=2.1, y=6.72, text="Dunes", sym="dot", dx=9, dy=4),
        dict(kind="land", x=4.15, y=7.05, text="Fairground", sym="dot", anchor="end", dx=-9, dy=4),
        dict(kind="land", x=5.72, y=6.62, text="Dam tailrace", sym="acc", dx=11, dy=4),
    ]
    boxes = label_boxes(labels) + [(500, 700, 300, 100), (10, 690, 120, 110)]
    b.append(soundings(h, rng, boxes, step=0.6))
    b.append('<g transform="translate(524,558)">' + SYM["light"] + "</g>")
    b.append('<g transform="translate(548,558)">' + SYM["light"] + "</g>")
    b.extend(label_svg(lb) for lb in labels)
    b.append(compass(62, 742, 24))
    b.append(frame("The Great Lake", "8 × 8 KM · SOUNDINGS IN METRES", "tl"))
    return svg_wrap("".join(b), "lake", "Chart of the great lake map: a granite north shore of islands, a frozen bay, a harbor city at a river mouth, and a shipping lane")


# ---------------------------------------------------------------- the archipelago
def arch_field(seed=5):
    rng = np.random.default_rng(seed)
    X, Y = grid()
    n1 = fbm(X, Y, rng, 0.55, 4)
    n2 = fbm(X, Y, rng, 1.7, 3)
    warp = 1 + 0.13 * n1 + 0.05 * n2

    def ang(cx, cy):
        return np.degrees(np.arctan2(Y - cy, X - cx)) % 360

    def gap(a, centers, width):
        g = np.zeros(a.shape)
        for c in centers:
            d = np.abs((a - c + 180) % 360 - 180)
            g = np.maximum(g, smooth(1 - d / width))
        return g

    h = -1500 + 60 * n1

    # young volcano with a fringing reef
    cx, cy, R = 5.95, 2.35, 1.22
    r = np.hypot(X - cx, Y - cy) * warp
    cone = 900 * np.clip(1 - r / R, 0, 1) ** 1.22 - 190 * np.exp(-(r / 0.15) ** 2)
    flat = -9 * smooth((r - R) / 0.2)
    wall = -9 - 1500 * smooth((r - R - 0.2) / 0.6)
    v = np.where(r < R, cone, np.where(r < R + 0.2, flat, wall))
    h = np.maximum(h, v)

    # sunken middle island: barrier reef and lagoon
    cx, cy, Rr = 3.7, 4.6, 1.42
    r = np.hypot(X - cx, Y - cy) * warp
    a = ang(cx, cy)
    g = gap(a, [118, 205, 322], 7)
    hill = 210 * np.exp(-(np.hypot((X - cx) / 1.25, Y - cy + 0.1) / 0.36) ** 2)
    lagoon = np.maximum(-17 + 6 * n2 + hill, -24)
    crest = -0.9 - 13 * g
    inner = lagoon + (crest - lagoon) * smooth((r - (Rr - 0.24)) / 0.09)
    m = np.where(r < Rr, inner, crest - 1500 * smooth((r - Rr) / 0.55))
    h = np.maximum(h, m)

    # atoll
    cx, cy, Ra = 1.72, 6.38, 0.94
    r = np.hypot(X - cx, Y - cy) * warp
    a = ang(cx, cy)
    g = gap(a, [80, 300], 8)
    cays = gap(a, [10, 150, 215, 255], 9)
    lag = -24 + 5 * n2
    band = smooth((r - (Ra - 0.13)) / 0.04) * smooth(((Ra - 0.02) - r) / 0.04)
    rim = -0.9 - 13 * g
    crest = rim + 5.5 * cays * band
    inner = lag + (crest - lag) * smooth((r - (Ra - 0.22)) / 0.08)
    t = np.where(r < Ra, inner, rim - 1500 * smooth((r - Ra) / 0.5))
    h = np.maximum(h, t)

    # seamount
    r = np.hypot(X - 6.75, Y - 6.5) * warp
    h = np.maximum(h, -42 - 1500 * smooth(r / 0.95))
    return h


def arch_map(thumb=False):
    h = arch_field()
    cg = cgen(h)
    b = []
    b.append(filled(cg, -800, -200, "f1"))
    b.append(filled(cg, -200, -30, "f2"))
    b.append(filled(cg, -30, -2.5, "f3"))
    b.append(filled(cg, -2.5, 0, "reef"))
    if not thumb:
        b.append(lines(cg, -800, "c-sea"))
        b.append(lines(cg, -200, "c-sea"))
    b.append(filled(cg, 0, 120, "l0"))
    b.append(filled(cg, 120, 350, "l1"))
    b.append(filled(cg, 350, 600, "l2"))
    b.append(filled(cg, 600, 1e6, "l3"))
    if not thumb:
        for lv in (240, 480, 720):
            b.append(lines(cg, lv, "c-land"))
    b.append(lines(cg, 0, "s-ink", eps=0.6).replace('class="s-ink"', 'class="s-ink" stroke-width=".9"'))
    b.append('<ellipse class="f3" cx="595" cy="235" rx="9" ry="7"/><ellipse class="s-ink" cx="595" cy="235" rx="9" ry="7" stroke-width=".8"/>')
    if thumb:
        return svg_wrap("".join(b) + frame("", "", thumb=True), "arch", "The archipelago map, thumbnail", True)
    rng = np.random.default_rng(9)
    # mangrove stipple on the middle island's lee shore
    dots = []
    for _ in range(90):
        mx, my = rng.uniform(3.25, 4.25), rng.uniform(4.72, 5.1)
        if -6 < sample(h, mx, my) < 6:
            dots.append(f"M{num(mx * PX)},{num(my * PX)}h1.6v1.6h-1.6z")
    b.append(f'<path d="{"".join(dots)}" fill="var(--t-green-2)"/>')
    # trail up the volcano, weed line, trade wind
    b.append('<path class="s-ink" stroke-width="1" stroke-dasharray="2 4" d="M540,316 Q560,290 572,262 T592,240"/>')
    b.append('<path class="s-acc" stroke-width="1.1" stroke-dasharray="3 5" d="M640,430 Q690,470 760,455"/>')
    b.append('<g transform="translate(452,70)"><path class="s-ink" stroke-width="1.6" d="M22,-22 L-16,16 M-16,16 l10,-2 M-16,16 l2,-10"/></g>')
    labels = [
        dict(kind="water", x=3.15, y=5.28, text="Lagoon flats", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=2.52, y=5.6, text="Reef pass", sym="acc", anchor="end", dx=-10, dy=16),
        dict(kind="water", x=5.25, y=5.55, text="The Wall", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=6.75, y=6.5, text="Seamount", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=7.0, y=4.95, text="Weed lines|and bird piles", sym="bird", anchor="middle", dx=0, dy=18),
        dict(kind="water", x=1.72, y=6.42, text="Atoll lagoon", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=1.2, y=1.3, text="Blue water, 1,000 m+", anchor="middle", dx=0, dy=4),
        dict(kind="water", x=4.5, y=0.78, text="Trade wind", anchor="middle", dx=0, dy=34),
        dict(kind="land", x=5.36, y=3.2, text="Resort town", sym="town", anchor="end", dx=-12, dy=4),
        dict(kind="land", x=4.12, y=4.86, text="Stilt village|and mangroves", sym="hut", dx=10, dy=14),
        dict(kind="land", x=5.95, y=2.35, text="Crater lake", sym="none", dx=14, dy=-8),
        dict(kind="land", x=6.9, y=3.0, text="Ruined fort", sym="fort", dx=11, dy=4),
        dict(kind="land", x=6.62, y=1.36, text="Sea caves", sym="cave", dx=10, dy=-6),
        dict(kind="land", x=3.52, y=4.22, text="Smugglers' cove", sym="dot", anchor="end", dx=-9, dy=-4),
        dict(kind="land", x=2.62, y=6.08, text="Lighthouse", sym="light", dx=12, dy=4),
    ]
    boxes = label_boxes(labels) + [(500, 700, 300, 100), (10, 10, 110, 110), (410, 30, 90, 80)]
    b.append(soundings(h, rng, boxes, step=0.64))
    b.extend(label_svg(lb) for lb in labels)
    b.append(compass(62, 70, 24))
    b.append(frame("The Archipelago", "8 × 8 KM · SOUNDINGS IN METRES", "br"))
    return svg_wrap("".join(b), "arch", "Chart of the archipelago map: a volcano island, a sunken island inside a barrier reef and lagoon, an atoll, and a seamount in deep water")


# ---------------------------------------------------------------- hero landscape
def ridge(rng, w, base, amp, freq, edge_lift, cx, power=1.6, n=120, mode="valley"):
    xs = np.linspace(0, w, n)
    ph = rng.uniform(0, 100)
    y = np.zeros(n)
    a, f = 1.0, freq
    for _ in range(5):
        y += a * np.sin(xs * f + ph) * np.cos(xs * f * 0.37 + ph * 1.7)
        a *= 0.5
        f *= 2.1
        ph += 13.7
    v = np.abs(xs - cx) / (w / 2)
    shape = np.clip(v, 0, 1.4) ** power if mode == "valley" else np.clip(1 - v, 0, 1) ** power
    return xs, base - amp * y * 0.5 - edge_lift * shape


def hero_background(w=1200, h=480, horizon=300, seed=4):
    rng = np.random.default_rng(seed)
    o = [f'<defs><linearGradient id="hg-sky" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" style="stop-color:var(--sky-top)"/><stop offset=".62" style="stop-color:var(--sky-mid)"/><stop offset="1" style="stop-color:var(--sky-low)"/></linearGradient>'
         f'<linearGradient id="hg-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sea-top)"/><stop offset="1" style="stop-color:var(--sea-bottom)"/></linearGradient>'
         f'<radialGradient id="hg-sun"><stop offset="0" style="stop-color:var(--sun)" stop-opacity=".95"/><stop offset=".35" style="stop-color:var(--sun)" stop-opacity=".5"/><stop offset="1" style="stop-color:var(--sun)" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="hg-au" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--aurora)" stop-opacity="0"/><stop offset=".45" style="stop-color:var(--aurora)" stop-opacity=".42"/><stop offset="1" style="stop-color:var(--aurora)" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="hg-haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky-low)" stop-opacity="0"/><stop offset="1" style="stop-color:var(--sky-low)" stop-opacity=".34"/></linearGradient></defs>']
    o.append(f'<rect width="{w}" height="{horizon + 2}" fill="url(#hg-sky)"/>')
    # aurora ribbons (they vanish into the day sky in the light theme)
    for k, (y0, amp) in enumerate([(52, 30), (96, 24)]):
        xs = np.linspace(-20, w + 20, 60)
        top = y0 + amp * np.sin(xs / 150 + k * 1.7) + 10 * np.sin(xs / 47 + k)
        pts = " ".join(f"{num(x)},{num(y)}" for x, y in zip(xs, top))
        pts2 = " ".join(f"{num(x)},{num(y + 62)}" for x, y in zip(xs[::-1], top[::-1]))
        o.append(f'<polygon points="{pts} {pts2}" fill="url(#hg-au)"/>')
    o.append(f'<circle cx="{w * 0.43}" cy="{horizon - 96}" r="150" fill="url(#hg-sun)"/>')
    o.append(f'<circle cx="{w * 0.43}" cy="{horizon - 96}" r="20" style="fill:var(--sun)"/>')
    layers = [("--ridge-1", horizon - 4, 40, 0.012, 150, 1.5), ("--ridge-2", horizon - 2, 46, 0.016, 250, 1.75),
              ("--ridge-3", horizon, 50, 0.021, 380, 2.1), ("--ridge-4", horizon + 2, 40, 0.03, 560, 2.7)]
    for var, base, amp, freq, lift, power in layers:
        xs, ys = ridge(rng, w, base, amp, freq, lift, w * 0.43, power)
        ys = np.minimum(ys, base + 2)
        pts = " ".join(f"{num(x)},{num(y)}" for x, y in zip(xs, ys))
        o.append(f'<polygon points="0,{horizon + 4} {pts} {w},{horizon + 4}" style="fill:var({var})"/>')
        o.append(f'<polygon points="0,{horizon + 4} {pts} {w},{horizon + 4}" fill="url(#hg-haze)"/>')
    o.append(f'<rect y="{horizon}" width="{w}" height="{h - horizon}" fill="url(#hg-sea)"/>')
    g = []
    for _ in range(90):
        t = rng.random() ** 1.6
        y = horizon + 5 + t * (h - horizon - 12)
        spread = 60 + 560 * t
        x = w * 0.43 + rng.normal(0, spread)
        ln = 14 + 80 * t * rng.random()
        g.append(f'<rect x="{num(x)}" y="{num(y)}" width="{num(ln)}" height="{num(0.8 + 1.6 * t)}" rx="1" opacity="{num(0.5 - 0.3 * t)}"/>')
    o.append(f'<g style="fill:var(--sea-glint)">{"".join(g)}</g>')
    return "".join(o)


def postcards(seed=21):
    rng = np.random.default_rng(seed)
    times = [("Dawn", "#f6c9a8", "#f9e7d2", "#9fb6c9", "#5e7d96", "#2f4d66", "#88a9c0"),
             ("Noon", "#7fb4dd", "#d3e7f5", "#a9c4d8", "#6f93ad", "#3c5d77", "#5c95bd"),
             ("Dusk", "#3b3f73", "#f0a37c", "#7f7397", "#514b78", "#2b2a4d", "#6a5f8f"),
             ("Night", "#07131f", "#1d5262", "#24475f", "#17334a", "#0c1f30", "#123a55")]
    views = ["Main harbor", "Lighthouse", "Glacier front", "High lake", "Sill strait", "Summit"]
    cw, ch, gap, left, top = 150, 92, 8, 98, 26
    wtot = left + 6 * (cw + gap)
    htot = top + 4 * (ch + gap) + 4
    o = [f'<svg viewBox="0 0 {wtot} {htot}" role="img" aria-label="A contact sheet of 24 automatic postcards: six viewpoints at four times of day" class="dg">']
    o.append("<defs>")
    for ti, t in enumerate(times):
        o.append(f'<linearGradient id="pc{ti}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t[1]}"/><stop offset="1" stop-color="{t[2]}"/></linearGradient>')
    o.append("</defs>")
    for vi, v in enumerate(views):
        o.append(f'<text class="t2" x="{left + vi * (cw + gap) + cw / 2}" y="16" text-anchor="middle">{v}</text>')
    shapes = []
    specs = [(0.42, 1.0, "valley"), (0.8, 0.3, "valley"), (0.5, 1.3, "valley"), (0.5, 0.95, "peak"), (0.28, 0.8, "valley"), (0.58, 1.25, "peak")]
    for vi, (cxf, lift, mode) in enumerate(specs):
        r2 = np.random.default_rng(100 + vi)
        shapes.append([ridge(r2, cw, ch * 0.62, 8 + 3 * k, 0.05 + 0.03 * k, (14 + 20 * k) * lift, cw * cxf, 1.4 + 0.4 * k, n=40, mode=mode) for k in range(3)])
    for ti, t in enumerate(times):
        y0 = top + ti * (ch + gap)
        o.append(f'<text class="t2" x="{left - 10}" y="{y0 + ch / 2 + 4}" text-anchor="end">{t[0]}</text>')
        for vi in range(6):
            x0 = left + vi * (cw + gap)
            o.append(f'<g transform="translate({x0},{y0})"><rect width="{cw}" height="{ch}" fill="url(#pc{ti})"/>')
            for k, (xs, ys) in enumerate(shapes[vi]):
                ys = np.minimum(ys, ch * 0.64)
                pts = " ".join(f"{num(x)},{num(max(y, 4))}" for x, y in zip(xs, ys))
                o.append(f'<polygon points="0,{ch * 0.66} {pts} {cw},{ch * 0.66}" fill="{t[3 + k]}"/>')
            o.append(f'<rect y="{ch * 0.64}" width="{cw}" height="{ch * 0.36}" fill="{t[6]}"/>')
            o.append(f'<rect width="{cw}" height="{ch}" fill="none" stroke="var(--rule-2)"/></g>')
    o.append("</svg>")
    return "".join(o)
