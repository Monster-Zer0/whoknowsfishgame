"""Hand-drawn figures, part A: helpers, pixel icons, hero things, game-design figures."""
import math
import html
import re

e = html.escape


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def fig(body, caption, scroll=False, minw=None, pad=False, bare=False, tag="Fig.", maxw=None):
    cls = "fig" + (" fig-scroll" if scroll else "")
    if maxw is None and "fig-row" not in body and 'class="two"' not in body:
        found = re.findall(r'<svg class="(?:viz|dg)" viewBox="0 0 ([0-9.]+) ', body)
        if len(found) == 1:
            maxw = float(found[0]) + (38 if pad else 2)
    css = ([f"--minw:{minw}px"] if minw else []) + ([f"max-width:{maxw:g}px"] if maxw else [])
    style = f' style="{";".join(css)}"' if css else ""
    bcls = "fig-body" + (" pad" if pad else "") + (" bare" if bare else "")
    return (f'<figure class="{cls}"{style}><div class="{bcls}">{body}</div>'
            f'<figcaption><span class="px fig-tag">{tag}</span><span>{caption}</span></figcaption></figure>')


def defs(fid):
    return (f'<defs><marker id="{fid}-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0L10,5L0,10z" style="fill:var(--ink)"/></marker>'
            f'<marker id="{fid}-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0L10,5L0,10z" style="fill:var(--accent)"/></marker></defs>')


def txt(x, y, s, cls="", anchor="start", style=""):
    lines = s.split("|")
    st = f' style="{style}"' if style else ""
    if len(lines) == 1:
        return f'<text class="{cls}" x="{n(x)}" y="{n(y)}" text-anchor="{anchor}"{st}>{e(s)}</text>'
    return "".join(f'<text class="{cls}" x="{n(x)}" y="{n(y + i * 15)}" text-anchor="{anchor}"{st}>{e(l)}</text>' for i, l in enumerate(lines))


def box(x, y, w, h, cls="bx"):
    return f'<rect class="{cls}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>'


def tbox(x, y, w, h, title, sub=None, cls="bx", tcls=""):
    o = [box(x, y, w, h, cls)]
    lines = title.split("|")
    total = len(lines) * 15 + (len(sub.split("|")) * 14 if sub else 0)
    ty = y + h / 2 - total / 2 + 12
    for l in lines:
        o.append(f'<text class="{tcls}" x="{n(x + w / 2)}" y="{n(ty)}" text-anchor="middle" style="font-weight:600">{e(l)}</text>')
        ty += 15
    if sub:
        for l in sub.split("|"):
            o.append(f'<text class="t2" x="{n(x + w / 2)}" y="{n(ty)}" text-anchor="middle">{e(l)}</text>')
            ty += 14
    return "".join(o)


def arrow(x1, y1, x2, y2, fid, cls="ln", acc=False):
    m = f"{fid}-b" if acc else f"{fid}-a"
    return f'<line class="{cls}" x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" marker-end="url(#{m})"/>'


def poly(points, fill, extra=""):
    return f'<polygon points="{" ".join(f"{n(x)},{n(y)}" for x, y in points)}" style="fill:var({fill})" {extra}/>'


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" style="fill:var({fill})" {extra}/>'


# ------------------------------------------------------------- PS1 people
def person(x, y, s=1.0, coat="--t-yellow", coat2="--t-yellow-2", hat="--t-red", arms="down", flip=False):
    """Feet at (x, y). About 42 units tall at s=1."""
    o = [f'<g transform="translate({n(x)},{n(y)}) scale({-s if flip else s},{s})">']
    o.append(rect(-6, -13, 5, 13, "--t-navy") + rect(1, -13, 5, 13, "--t-navy-2"))
    o.append(rect(-7, -28, 14, 15, coat) + rect(3, -28, 4, 15, coat2))
    if arms == "down":
        o.append(rect(-11, -27, 4, 12, coat2) + rect(7, -27, 4, 12, coat2))
    elif arms == "up":
        o.append(rect(-11, -40, 4, 13, coat2) + rect(7, -40, 4, 13, coat2))
    elif arms == "fwd":
        o.append(rect(-19, -26, 12, 4, coat2) + rect(7, -27, 4, 12, coat2))
    elif arms == "one":
        o.append(rect(-11, -40, 4, 13, coat2) + rect(7, -27, 4, 12, coat2))
    o.append(rect(-5, -38, 10, 10, "--t-skin") + rect(2, -38, 3, 10, "--t-skin-2"))
    o.append(rect(-6, -42, 12, 4, hat) + rect(-8, -39, 5, 2, hat))
    o.append("</g>")
    return "".join(o)


# ------------------------------------------------------------- pixel icons
PAL = {"w": "--t-white", "W": "--t-white-2", "r": "--t-red", "R": "--t-red-2", "y": "--t-yellow", "Y": "--t-yellow-2",
       "s": "--t-skin", "n": "--t-navy", "N": "--t-navy-2", "o": "--t-wood", "O": "--t-wood-2", "m": "--t-metal",
       "M": "--t-metal-2", "g": "--t-green", "G": "--t-green-2", "c": "--t-cloud", "t": "--t-teal", "T": "--t-teal-2",
       "p": "--t-pink", "k": "--t-black", "l": "--t-bolt"}

ICONS = {
    "sea": ["............", ".........y..", "........yyy.", ".....w...y..", ".....ww.....", ".....www....",
            ".....w......", ".rrrrrrrrr..", "..rrrrrrr...", "tt.ttt..ttt.", "tttttttttttt", "TTTTTTTTTTTT"],
    "crew": ["............", "..s...s...s.", "..s...s...s.", ".yyy.rrr.www", ".yyy.rrr.www", ".yyy.rrr.www",
             ".n.n.n.n.n.n", ".n.n.n.n.n.n", "oooooooooooo", "OOOOOOOOOOOO", "............", "............"],
    "dial": ["............", "...mmmmmm...", "..m......m..", ".m...l....m.", ".m..ll....m.", "m..llll....m",
             "m....ll....m", "m....l.r...m", "m.....r....m", "mmmmmrmmmmmm", "............", "............"],
    "fish": ["............", "............", "....ggg.....", "..gggggg...g", ".gkgggggg.gg", "ggggggggggg.",
             ".gggggggg.gg", "..GGGGGG...g", "....GGG.....", "............", "............", "............"],
    "paint": ["............", ".........oo.", "........oo..", ".......oo...", "......oo....", ".....mm.....",
              "....mmm.....", "...ppp......", "..pppp......", ".ppppp......", ".pppp.......", "..p........."],
    "waves": ["............", "............", "..tt....tt..", ".tttt..tttt.", "tt..tttt..tt", "............",
              "..TT....TT..", ".TTTT..TTTT.", "TT..TTTT..TT", "............", "wwwwwwwwwwww", "............"],
    "eye": ["............", "............", "...wwwwww...", ".ww......ww.", "w...tttt...w", "w..ttkktt..w",
            "w..ttkktt..w", "w...tttt...w", ".ww......ww.", "...wwwwww...", "............", "............"],
    "world": ["............", ".....w......", "....www.....", "...wwmww....", "..mmmmmmm..w", ".mmmmmmmmmww",
              "mmmmmmmmmmmm", "MMMMMMMMMMMM", "tttttttttttt", "tt.tttt.tttt", "TTTTTTTTTTTT", "............"],
    "night": ["............", "..l.....mmm.", ".......mm...", "......mmm...", ".l....mmm...", "......mmm...",
              "......mmmm..", ".......mmmmm", "...l....mmm.", "............", ".l......l...", "............"],
    "rod": ["..........m.", ".........m.w", "........m..w", ".......m...w", "......m....w", ".....m.....w",
            "....m......w", "...om......w", "..oo.......r", ".oo........r", "oo..........", "............"],
    "troll": ["............", "............", "....www.....", "....wtw.....", "..wwwwwww...", ".rrrrrrrrrm.",
              "..rrrrrrrr.m", "tttttttttttt", "w...w...w...", ".w...w...w..", "..g...g...g.", "............"],
    "net": ["............", "...wwwwww...", "..w.w..w.w..", ".w..w..w..w.", ".wwwwwwwwww.", ".w..w..w..w.",
            ".w..w..w..w.", ".wwwwwwwwww.", ".w..w..w..w.", "..w.w..w.w..", "...wwwwww...", "............"],
    "trap": ["............", "......y.....", "......y.....", ".oooooooooo.", ".o.o.o.o.oo.", ".oooooooooo.",
             ".o.o.o.o.oo.", ".oooooooooo.", ".o.o.r.o.oo.", ".oooooooooo.", "............", "............"],
    "spear": ["..........mm", ".........mmm", "........mm.m", ".......oo...", "......oo....", ".....oo.....",
              "....oo......", "...oo.......", "..oo........", ".oo.........", "oo..........", "............"],
    "ice": ["............", "......m.....", "......m.....", "......m.....", "wwwww.m.wwww", "wwww.....www",
            "wwww.ttt.www", "wwww.tgt.www", "wwww.ttt.www", "wwwww...wwww", "wwwwwwwwwwww", "............"],
    "reel": ["............", "....mmmm....", "...mMMMMm...", "..mMmmmmMm..", "..mMmyymMm.o", "..mMmyymMmoo",
             "..mMmmmmMm..", "...mMMMMm...", "....mmmm....", ".....MM.....", "....MMMM....", "............"],
}
for _k, _rows in ICONS.items():
    assert len(_rows) == 12 and all(len(r) == 12 for r in _rows), _k


def icon(name, size=56):
    rows = ICONS[name]
    o = [f'<svg class="thing pillar-ic" viewBox="-1 -1 14 14" width="{size}" height="{size}" style="width:{size}px;height:{size}px;flex:none" aria-hidden="true">'
         f'<rect x="-1" y="-1" width="14" height="14" style="fill:var(--win)"/>']
    for y, row in enumerate(rows):
        x = 0
        while x < 12:
            c = row[x]
            if c == ".":
                x += 1
                continue
            x2 = x
            while x2 < 12 and row[x2] == c:
                x2 += 1
            o.append(f'<rect x="{x}" y="{y}" width="{x2 - x}" height="1" style="fill:var({PAL[c]})"/>')
            x = x2
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------- hero: the boat, the crew, the storm
def hero_things(tx=520, ty=298, s=1.12):
    # soft wake on the water (an element, so not crisp)
    o = [f'<ellipse cx="{n(tx + 150 * s)}" cy="{n(ty + 92 * s)}" rx="{n(196 * s)}" ry="8" style="fill:var(--sea-glint)" opacity=".3"/>'
         f'<ellipse cx="{n(tx - 116 * s)}" cy="{n(ty + 90 * s)}" rx="36" ry="5" style="fill:var(--sea-glint)" opacity=".5"/>'
         f'<g class="thing" transform="translate({tx},{ty}) scale({s})">']
    # hull
    o.append(poly([(8, 48), (300, 48), (286, 86), (52, 86)], "--t-white"))
    o.append(poly([(8, 48), (64, 48), (52, 86)], "--t-white-2"))
    o.append(poly([(214, 48), (300, 48), (286, 86), (226, 86)], "--t-white-2"))
    o.append(poly([(44, 76), (290, 76), (286, 86), (52, 86)], "--t-red"))
    o.append(poly([(222, 76), (290, 76), (286, 86), (226, 86)], "--t-red-2"))
    o.append(poly([(4, 42), (304, 42), (300, 50), (8, 50)], "--t-navy"))
    # wheelhouse
    o.append(rect(176, 6, 62, 36, "--t-white") + rect(222, 6, 16, 36, "--t-white-2"))
    o.append(rect(170, 0, 74, 7, "--t-navy") + rect(182, 12, 30, 15, "--t-teal") + rect(204, 12, 8, 15, "--t-teal-2"))
    # mast and pennant
    o.append(rect(206, -44, 3, 44, "--t-metal") + poly([(209, -44), (240, -37), (209, -30)], "--t-red"))
    # outboard
    o.append(rect(298, 38, 16, 28, "--t-metal") + rect(306, 38, 8, 28, "--t-metal-2") + rect(303, 66, 6, 22, "--t-metal-2"))
    # crew: angler at the bow, bailer amidships, netter at the stern
    o.append(person(46, 42, 1.0, arms="fwd"))
    o.append(person(118, 42, 1.0, coat="--t-teal", coat2="--t-teal-2", hat="--t-yellow", arms="up"))
    o.append(person(270, 42, 1.0, coat="--t-red", coat2="--t-red-2", hat="--t-navy", arms="one", flip=True))
    # rod, bent, and the line
    o.append('<polyline points="30,16 6,-22 -26,-46 -58,-52" style="fill:none;stroke:var(--t-wood-2);stroke-width:3"/>')
    o.append('<polyline points="-58,-52 -96,40 -104,86" style="fill:none;stroke:var(--t-white);stroke-width:1"/>')
    # bucket and thrown water
    o.append(poly([(106, -12), (130, -12), (126, 4), (110, 4)], "--t-metal") + poly([(90, -34), (104, -18), (96, -12)], "--sea-glint")
             + poly([(80, -22), (92, -14), (84, -6)], "--sea-glint") + rect(72, -40, 5, 5, "--sea-glint"))
    # landing net
    o.append('<polyline points="259,2 286,-34" style="fill:none;stroke:var(--t-wood);stroke-width:3"/>')
    o.append(poly([(280, -52), (300, -46), (296, -28), (282, -32)], "--t-white-3"))
    # the fish: three eyes, antlers
    o.append('<g transform="translate(-150,58) rotate(-24)">')
    o.append(poly([(0, 14), (18, 2), (52, 0), (74, 10), (52, 26), (18, 26)], "--t-green"))
    o.append(poly([(18, 26), (52, 26), (74, 10), (52, 16), (18, 18)], "--t-green-2"))
    o.append(poly([(74, 10), (94, -4), (88, 12), (94, 26)], "--t-green-2"))
    o.append(rect(8, 8, 4, 4, "--t-white") + rect(15, 6, 4, 4, "--t-white") + rect(22, 5, 4, 4, "--t-white"))
    o.append(rect(9, 9, 2, 2, "--t-black") + rect(16, 7, 2, 2, "--t-black") + rect(23, 6, 2, 2, "--t-black"))
    o.append('<path d="M20,2 L16,-14 L8,-20 M16,-14 L22,-22" style="fill:none;stroke:var(--t-wood);stroke-width:3"/>')
    o.append('<path d="M30,0 L30,-16 L22,-24 M30,-16 L38,-22" style="fill:none;stroke:var(--t-wood);stroke-width:3"/>')
    o.append("</g>")
    o.append(poly([(-128, 84), (-116, 62), (-108, 84)], "--sea-glint") + poly([(-98, 84), (-90, 68), (-80, 84)], "--sea-glint")
             + poly([(-150, 84), (-144, 72), (-136, 84)], "--sea-glint"))
    # the personal storm
    o.append(poly([(-40, -150), (-6, -172), (44, -176), (96, -166), (124, -146), (104, -126), (-22, -126)], "--t-cloud"))
    o.append(poly([(-22, -126), (104, -126), (124, -146), (60, -140), (-40, -150)], "--t-cloud-2"))
    o.append(poly([(10, -176), (44, -196), (82, -184), (96, -166), (44, -176)], "--t-cloud"))
    o.append(poly([(44, -126), (30, -100), (42, -100), (32, -78), (60, -108), (48, -108), (58, -126)], "--t-bolt"))
    rain = "".join(f'<rect x="{x}" y="{y}" width="2" height="9" style="fill:var(--t-metal)"/>'
                   for x, y in [(-18, -118), (0, -104), (14, -118), (72, -116), (88, -102), (100, -118), (-6, -86), (80, -84)])
    o.append(rain)
    o.append("</g>")
    # labels on plates
    plate = 'style="font-family:var(--font-pixel);font-size:15px;letter-spacing:.06em;fill:var(--ink)"'
    line = 'style="stroke:var(--surface);stroke-width:2;fill:none"'
    o.append(f'<g><rect x="34" y="30" width="200" height="30" style="fill:var(--surface)"/><text x="46" y="50" {plate}>ELEMENTS ARE HD</text>'
             f'<path d="M234,45 H300" {line}/>'
             f'<rect x="914" y="420" width="204" height="30" style="fill:var(--surface)"/><text x="926" y="440" {plate}>THINGS ARE PS1</text>'
             f'<path d="M914,435 L880,392" {line}/>'
             f'<rect x="700" y="84" width="276" height="30" style="fill:var(--surface)"/><text x="712" y="104" {plate}>A TIER-5 PERSONAL STORM</text>'
             f'<path d="M700,99 L664,116" {line}/></g>')
    return "".join(o)


# ------------------------------------------------------------- core loops
def loops():
    fid = "lp"
    w, h = 990, 300
    o = [f'<svg class="dg" viewBox="0 0 {w} {h}" role="img" aria-label="Three nested loops: one fish in thirty seconds, one trip in thirty minutes, and a career over many sessions">', defs(fid)]

    def ring(cx, cy, r, steps, big, small, acc=None):
        k = len(steps)
        for i, s in enumerate(steps):
            a0 = -90 + i * 360 / k
            a1 = -90 + (i + 1) * 360 / k
            g = 13
            x0, y0 = cx + r * math.cos(math.radians(a0 + g)), cy + r * math.sin(math.radians(a0 + g))
            x1, y1 = cx + r * math.cos(math.radians(a1 - g)), cy + r * math.sin(math.radians(a1 - g))
            is_acc = acc is not None and i in acc
            cls = "lnacc" if is_acc else "ln"
            mk = f"{fid}-b" if is_acc else f"{fid}-a"
            o.append(f'<path class="{cls}" d="M{n(x0)},{n(y0)} A{r},{r} 0 0 1 {n(x1)},{n(y1)}" marker-end="url(#{mk})"/>')
            px, py = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
            o.append(f'<circle cx="{n(px)}" cy="{n(py)}" r="5" class="fink"/>')
            ca, sa = math.cos(math.radians(a0)), math.sin(math.radians(a0))
            lx, ly = cx + (r + 14) * ca, cy + (r + 14) * sa
            anchor = "start" if ca > 0.3 else "end" if ca < -0.3 else "middle"
            lines = s.split("|")
            if sa < -0.5:
                ly -= 4 + (len(lines) - 1) * 15
            elif sa > 0.5:
                ly += 14
            else:
                ly += 4 - (len(lines) - 1) * 7
            o.append(txt(lx, ly, s, "", anchor))
        o.append(f'<text class="tpx" x="{cx}" y="{cy - 2}" text-anchor="middle" style="font-size:22px">{e(big)}</text>')
        o.append(f'<text class="t2" x="{cx}" y="{cy + 18}" text-anchor="middle">{e(small)}</text>')

    ring(165, 152, 66, ["Find", "Present", "Hook", "Fight", "Land"], "30 S", "one fish")
    ring(495, 152, 66, ["Provision", "Sail out", "Fish and|survive", "Return|and bank", "Spend"], "30 MIN", "one trip", acc=(2,))
    ring(825, 152, 66, ["Licences", "New waters|and tiers", "Collection", "Builds and|designs", "Tournaments"], "CAREER", "many sessions")
    o.append(txt(495, 284, "The magenta arc is exposure: fish in the hold are unbanked until the boat docks.", "t2 tacc", "middle"))
    o.append("</svg>")
    return fig("".join(o), "The three loops. The middle one is where the game lives, and it is the reason the world has to be big.", scroll=True, minw=760, pad=True)


# ------------------------------------------------------------- chaos tier explorer
TIERS = [
    ("Pleasure Craft", "Breeze, light rain", "Real fish only", 0, "1.0"),
    ("Small Craft Advisory", "Squalls, fog", "Unusually large individuals", 2, "1.1"),
    ("Hold My Bait", "Gale gusts", "Colour morphs; odd lights at night", 5, "1.2"),
    ("Weather Permitting (It Isn't)", "Waterspouts", "First true mutants; compass drift", 10, "1.3"),
    ("Sign Here, Here and Here", "Lightning storms", "Bait thieves; raining fish", 15, "1.4"),
    ("Liability Waived", "Rogue waves", "Boat-biters; gravity hiccups", 22, "1.5"),
    ("Not Covered By Insurance", "Ice squalls or cyclone bands", "Pack hunters; time skips", 30, "1.6"),
    ("Next of Kin Notified", "The map's set-piece", "Small leviathans; geometry glitches", 38, "1.8"),
    ("We Tried To Warn You", "Set-pieces overlap", "Leviathan boss fights; fish schooling in the sky", 46, "2.0"),
    ("There Is No Form For This", "All of it", "All of it", 55, "2.2"),
    ("Act of Cod", "All of it, at once", "The sea itself starts to de-rez", 65, "2.5"),
]


def tier_explorer():
    t = 5
    w_, we, cr, mu, sz = TIERS[t]
    reach = 150 + 60 * t
    sc = 205 / 2250.0
    cx = cy = 230
    svg = [f'<svg class="dg" viewBox="0 0 460 470" role="img" aria-label="Top-down view of a boat with two rings: the reach of full chaos effect, and the much larger radius from which its storm is visible">']
    svg.append(f'<rect width="460" height="470" class="fsea"/>')
    for m in (750, 1500, 2250):
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="{n(m * sc)}" style="fill:none;stroke:var(--shallow-2);stroke-width:1"/>')
        svg.append(f'<text class="t2" x="{cx}" y="{n(cy - m * sc - 4)}" text-anchor="middle">{m:,} m</text>')
    svg.append(f'<circle id="tier-warn-ring" cx="{cx}" cy="{cy}" r="{n(3 * reach * sc)}" class="lnacc dash"/>')
    svg.append(f'<circle id="tier-reach-ring" cx="{cx}" cy="{cy}" r="{n(reach * sc)}" class="bxacc"/>')
    svg.append(f'<g class="thing" transform="translate({cx},{cy})"><polygon points="-9,-3 9,-3 6,4 -6,4" style="fill:var(--t-white)"/><rect x="-2" y="-8" width="5" height="5" style="fill:var(--t-navy)"/></g>')
    bx = cx + 1000 * sc
    halo = "paint-order:stroke;stroke:var(--shallow);stroke-width:3px"
    svg.append(f'<g class="thing" transform="translate({n(bx)},{cy})"><polygon points="-6,-2 6,-2 4,3 -4,3" style="fill:var(--t-red)"/></g>')
    svg.append(f'<text x="{n(bx - 30)}" y="{cy + 24}" style="{halo}">a skiff 1 km away</text>')
    svg.append(f'<text id="tier-skiff" class="t2" x="{n(bx - 30)}" y="{cy + 40}" style="{halo}">sees it coming</text>')
    svg.append(f'<text class="tacc" x="16" y="452" style="font-weight:600">dashed: storm visible from here</text>')
    svg.append(f'<text x="16" y="434" style="font-weight:600">filled: full effect</text>')
    svg.append("</svg>")
    panel = (f'<div class="ps1"><div class="ps1-h">Chaos dial</div>'
             f'<div class="field"><label for="tier-range" style="color:var(--win-dim)">Tier <output id="tier-out" for="tier-range" style="color:var(--win-ink);font-size:1.4rem">{t}</output> of 10</label>'
             f'<input type="range" id="tier-range" min="0" max="10" step="1" value="{t}"></div>'
             f'<dl><dt>Waiver</dt><dd id="tier-waiver">{e(w_)}</dd><dt>Weather ceiling</dt><dd id="tier-weather">{e(we)}</dd>'
             f'<dt>Creatures</dt><dd id="tier-creat">{e(cr)}</dd><dt>Mutation chance</dt><dd id="tier-mut">{mu}%</dd>'
             f'<dt>Size ceiling</dt><dd id="tier-size">×{sz}</dd><dt>Full effect within</dt><dd id="tier-reach">{reach:,} m</dd>'
             f'<dt>Storm visible from</dt><dd id="tier-warn">at least {3 * reach:,} m</dd></dl>'
             f'<div class="dim" id="tier-note">From tier 3 a weather cell forms over you and travels with you.</div></div>')
    body = f'<div class="two" style="padding:16px">{panel}<div>{"".join(svg)}</div></div>'
    return fig(body, "Drag the dial. Reach grows by 60 m per tier; the warning is always at least three times the reach, which is what makes proximity a choice.", tag="Try it")


def pacing():
    w, h = 760, 210
    pts = [(40, 160), (120, 152), (190, 120), (250, 70), (300, 44), (340, 60), (390, 130), (450, 160), (520, 150), (580, 112), (630, 58), (668, 40), (700, 62), (730, 120)]
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    o = [f'<svg class="dg" viewBox="0 0 {w} {h}" role="img" aria-label="Schematic of the chaos director: intensity builds to a peak, relaxes, then builds again">']
    o.append(f'<line class="ln2" x1="40" y1="176" x2="740" y2="176"/><line class="ln2" x1="40" y1="20" x2="40" y2="176"/>')
    o.append(f'<path class="lnacc" d="{d}" style="stroke-width:2.4;stroke-linejoin:round"/>')
    for x, y in [(190, 120), (250, 70), (300, 44), (580, 112), (630, 58), (668, 40)]:
        o.append(f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" class="fink"/>')
    o.append(txt(150, 100, "build", "tit", "middle") + txt(300, 30, "peak", "tit", "middle") + txt(420, 196, "relax, on purpose", "tit", "middle") + txt(668, 26, "peak", "tit", "middle"))
    o.append(txt(46, 16, "intensity for one cluster of players", "t2") + txt(740, 196, "time", "t2", "end"))
    o.append(txt(204, 126, "each square is an event card", "t2"))
    o.append("</svg>")
    return fig("".join(o), "Illustration, not data. The director builds toward a peak, then deliberately backs off, the way Left 4 Dead's does.", scroll=True, minw=560, pad=True)


def grammar():
    steps = [("Find", "Reads the world and the instruments", "Ecology, weather, time"),
             ("Present", "Places the bait: aim, power, depth, speed", "Method and tackle filter which species respond"),
             ("Hook", "Reacts to a species-specific tell", "Timing window, widened by tackle"),
             ("Fight", "Keeps tension in the band by answering the fish's moves", "Reading tells; tackle widens the band, fish size narrows it"),
             ("Land", "Nets, gaffs or hauls, often a crewmate's job", "Timing; a second player makes it much easier")]
    li = "".join(f'<li><span class="s-n">STEP {i + 1}</span><b>{e(a)}</b><small>{e(b)}</small><small><em>What decides the outcome:</em> {e(c)}</small></li>' for i, (a, b, c) in enumerate(steps))
    return f'<ol class="steps">{li}</ol>'


def mutant():
    w, h = 760, 300
    o = [f'<svg class="dg" viewBox="0 0 {w} {h}" role="img" aria-label="A walleye with three eyes and antlers, with its five mutation sockets marked: eyes, head, back, belly and tail">']
    o.append('<g class="thing" transform="translate(60,84)">')
    body = [(0, 70), (44, 44), (120, 30), (230, 40), (300, 62), (300, 82), (226, 104), (120, 112), (44, 96)]
    o.append(poly(body, "--t-green"))
    o.append(poly([(0, 70), (44, 96), (120, 112), (226, 104), (300, 82), (226, 86), (120, 90), (44, 80)], "--t-yellow"))
    o.append(poly([(44, 44), (120, 30), (230, 40), (300, 62), (230, 54), (120, 46)], "--t-green-2"))
    for sx in (96, 136, 176, 216):
        o.append(poly([(sx, 40), (sx + 14, 40), (sx + 6, 88), (sx - 8, 88)], "--t-green-2", 'opacity=".55"'))
    o.append(poly([(300, 62), (350, 30), (336, 72), (350, 114), (300, 82)], "--t-green-2"))
    o.append(poly([(110, 30), (124, 4), (140, 26), (152, 2), (170, 30), (186, 8), (200, 36)], "--t-green-2"))
    o.append(poly([(120, 112), (136, 134), (160, 110)], "--t-yellow-2") + poly([(210, 104), (224, 124), (240, 100)], "--t-yellow-2"))
    for ex, ey in ((26, 58), (44, 52), (62, 48)):
        o.append(rect(ex, ey, 11, 11, "--t-white") + rect(ex + 3, ey + 3, 5, 5, "--t-black"))
    o.append('<path d="M40,42 L34,10 L18,-4 M34,10 L46,-8" style="fill:none;stroke:var(--t-wood);stroke-width:6"/>')
    o.append('<path d="M70,36 L72,4 L58,-14 M72,4 L90,-10" style="fill:none;stroke:var(--t-wood);stroke-width:6"/>')
    o.append(poly([(0, 70), (16, 76), (40, 78), (16, 82)], "--t-black"))
    o.append("</g>")
    marks = [(120, 164, "eyes", 114, 236), (148, 104, "head", 148, 52), (250, 108, "back", 330, 52), (250, 196, "belly", 300, 262), (398, 156, "tail", 440, 240)]
    for x, y, lab, lx, ly in marks:
        o.append(f'<line class="lnacc" x1="{x}" y1="{y}" x2="{lx}" y2="{ly - (4 if ly > y else -6)}"/><circle cx="{x}" cy="{y}" r="6" class="bxacc"/>')
        o.append(txt(lx, ly + (10 if ly > y else 0), "socket: " + lab, "tacc", "middle", "font-weight:600"))
    px = 500
    o.append(box(px, 40, 240, 224, "bx2"))
    o.append(txt(px + 14, 64, "THREE-EYED ANTLERED WALLEYE", "tpx", "start", "font-size:11.5px"))
    genes = [("Size", "scaled toward the tier's ceiling"), ("Colour and pattern", "tiger stripes"), ("Morphology", "third eye, antlers"), ("Behaviour", "teleports once per fight"), ("Aura", "none")]
    for i, (g, v) in enumerate(genes):
        o.append(txt(px + 14, 92 + i * 34, g, "", "start", "font-weight:600") + txt(px + 14, 107 + i * 34, v, "t2"))
    o.append("</svg>")
    return fig("".join(o), "A mutant is a real species plus a small genome. Morphology genes are parts plugged into sockets, the same system that builds rods and boats.", scroll=True, minw=640, pad=True)


# ------------------------------------------------------------- boats
def boats_lineup():
    s = 13.0
    wl = 150
    o = ['<svg class="dg" viewBox="0 0 940 232" role="img" aria-label="The five boat classes drawn to the same scale, from a 4.5 metre skiff to a 13.5 metre houseboat">']
    o.append('<rect x="0" y="150" width="940" height="34" class="fsea"/><line x1="0" x2="940" y1="150" y2="150" style="stroke:var(--shallow-2);stroke-width:2"/>')
    o.append('<g class="thing">')
    x = 60
    # skiff 4.5 m
    L = 4.5 * s
    o.append(poly([(x, wl - 12), (x + L, wl - 12), (x + L - 6, wl + 4), (x + 8, wl + 4)], "--t-red") + rect(x, wl - 14, L, 3, "--t-white"))
    o.append(rect(x + L, wl - 16, 5, 14, "--t-metal") + person(x + 26, wl - 12, 0.55))
    lab = [(x + L / 2, "Skiff", "4 to 5 m, crew 1 to 2")]
    x += L + 50
    # center console 7.5 m
    L = 7.5 * s
    o.append(poly([(x, wl - 18), (x + L, wl - 18), (x + L - 8, wl + 4), (x + 14, wl + 4)], "--t-white") + poly([(x, wl - 18), (x + 22, wl - 18), (x + 14, wl + 4)], "--t-white-2"))
    o.append(rect(x - 2, wl - 21, L + 4, 4, "--t-navy") + rect(x + 44, wl - 34, 14, 14, "--t-white-2") + rect(x + 38, wl - 50, 2, 30, "--t-metal") + rect(x + 62, wl - 50, 2, 30, "--t-metal") + rect(x + 32, wl - 53, 38, 4, "--t-navy"))
    o.append(rect(x + L, wl - 24, 6, 18, "--t-metal") + rect(x + L + 7, wl - 24, 6, 18, "--t-metal-2") + person(x + 76, wl - 21, 0.55, coat="--t-teal", coat2="--t-teal-2"))
    lab.append((x + L / 2, "Center console", "7 to 8 m, crew 2 to 4"))
    x += L + 60
    # workboat 12 m
    L = 12 * s
    o.append(poly([(x, wl - 26), (x + L, wl - 26), (x + L - 8, wl + 4), (x + 16, wl + 4)], "--t-navy") + poly([(x + 10, wl - 4), (x + L - 6, wl - 4), (x + L - 8, wl + 4), (x + 16, wl + 4)], "--t-red-2"))
    o.append(rect(x - 2, wl - 29, L + 4, 4, "--t-white") + rect(x + 22, wl - 58, 44, 30, "--t-white") + rect(x + 54, wl - 58, 12, 30, "--t-white-2") + rect(x + 28, wl - 52, 22, 11, "--t-teal") + rect(x + 18, wl - 62, 52, 5, "--t-red"))
    o.append(rect(x + 44, wl - 86, 3, 24, "--t-metal") + rect(x + 104, wl - 62, 3, 34, "--t-metal") + rect(x + 104, wl - 62, 26, 3, "--t-metal"))
    for k in range(3):
        o.append(rect(x + 116 + k * 12, wl - 40, 10, 11, "--t-wood") + rect(x + 118 + k * 12, wl - 38, 6, 7, "--t-wood-2"))
    o.append(person(x + 88, wl - 29, 0.55, coat="--t-yellow"))
    lab.append((x + L / 2, "Workboat", "11 to 13 m, crew 3 to 6"))
    x += L + 44
    # sportfisher 13 m
    L = 13 * s
    o.append(poly([(x, wl - 28), (x + L, wl - 20), (x + L - 6, wl + 4), (x + 20, wl + 4)], "--t-white") + poly([(x, wl - 28), (x + 30, wl - 27), (x + 20, wl + 4)], "--t-white-2"))
    o.append(poly([(x + 40, wl - 27), (x + 124, wl - 24), (x + 124, wl - 44), (x + 56, wl - 46)], "--t-white-2") + rect(x + 62, wl - 42, 50, 9, "--t-teal"))
    o.append(rect(x + 70, wl - 62, 42, 16, "--t-white") + rect(x + 66, wl - 65, 50, 4, "--t-navy"))
    o.append(f'<polyline points="{n(x + 90)},{wl - 62} {n(x + 40)},{wl - 110}" style="fill:none;stroke:var(--t-metal);stroke-width:2"/><polyline points="{n(x + 96)},{wl - 62} {n(x + 150)},{wl - 110}" style="fill:none;stroke:var(--t-metal);stroke-width:2"/>')
    o.append(rect(x + 140, wl - 32, 10, 10, "--t-wood") + person(x + 92, wl - 62, 0.5, coat="--t-red", coat2="--t-red-2", hat="--t-white"))
    lab.append((x + L / 2, "Sportfisher", "12 to 14 m, crew 3 to 6"))
    x += L + 40
    # houseboat 13.5 m
    L = 13.5 * s
    o.append(poly([(x, wl - 10), (x + L, wl - 10), (x + L - 4, wl + 4), (x + 4, wl + 4)], "--t-metal") + rect(x + 12, wl - 50, L - 40, 40, "--t-wood") + rect(x + 12, wl - 50, L - 40, 6, "--t-wood-2"))
    for k in range(4):
        o.append(rect(x + 24 + k * 30, wl - 38, 16, 14, "--t-teal"))
    o.append(rect(x + 6, wl - 55, L - 28, 5, "--t-red") + rect(x + 30, wl - 72, 8, 17, "--t-metal-2") + rect(x + 60, wl - 66, 60, 2, "--t-metal") + person(x + 146, wl - 10, 0.55, coat="--t-pink", coat2="--t-red-2", hat="--t-yellow"))
    lab.append((x + L / 2, "Houseboat", "12 to 15 m, your home"))
    o.append("</g>")
    for cx, a, b in lab:
        o.append(txt(cx, 204, a, "", "middle", "font-weight:600") + txt(cx, 220, b, "t2", "middle"))
    o.append(f'<line class="ln" x1="24" y1="26" x2="{24 + 5 * s}" y2="26"/><line class="ln" x1="24" y1="21" x2="24" y2="31"/><line class="ln" x1="{24 + 5 * s}" y1="21" x2="{24 + 5 * s}" y2="31"/>')
    o.append(txt(24 + 5 * s + 8, 30, "5 m. The figures are 1.8 m tall.", "t2"))
    o.append("</svg>")
    return fig("".join(o), "The five classes at one scale.", scroll=True, minw=820, pad=True)


def flooding():
    o = ['<svg class="dg" viewBox="0 0 780 200" role="img" aria-label="Three hull cross-sections: one flooded compartment, then a list as water adds weight, then sinking">']

    def hull(cx, wl, tilt, sink, flooded, title, sub):
        o.append(f'<rect x="{cx - 120}" y="{wl}" width="240" height="{176 - wl}" class="fsea"/>')
        o.append(f'<g transform="translate({cx},{wl + sink}) rotate({tilt})">')
        o.append('<polygon points="-70,-34 70,-34 54,26 -54,26" class="bx"/>')
        tn = math.tan(math.radians(tilt))
        for comp, lvl in flooded.items():
            x0 = [-70, -23, 23][comp]
            x1 = [-23, 23, 70][comp]
            xc = (x0 + x1) / 2
            ya = max(-34, min(26, 26 - lvl - (x0 - xc) * tn))
            yb = max(-34, min(26, 26 - lvl - (x1 - xc) * tn))

            def side(xv, yv):
                lim = 70 - 16 * (yv + 34) / 60.0
                return max(-lim, min(lim, xv))
            o.append(f'<polygon points="{n(side(x0, ya))},{n(ya)} {n(side(x1, yb))},{n(yb)} {n(side(x1, 26))},26 {n(side(x0, 26))},26" class="fsea2"/>')
        o.append('<line class="ln" x1="-23" y1="-34" x2="-23" y2="26"/><line class="ln" x1="23" y1="-34" x2="23" y2="26"/>')
        o.append("</g>")
        o.append(f'<line x1="{cx - 120}" x2="{cx + 120}" y1="{wl}" y2="{wl}" style="stroke:var(--shallow-2);stroke-width:2"/>')
        o.append(txt(cx, 22, title, "", "middle", "font-weight:600") + txt(cx, 38, sub, "t2", "middle"))

    hull(130, 104, 0, 0, {2: 26}, "1. A hole", "one compartment floods")
    hull(390, 104, 13, 8, {2: 44, 1: 14}, "2. Water is weight", "the boat lists")
    hull(650, 104, 16, 34, {2: 60, 1: 44, 0: 22}, "3. Too much of it", "the boat sinks; the hold floats free")
    o.append("</svg>")
    return fig("".join(o), "Hulls are divided into compartments, so a boat lists before it sinks, and a crew that bails and patches can save it.", scroll=True, minw=620, pad=True)


def club():
    w, h = 760, 340
    o = [f'<svg class="thing" viewBox="0 0 {w} {h}" role="img" aria-label="A tiny stage under a mirror ball. A fish wearing a bow tie has just taken off its top hat. The crowd cheers and throws coins.">']
    o.append(rect(0, 0, w, h, "--t-navy-2"))
    o.append(poly([(0, 0), (150, 0), (118, 250), (0, 270)], "--t-red") + poly([(60, 0), (150, 0), (118, 250), (84, 254)], "--t-red-2"))
    o.append(poly([(w, 0), (w - 150, 0), (w - 118, 250), (w, 270)], "--t-red") + poly([(w - 60, 0), (w - 150, 0), (w - 118, 250), (w - 84, 254)], "--t-red-2"))
    o.append(poly([(240, 40), (520, 40), (640, 250), (120, 250)], "--t-bolt", 'opacity=".13"'))
    o.append(poly([(100, 236), (660, 236), (720, 286), (40, 286)], "--t-wood") + poly([(40, 286), (720, 286), (720, 300), (40, 300)], "--t-wood-2"))
    # mirror ball
    o.append(rect(378, 0, 4, 34, "--t-metal") + poly([(360, 34), (400, 34), (414, 52), (400, 72), (360, 72), (346, 52)], "--t-metal"))
    o.append(poly([(360, 34), (380, 34), (380, 72), (360, 72), (346, 52)], "--t-white-2") + rect(366, 42, 8, 8, "--t-white") + rect(388, 54, 8, 8, "--t-white"))
    for x1, y1, x2, y2 in [(340, 60, 250, 120), (420, 60, 520, 110), (352, 76, 300, 170), (410, 76, 470, 180)]:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:var(--t-bolt);stroke-width:2" opacity=".5"/>')
    # the performer, upright on its tail
    o.append('<g transform="translate(380,236)">')
    o.append(poly([(-26, 0), (0, -22), (26, 0), (0, -8)], "--t-green-2"))
    o.append(poly([(-20, -22), (20, -22), (30, -90), (16, -134), (-16, -134), (-30, -90)], "--t-green"))
    o.append(poly([(4, -22), (20, -22), (30, -90), (16, -134), (6, -134)], "--t-green-2"))
    o.append(poly([(-16, -134), (16, -134), (0, -156)], "--t-green"))
    o.append(rect(-14, -128, 9, 9, "--t-white") + rect(5, -128, 9, 9, "--t-white") + rect(-11, -125, 4, 4, "--t-black") + rect(8, -125, 4, 4, "--t-black"))
    o.append(poly([(-10, -108), (10, -108), (0, -100)], "--t-black"))
    o.append(poly([(-16, -94), (0, -86), (-16, -78)], "--t-pink") + poly([(16, -94), (0, -86), (16, -78)], "--t-pink") + rect(-3, -89, 6, 6, "--t-red"))
    o.append(poly([(-30, -90), (-62, -116), (-56, -124), (-26, -104)], "--t-green-2") + poly([(30, -90), (54, -70), (48, -62), (26, -78)], "--t-green-2"))
    o.append("</g>")
    # the hat, in the air
    o.append('<g transform="translate(300,84) rotate(-24)">' + rect(-20, 0, 40, 6, "--t-black") + rect(-13, -26, 26, 26, "--t-black") + rect(-13, -8, 26, 5, "--t-red") + "</g>")
    for x1, y1, x2, y2 in [(326, 112, 340, 124), (316, 122, 328, 134), (334, 100, 348, 110)]:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:var(--t-white);stroke-width:2"/>')
    # coins
    for cx, cy in [(204, 150), (236, 196), (540, 140), (584, 192), (470, 96), (182, 214)]:
        o.append(rect(cx, cy, 8, 8, "--t-yellow") + rect(cx + 5, cy, 3, 8, "--t-yellow-2"))
    # the crowd
    crowd = [(80, "--t-yellow", "up"), (150, "--t-teal", "one"), (226, "--t-red", "up"), (304, "--t-white", "down"), (452, "--t-pink", "up"), (530, "--t-yellow", "one"), (606, "--t-teal", "up"), (684, "--t-red", "down")]
    for i, (cx, coat, arms) in enumerate(crowd):
        o.append(person(cx, 356, 1.5, coat=coat, coat2="--t-navy", hat="--t-black" if i % 2 else "--t-wood", arms=arms, flip=bool(i % 2)))
    o.append('<rect x="250" y="268" width="260" height="34" style="fill:var(--t-navy-2);stroke:var(--t-pink);stroke-width:3"/>'
             '<text x="380" y="291" text-anchor="middle" style="font-family:var(--font-pixel);font-size:17px;letter-spacing:.08em;fill:var(--t-pink)">THE FISH STRIPPERS</text>')
    o.append("</svg>")
    return fig("".join(o), "The whole act. One accessory each, and the show builds to the removal of the hat.", maxw=900)
