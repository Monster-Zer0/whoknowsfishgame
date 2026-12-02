"""Hand-drawn figures, part B: worlds, customization, architecture, workflow."""
import math
from figs_a import e, n, fig, defs, txt, box, tbox, arrow, poly, rect, person, icon


# ------------------------------------------------------------- worlds
def vista():
    fid = "vs"
    o = [f'<svg class="dg" viewBox="0 0 800 330" role="img" aria-label="A framed view annotated with what the generator scores: relief, the share of water, three depth layers, a landmark and the sunset">', defs(fid)]
    o.append('<rect x="150" y="24" width="420" height="250" class="fsea"/>')
    o.append('<circle cx="392" cy="158" r="20" style="fill:var(--sun)"/>')
    o.append('<polygon points="150,168 210,120 262,140 318,104 372,138 430,112 492,142 540,118 570,134 570,172 150,172" style="fill:var(--ridge-1)"/>')
    o.append('<polygon points="150,172 150,92 196,64 236,110 270,150 300,172" style="fill:var(--ridge-2)"/>')
    o.append('<polygon points="570,172 570,60 520,40 470,96 440,150 420,172" style="fill:var(--ridge-3)"/>')
    o.append('<rect x="150" y="170" width="420" height="104" class="fsea2"/>')
    o.append('<polygon points="150,274 150,206 190,214 236,244 262,274" style="fill:var(--ridge-4)"/>')
    o.append('<g class="thing"><rect x="496" y="150" width="8" height="24" style="fill:var(--t-white)"/><rect x="494" y="146" width="12" height="5" style="fill:var(--t-red)"/><rect x="488" y="172" width="24" height="6" style="fill:var(--t-metal-2)"/></g>')
    o.append('<rect x="150" y="24" width="420" height="250" class="ln" style="stroke-width:2"/>')
    # annotations
    o.append(f'<line class="lnacc" x1="588" y1="170" x2="588" y2="274"/><line class="lnacc" x1="582" y1="170" x2="594" y2="170"/><line class="lnacc" x1="582" y1="274" x2="594" y2="274"/>')
    o.append(txt(600, 212, "water fills between|a third and two thirds|of the frame", "tacc"))
    o.append(f'<line class="lnacc" x1="132" y1="64" x2="132" y2="172"/><line class="lnacc" x1="126" y1="64" x2="138" y2="64"/><line class="lnacc" x1="126" y1="172" x2="138" y2="172"/>')
    o.append(txt(120, 112, "vertical|relief", "tacc", "end"))
    for x, y, lab in [(196, 250, "1 near"), (226, 122, "2 middle"), (330, 128, "3 far")]:
        o.append(f'<rect x="{x - 4}" y="{y - 13}" width="{len(lab) * 7.4 + 10}" height="18" class="fsurf"/>' + txt(x + 1, y, lab, "", "start", "font-weight:600"))
    o.append('<circle cx="500" cy="160" r="22" class="lnacc"/>' + f'<line class="lnacc" x1="516" y1="176" x2="540" y2="296"/>')
    o.append(txt(540, 312, "a landmark in view", "tacc", "middle"))
    o.append(f'<line class="lnacc" x1="392" y1="182" x2="360" y2="296"/>' + txt(350, 312, "the sun sets over water", "tacc", "middle"))
    o.append("</svg>")
    return fig("".join(o), "What the generator measures in a view. Worlds whose views score below the threshold are rerolled.", scroll=True, minw=600, pad=True)


def fjord_section():
    fid = "fs"
    sl = 150

    def Y(m):
        return sl - m * 0.12

    prof = [(30, -260), (120, -200), (200, -90), (250, -32), (300, -60), (360, -300), (450, -560), (540, -580), (620, -420),
            (700, -180), (750, -40), (775, 0), (800, 15), (830, 60), (870, 260), (890, 420)]
    o = [f'<svg class="dg" viewBox="0 0 920 340" role="img" aria-label="Long section of the fjord from the open sea to the glacier: a shallow sill near the mouth, a trench up to 600 metres deep, and walls about a thousand metres high">', defs(fid)]
    o.append('<polygon points="210,150 262,66 330,36 420,30 500,44 520,62 540,40 600,28 700,40 780,34 860,26 890,30 890,150" class="fland" opacity=".75"/>')
    water = [(30, sl)] + [(775, sl)] + [(x, Y(m)) for x, m in reversed(prof) if m <= 0]
    o.append(f'<polygon points="{" ".join(f"{x},{n(y)}" for x, y in water)}" class="fsea"/>')
    land = [(x, Y(m)) for x, m in prof] + [(890, 320), (30, 320)]
    o.append(f'<polygon points="{" ".join(f"{x},{n(y)}" for x, y in land)}" class="fland2"/>')
    o.append('<polygon points="806,140 890,92 890,104 818,146" class="fice"/><polyline points="806,140 890,92" class="ln2"/>')
    o.append(f'<line x1="30" x2="775" y1="{sl}" y2="{sl}" style="stroke:var(--series-1);stroke-width:1.5"/>')
    o.append(f'<line x1="520" x2="520" y1="62" y2="{sl}" style="stroke:var(--series-1);stroke-width:2"/>')
    o.append('<g class="thing"><rect x="786" y="140" width="7" height="6" style="fill:var(--t-red)"/><rect x="796" y="138" width="7" height="6" style="fill:var(--t-red)"/></g>')
    for m, lab in [(0, "sea level"), (-300, "300 m down"), (-600, "600 m down")]:
        o.append(f'<line class="ln2 dash" x1="30" x2="110" y1="{n(Y(m))}" y2="{n(Y(m))}"/>' + txt(34, Y(m) - 5, lab, "t2"))
    o.append(txt(180, 142, "open sea", "tit", "middle"))
    o.append(f'<line class="lnacc" x1="250" y1="{n(Y(-32) - 3)}" x2="250" y2="112"/>' + txt(250, 104, "the sill, about 30 m", "tacc", "middle", "font-weight:600"))
    o.append(txt(495, 196, "the trench, 300 to 600 m", "tit", "middle"))
    o.append(txt(520, 20, "a hanging valley and its waterfall", "t2", "middle") + f'<line class="ln2" x1="520" y1="26" x2="520" y2="58"/>')
    o.append(txt(330, 20, "walls about 1,000 m high", "t2", "middle"))
    o.append(f'<line class="ln2" x1="795" y1="136" x2="760" y2="100"/>' + txt(756, 94, "cabin village", "", "end", "font-weight:600"))
    o.append(txt(880, 78, "glacier", "", "end", "font-weight:600"))
    o.append(txt(60, 312, "Vertical scale exaggerated.", "t2"))
    o.append("</svg>")
    return fig("".join(o), "How the fjord recipe shapes the ground. The valley is carved below sea level and leaves a shallow sill near the mouth, as real fjords have. The sill is where the whirlpool lives.", scroll=True, minw=700, pad=True)


def atoll_stages():
    fid = "at"
    o = [f'<svg class="dg" viewBox="0 0 900 250" role="img" aria-label="Three stages of an island chain: a young high island with a fringing reef, a sinking island inside a barrier reef and lagoon, and an atoll with no island left">', defs(fid)]
    sl = 120
    for i, (peak, title, sub) in enumerate([(26, "Youngest: a high island", "the reef hugs the shore"),
                                            (88, "Older: the island sinks", "a barrier reef, and a lagoon behind it"),
                                            (146, "Oldest: an atoll", "the island is gone; the reef kept growing")]):
        x0 = 20 + i * 295
        o.append(f'<rect x="{x0}" y="{sl}" width="270" height="92" class="fsea"/>')
        # the volcano
        o.append(f'<polygon points="{x0 + 14},212 {x0 + 135},{peak} {x0 + 256},212" class="fland2"/>')
        # water over the sunk part
        if peak > sl:
            o.append(f'<rect x="{x0 + 60}" y="{sl}" width="150" height="{peak - sl + 8}" class="fsea2"/>')
        elif i == 1:
            o.append(f'<polygon points="{x0 + 72},{sl} {x0 + 112},{sl} {x0 + 96},150 {x0 + 72},150" class="fsea2"/><polygon points="{x0 + 158},{sl} {x0 + 198},{sl} {x0 + 198},150 {x0 + 174},150" class="fsea2"/>')
        # reef
        rx = [(78, 190)] if i == 0 else [(58, 200)]
        for a, b in rx:
            hgt = 12 if i == 0 else (44 if i == 1 else 78)
            o.append(f'<rect x="{x0 + a}" y="{sl - 2}" width="14" height="{hgt}" style="fill:var(--reef);stroke:var(--ink);stroke-width:1"/>'
                     f'<rect x="{x0 + b}" y="{sl - 2}" width="14" height="{hgt}" style="fill:var(--reef);stroke:var(--ink);stroke-width:1"/>')
        if i == 2:
            o.append(f'<rect x="{x0 + 58}" y="{sl - 7}" width="14" height="6" class="fland"/><rect x="{x0 + 200}" y="{sl - 7}" width="14" height="6" class="fland"/>')
        o.append(f'<line x1="{x0}" x2="{x0 + 270}" y1="{sl}" y2="{sl}" style="stroke:var(--series-1);stroke-width:1.5"/>')
        o.append(txt(x0 + 135, 232, title, "", "middle", "font-weight:600") + txt(x0 + 135, 247, sub, "t2", "middle"))
        if i > 0:
            o.append(arrow(x0 + 135, 196 - 30, x0 + 135, 196, fid, acc=True) + txt(x0 + 144, 186, "sinking", "tacc"))
    o.append(txt(750, 142, "lagoon", "tit", "middle"))
    o.append("</svg>")
    return fig("".join(o), "The archipelago recipe is the real process, run forward. The reef grows upward at sea level while the island under it sinks. Each island in the chain is at a different age.", scroll=True, minw=700, pad=True)


def seiche():
    fid = "se"
    o = [f'<svg class="dg" viewBox="0 0 800 230" role="img" aria-label="Cross-section of the lake during the seiche: the water tilts toward one end and drains the bay at the other, exposing a drowned town">', defs(fid)]
    o.append('<polygon points="31,74 650,150 560,180 140,180" class="fsea"/>')
    o.append('<polygon points="20,64 140,180 560,180 650,150 720,138 780,64 780,220 20,220" class="fland2"/>')
    o.append('<line x1="56" x2="752" y1="104" y2="104" class="ln2 dash"/>' + txt(400, 98, "normal level", "t2", "middle"))
    o.append('<line x1="31" y1="74" x2="650" y2="150" style="stroke:var(--series-1);stroke-width:2"/>')
    o.append('<g class="thing">' + "".join(
        f'<rect x="{x}" y="{y}" width="12" height="10" style="fill:var(--t-wood)"/><polygon points="{x - 2},{y} {x + 6},{y - 8} {x + 14},{y}" style="fill:var(--t-red-2)"/>'
        for x, y in [(664, 138), (684, 134), (704, 131)]) + '<rect x="690" y="112" width="5" height="20" style="fill:var(--t-white-3)"/></g>')
    o.append(arrow(430, 60, 250, 46, fid, acc=True) + txt(344, 40, "wind and pressure push the lake to one end", "tacc", "middle"))
    o.append(txt(60, 204, "the water piles up here,|then comes back as a wall", "", "start"))
    o.append(txt(770, 204, "the bay drains, and a drowned town|stands in the mud to be walked through", "", "end"))
    o.append("</svg>")
    return fig("".join(o), "The great lake's set-piece. Seiches are real: a whole lake sloshes like a bath. Here it is the one event that needs the water level to change.", scroll=True, minw=640, pad=True)


# ------------------------------------------------------------- customization
def one_system():
    fid = "os"
    o = [f'<svg class="dg" viewBox="0 0 840 280" role="img" aria-label="One system of three parts, the socket graph, the stat pipeline and indexed paint, used for rods, boats, characters, houseboats and fish mutations">', defs(fid)]
    o.append(box(30, 26, 280, 228, "bxacc") + txt(170, 52, "ONE SYSTEM", "tpx tacc", "middle"))
    for i, (a, b) in enumerate([("Socket graph", "parts plug into typed sockets"), ("Stat pipeline", "modifiers in, gameplay numbers out"), ("Indexed paint", "a 16-colour palette and a tiny image")]):
        o.append(tbox(50, 66 + i * 60, 240, 50, a, b))
    uses = ["Rods and tackle", "Boats", "Characters and clothing", "Houseboats", "Fish mutations"]
    for i, u in enumerate(uses):
        y = 22 + i * 50
        o.append(tbox(580, y, 230, 36, u, cls="bx2"))
        o.append(f'<path class="ln" d="M310,140 C420,140 470,{y + 18} 578,{y + 18}" marker-end="url(#{fid}-a)"/>')
    o.append(txt(440, 268, "built once, used five times", "tit", "middle"))
    o.append("</svg>")
    return fig("".join(o), "Five customization systems would consume the project. This is one system.", scroll=True, minw=640, pad=True)


def rod_tree():
    fid = "rt"
    o = [f'<svg class="dg" viewBox="0 0 880 250" role="img" aria-label="A rod as a tree of parts: the blank is the root; grip, reel seat, guides and tip plug into it; reel, spool, line, leader and terminal tackle chain from the reel seat">', defs(fid)]
    o.append(tbox(20, 106, 100, 34, "Blank", "the root", "bxacc"))
    rows = [(26, "Grip"), (86, "Reel seat"), (146, "Guides"), (206, "Tip")]
    for y, name in rows:
        o.append(f'<path class="ln" d="M120,123 H138 V{y + 15} H156" marker-end="url(#{fid}-a)"/>')
        o.append(tbox(160, y, 100, 30, name))
        o.append(f'<circle cx="160" cy="{y + 15}" r="4.5" class="facc"/>')
    chain = ["Reel", "Spool", "Line", "Leader", "Terminal|tackle"]
    for i, name in enumerate(chain):
        x = 282 + i * 120
        o.append(arrow(x - 22, 101, x - 4, 101, fid))
        o.append(tbox(x, 82 if "|" in name else 86, 100, 38 if "|" in name else 30, name))
        o.append(f'<circle cx="{x}" cy="101" r="4.5" class="facc"/>')
    o.append(f'<circle cx="300" cy="226" r="4.5" class="facc"/>' + txt(312, 230, "a typed socket: only parts that fit can plug in", "t2"))
    o.append("</svg>")
    return fig("".join(o), "A rod is a tree. Boats, characters, houseboats and mutant fish are trees of the same kind.", scroll=True, minw=720, pad=True)


def part_card():
    stats = [("Drag max", "+6.0 kg"), ("Retrieve rate", "+0.74 m per turn"), ("Line capacity", "+180 m"), ("Fits", "spin reel seat"),
             ("Provides", "spool socket"), ("Paint regions", "body, handle, spool"), ("Texture", "64 px, 16 colours")]
    dl = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in stats)
    body = (f'<div class="ps1" style="max-width:460px"><div class="ps1-h">Brass spin reel 2500</div>'
            f'<div style="display:flex;gap:14px;align-items:flex-start">{icon("reel", 76)}<dl>{dl}</dl></div>'
            f'<div class="dim">Stock · 1 affix slot · needs Angler licence I · 120</div></div>')
    return fig(body, "The same data file as the player would meet it at the assembly bench.", bare=True)


SPRITE = [
    "........................",
    "...........5555555......",
    "...........4444444...b..",
    "...........4666644...b9.",
    "...........4666644...b99",
    "..a........4444444...b..",
    ".999.......4444444...b..",
    ".999......77777777...b88",
    "222222222222222222222288",
    ".00000000000000000011188",
    "..0000000000000000111.8.",
    "...3333333333333333...8.",
    "....33333333333333......",
    "dd..ddd...dd...ddd..dd..",
]
assert all(len(r) == 24 for r in SPRITE), [len(r) for r in SPRITE]
PALETTES = [
    ("Stock", ["#f4f1e8", "#d2cbb9", "#cf3b30", "#93261f", "#2b3f5a", "#192638", "#2f8f8a", "#a06e3e", "#98a3ac", "#f2b820", "#e2a67c", "#1a1d22", "#56606e", "#dff1fb", "#739f5a", "#e88bb0"]),
    ("Regatta", ["#2f8f8a", "#1f625f", "#f2b820", "#192638", "#f4f1e8", "#d2cbb9", "#2b3f5a", "#a06e3e", "#98a3ac", "#cf3b30", "#e2a67c", "#1a1d22", "#56606e", "#dff1fb", "#739f5a", "#e88bb0"]),
    ("Night shift", ["#1a1d22", "#2b3f5a", "#e88bb0", "#56606e", "#192638", "#0b1528", "#ffe25a", "#6f4927", "#626d76", "#739f5a", "#b98058", "#98a3ac", "#56606e", "#74e6b9", "#739f5a", "#e88bb0"]),
]


def paint_demo():
    cells = []
    for y, row in enumerate(SPRITE):
        for x, c in enumerate(row):
            idx = -1 if c == "." else int(c, 16)
            fill = "transparent" if idx < 0 else f"var(--p{idx})"
            cells.append(f'<rect class="sprite-cell" x="{x}" y="{y}" width="1.02" height="1.02" data-i="{idx}" style="fill:{fill}"/>')
    pal0 = ";".join(f"--p{i}:{c}" for i, c in enumerate(PALETTES[0][1]))
    sw = "".join(f'<button type="button" id="paint-sw-{i}" data-i="{i}" aria-pressed="{"true" if i == 2 else "false"}" aria-label="Colour {i + 1}" style="background:var(--p{i})"></button>' for i in range(16))
    pals = "".join(f'<button type="button" class="btn" id="paint-pal-{i}" data-pal="{i}" aria-pressed="{"true" if i == 0 else "false"}">{e(nm)}</button>' for i, (nm, _) in enumerate(PALETTES))
    body = (f'<div class="two" id="paint-root" style="padding:16px;{pal0}">'
            f'<div class="stack"><svg id="paint-svg" class="thing" viewBox="0 0 24 14" role="img" aria-label="A boat sprite of 24 by 14 pixels that can be recoloured and painted" style="background:var(--shallow);touch-action:none;border:1px solid var(--rule-2)">{"".join(cells)}</svg>'
            f'<p class="note" id="paint-bytes" style="margin:0">This design is 336 pixels at 4 bits each, plus a 16-colour palette: 200 bytes.</p></div>'
            f'<div class="stack"><div class="stack" style="gap:8px"><span class="px">Swap the palette</span><div class="btn-row">{pals}</div></div>'
            f'<div class="stack" style="gap:8px"><span class="px">Or paint: pick a colour, then draw on the boat</span><div class="swatches" id="paint-swatches">{sw}</div></div>'
            f'<div class="btn-row"><button type="button" class="btn" id="paint-reset">Reset</button></div>'
            f'<dl class="kv"><dt>A 64 × 64 part</dt><dd>2,048 bytes of pixels + 32 of palette</dd><dt>A whole custom boat</dt><dd>smaller than a screenshot thumbnail</dd></dl></div></div>')
    return fig(body, "Indexed paint, working. A palette swap recolours every pixel for free; painting changes the index image. Both are small enough to send to everyone in the lobby.", tag="Try it")


def character():
    fid = "ch"
    segs = [("head", -14, -152, 28, 26, "--t-skin"), ("torso", -17, -124, 34, 36, "--t-yellow"), ("pelvis", -15, -88, 30, 12, "--t-navy"),
            ("uarm_l", -29, -122, 10, 22, "--t-yellow-2"), ("uarm_r", 19, -122, 10, 22, "--t-yellow-2"),
            ("larm_l", -29, -98, 9, 20, "--t-yellow"), ("larm_r", 20, -98, 9, 20, "--t-yellow"),
            ("hand_l", -29, -76, 9, 8, "--t-skin"), ("hand_r", 20, -76, 9, 8, "--t-skin"),
            ("uleg_l", -14, -74, 13, 26, "--t-navy"), ("uleg_r", 1, -74, 13, 26, "--t-navy-2"),
            ("lleg_l", -13, -46, 12, 30, "--t-navy"), ("lleg_r", 1, -46, 12, 30, "--t-navy-2"),
            ("foot_l", -17, -14, 16, 9, "--t-wood-2"), ("foot_r", 1, -14, 16, 9, "--t-wood-2")]
    off = {"head": (0, -18), "torso": (0, 0), "pelvis": (0, 12), "uarm_l": (-20, 0), "uarm_r": (20, 0), "larm_l": (-20, 10), "larm_r": (20, 10),
           "hand_l": (-20, 20), "hand_r": (20, 20), "uleg_l": (-8, 24), "uleg_r": (8, 24), "lleg_l": (-8, 36), "lleg_r": (8, 36),
           "foot_l": (-8, 48), "foot_r": (8, 48)}
    o = [f'<svg class="dg" viewBox="0 0 760 330" role="img" aria-label="A PlayStation-style character assembled, and the same character exploded into its fifteen rigid segments">', defs(fid)]
    o.append('<g class="thing" transform="translate(130,262) scale(1.25)">')
    for nm, x, y, w, h, f in segs:
        o.append(rect(x, y, w, h, f))
    o.append(rect(-9, -142, 6, 6, "--t-black") + rect(3, -142, 6, 6, "--t-black") + rect(-16, -156, 32, 6, "--t-red"))
    o.append("</g>")
    cx, cy = 430, 232
    o.append(f'<g class="thing" transform="translate({cx},{cy}) scale(1.25)">')
    for nm, x, y, w, h, f in segs:
        dx, dy = off[nm]
        o.append(rect(x + dx, y + dy, w, h, f))
    for nm in ("torso", "uarm_l", "uarm_r"):
        _, x, y, w, h, _ = [s for s in segs if s[0] == nm][0]
        dx, dy = off[nm]
        o.append(f'<rect x="{x + dx - 2}" y="{y + dy - 2}" width="{w + 4}" height="{h + 4}" style="fill:none;stroke:var(--accent);stroke-width:2"/>')
    o.append("</g>")
    labels = [("head", "head"), ("torso", "torso"), ("uarm_r", "upper arm ×2"), ("larm_r", "lower arm ×2"), ("hand_r", "hand ×2"), ("pelvis", "pelvis"),
              ("uleg_r", "upper leg ×2"), ("lleg_r", "lower leg ×2"), ("foot_r", "foot ×2")]
    ly = 36
    for nm, lab in labels:
        _, x, y, w, h, _ = [s for s in segs if s[0] == nm][0]
        dx, dy = off[nm]
        px, py = cx + (x + dx + w) * 1.25, cy + (y + dy + h / 2) * 1.25
        o.append(f'<polyline class="ln2" points="{n(px + 2)},{n(py)} 560,{ly - 4} 572,{ly - 4}"/>' + txt(578, ly, lab, ""))
        ly += 30
    o.append(txt(130, 300, "assembled", "tit", "middle") + txt(430, 318, "fifteen rigid segments", "tit", "middle"))
    o.append(txt(300, 44, "a jacket replaces|these three", "tacc", "middle", "font-weight:600") + f'<line class="lnacc" x1="318" y1="64" x2="382" y2="92"/>')
    o.append("</svg>")
    return fig("".join(o), "No skin, no deformation: one rigid piece per bone, as on the original hardware. Clothing is a different piece in the same place.", scroll=True, minw=640, pad=True)


def houseboat():
    o = ['<svg class="dg" viewBox="0 0 800 290" role="img" aria-label="Cutaway of a houseboat showing its room modules: cabin, workshop, tank room, trophy wall, galley, storage and a sun deck on the roof">']
    o.append('<rect x="0" y="212" width="800" height="34" class="fsea"/>')
    o.append('<g class="thing">')
    o.append(poly([(50, 196), (740, 196), (730, 222), (60, 222)], "--t-metal") + rect(50, 190, 690, 7, "--t-wood-2"))
    rooms = [(80, 190, "--t-white"), (190, 300, "--t-white-2"), (300, 430, "--t-white"), (430, 540, "--t-white-2"), (540, 640, "--t-white")]
    for a, b, f in rooms:
        o.append(rect(a, 116, b - a, 74, f) + rect(b - 3, 116, 3, 74, "--t-white-3"))
    o.append(rect(72, 106, 578, 10, "--t-red") + rect(72, 112, 578, 4, "--t-red-2"))
    # cabin: bed
    o.append(rect(92, 168, 70, 12, "--t-teal") + rect(92, 160, 18, 9, "--t-white-3") + rect(90, 180, 76, 5, "--t-wood"))
    # workshop: bench and paint
    o.append(rect(204, 164, 80, 6, "--t-wood") + rect(208, 170, 6, 20, "--t-wood-2") + rect(274, 170, 6, 20, "--t-wood-2") + rect(222, 152, 10, 12, "--t-pink") + rect(238, 154, 10, 10, "--t-yellow") + rect(254, 150, 12, 14, "--t-teal"))
    # tank room
    o.append(rect(314, 132, 102, 50, "--t-teal") + rect(314, 132, 102, 6, "--t-teal-2"))
    o.append(poly([(330, 158), (346, 150), (360, 158), (346, 166)], "--t-yellow") + poly([(360, 158), (370, 150), (370, 166)], "--t-yellow-2"))
    o.append(poly([(378, 170), (392, 164), (402, 170), (392, 176)], "--t-pink") + poly([(402, 170), (410, 164), (410, 176)], "--t-red-2"))
    # trophy wall
    for k in range(3):
        o.append(rect(444 + k * 30, 134 + (k % 2) * 22, 24, 14, "--t-wood") + poly([(448 + k * 30, 141 + (k % 2) * 22), (458 + k * 30, 136 + (k % 2) * 22), (466 + k * 30, 141 + (k % 2) * 22), (458 + k * 30, 146 + (k % 2) * 22)], "--t-green"))
    # galley
    o.append(rect(554, 160, 44, 30, "--t-metal") + rect(560, 150, 16, 10, "--t-black") + rect(604, 138, 22, 52, "--t-white-3"))
    # storage on the aft deck
    o.append(rect(660, 166, 26, 24, "--t-wood") + rect(690, 174, 22, 16, "--t-wood-2") + rect(664, 148, 20, 18, "--t-wood-2"))
    # sun deck
    o.append(rect(90, 84, 3, 22, "--t-metal") + rect(630, 84, 3, 22, "--t-metal") + rect(90, 84, 543, 3, "--t-metal"))
    o.append(poly([(430, 106), (470, 106), (486, 90), (478, 86), (464, 100), (430, 100)], "--t-yellow") + person(520, 106, 0.6, coat="--t-pink", coat2="--t-red-2", hat="--t-yellow"))
    o.append(rect(150, 70, 10, 36, "--t-metal-2"))
    o.append("</g>")
    for cx, lab in [(135, "Cabin|spawn point"), (245, "Workshop|bench, paint booth"), (365, "Tank room|live catches"), (485, "Trophy wall"), (590, "Galley"), (690, "Storage")]:
        o.append(txt(cx, 262, lab, "", "middle"))
    o.append(txt(360, 62, "Sun deck", "", "middle"))
    o.append("</svg>")
    return fig("".join(o), "Your home is a boat built with the boat system. Rooms are modules on its deck, and it is saved with your character.", scroll=True, minw=680, pad=True)


# ------------------------------------------------------------- architecture
def core_shell():
    fid = "cs"
    o = [f'<svg class="dg" viewBox="0 0 880 352" role="img" aria-label="Architecture: a core library with no engine dependency, used by a server shell and a client shell, with command-line tools alongside">', defs(fid)]
    o.append(box(40, 16, 800, 112, "bxacc") + txt(440, 42, "CORE", "tpx tacc", "middle", "font-size:15px"))
    o.append(txt(440, 62, "a plain library: no engine, runs anywhere, fully tested", "t2", "middle"))
    o.append(txt(440, 88, "world generation · wave model · buoyancy maths · ecology · weather · chaos director", "", "middle"))
    o.append(txt(440, 108, "items and stats · fishing rules · economy · saves · designs · data schemas · bots", "", "middle"))
    o.append('<rect x="28" y="168" width="824" height="116" class="ln2 dash"/>')
    o.append(tbox(48, 184, 380, 84, "SERVER SHELL", "physics · replication|Steam sockets · world file", "bx", "tpx"))
    o.append(tbox(452, 184, 380, 84, "CLIENT SHELL", "rendering · input · audio · UI|prediction · Steam · voice", "bx", "tpx"))
    o.append(arrow(238, 184, 238, 130, fid) + arrow(642, 184, 642, 130, fid) + txt(246, 160, "uses", "t2") + txt(650, 160, "uses", "t2"))
    o.append(txt(440, 300, "one process when a player hosts; two when the server is dedicated", "t2", "middle"))
    o.append(tbox(40, 314, 800, 30, "TOOLS   world generator · asset conformer · bot runner · screenshot harness", cls="bx2"))
    o.append("</svg>")
    return fig("".join(o), "The core is most of the game's logic and never references the engine, so an agent can test it from any terminal and it survives a change of engine.", scroll=True, minw=720, pad=True)


def two_bands():
    def swell(x):
        return 15 * math.sin(x / 70) + 8 * math.sin(x / 41 + 1.3) + 5 * math.sin(x / 113 + 0.4)

    def chop(x):
        return 2.4 * math.sin(x / 6.5) + 1.7 * math.sin(x / 4.1 + 0.7) + 1.2 * math.sin(x / 9.3 + 2)

    def path(f, y0, x0=60, x1=600, step=3):
        return "M" + " L".join(f"{x},{n(y0 - f(x))}" for x in range(x0, x1 + 1, step))

    def boat(x, f, y0):
        y = y0 - f(x)
        slope = (f(x + 14) - f(x - 14)) / 28.0
        ang = -math.degrees(math.atan(slope))
        return (f'<g class="thing" transform="translate({x},{n(y)}) rotate({n(ang)})"><polygon points="-24,-9 24,-9 19,3 -19,3" style="fill:var(--t-white)"/>'
                f'<rect x="-24" y="-11" width="48" height="3" style="fill:var(--t-navy)"/><rect x="2" y="-21" width="13" height="10" style="fill:var(--t-white-2)"/></g>')

    o = ['<svg class="dg" viewBox="0 0 900 340" role="img" aria-label="The sea is the sum of two bands: a swell computed identically by server and clients, which moves boats, and a fine chop drawn only by clients, which does not">']
    rows = [(78, swell, "Swell", "about 24 long waves from one shared formula", "computed by the server and|every client, on the CPU", "moves boats: yes"),
            (178, chop, "Chop", "ripples and crests shorter than a skiff", "drawn by the ocean renderer,|on the GPU, clients only", "moves boats: no"),
            (282, lambda x: swell(x) + chop(x), "What you see", "the two added together", "the same sea the server|is floating boats on,", "to within centimetres")]
    for y0, f, a, b, c, d in rows:
        o.append(f'<path d="{path(f, y0)} L600,{y0 + 36} L60,{y0 + 36}Z" class="fsea"/>')
        o.append(f'<path d="{path(f, y0)}" style="fill:none;stroke:var(--series-1);stroke-width:2"/>')
        o.append(txt(60, y0 - 40, a, "", "start", "font-weight:600") + txt(60 + len(a) * 8.4 + 10, y0 - 40, b, "t2"))
        o.append(txt(624, y0 - 14, c, "t2") + txt(624, y0 + 22, d, "", "start", "font-weight:600"))
    o.append(boat(330, swell, 78) + boat(330, lambda x: swell(x) + chop(x), 282))
    o.append(txt(30, 140, "+", "tpx", "middle", "font-size:22px") + txt(30, 244, "=", "tpx", "middle", "font-size:22px"))
    o.append("</svg>")
    return fig("".join(o), "A dedicated server has no graphics card, so it cannot ask the renderer how high the sea is. It computes the swell itself, and every client draws that same swell.", scroll=True, minw=720, pad=True)


def boat_forces():
    fid = "bf"
    o = [f'<svg class="dg" viewBox="0 0 800 300" role="img" aria-label="Forces on a boat: buoyancy at probe points along the hull, thrust at the propeller, drag, rudder and keel forces, and a flooded compartment adding weight">', defs(fid)]
    wave = "M0,168 " + " ".join(f"L{x},{n(168 - 7 * math.sin(x / 38.0))}" for x in range(0, 801, 8))
    o.append(f'<path d="{wave} L800,300 L0,300Z" class="fsea"/>')
    o.append('<polygon points="180,112 600,112 578,190 232,190" class="bx"/>')
    o.append('<polygon points="462,150 589,150 578,190 462,190" class="fsea2"/>')
    o.append('<line class="ln dash" x1="322" y1="112" x2="322" y2="190"/><line class="ln dash" x1="462" y1="112" x2="462" y2="190"/>')
    o.append('<rect x="330" y="66" width="110" height="46" class="bx"/><rect x="600" y="150" width="14" height="46" class="bx2"/>')
    for i, ln in enumerate([16, 22, 28, 30, 28, 24, 20, 26, 30, 28]):
        x = 252 + i * 34
        o.append(f'<circle cx="{x}" cy="190" r="4.5" class="facc"/>' + arrow(x, 240, x, 240 - ln, fid, "lnacc", acc=True))
    o.append(arrow(660, 180, 618, 180, fid) + txt(668, 184, "thrust at the propeller", ""))
    o.append(arrow(120, 150, 172, 150, fid) + txt(112, 154, "drag", "", "end"))
    o.append(f'<path class="ln" d="M632,214 q22,12 4,30" marker-end="url(#{fid}-a)"/>' + txt(648, 250, "rudder and keel", ""))
    o.append(txt(404, 268, "buoyancy at 12 to 32 probe points, from how deep each sits below the swell", "tacc", "middle", "font-weight:600"))
    o.append(txt(640, 84, "flooded: water adds|weight where it sits", "t2") + '<line class="ln2" x1="636" y1="92" x2="540" y2="160"/>')
    o.append(txt(252, 136, "compartments", "t2", "middle") + txt(385, 94, "one rigid body", "t2", "middle"))
    o.append("</svg>")
    return fig("".join(o), "The physics engine moves one rigid body per boat. The core supplies every force on it, which is what lets the forces be tested without graphics.", scroll=True, minw=660, pad=True)


def deck_space():
    fid = "ds"
    o = [f'<svg class="dg" viewBox="0 0 900 330" role="img" aria-label="Deck space. In the world the boat rolls and the crew tilt with it. In deck space the same crew stand on a motionless copy of the deck, and gravity is rotated instead.">', defs(fid)]
    hull = '<polygon points="-112,-16 112,-16 96,20 -96,20" class="bx"/><rect x="18" y="-46" width="52" height="30" class="bx"/>'
    # world
    o.append(txt(200, 28, "In the world", "tit", "middle", "font-size:17px") + txt(200, 46, "the boat rolls; nothing is steady", "t2", "middle"))
    wave = "M20,206 " + " ".join(f"L{x},{n(206 - 16 * math.sin((x - 20) / 58.0))}" for x in range(20, 381, 6))
    o.append(f'<path d="{wave} L380,266 L20,266Z" class="fsea"/>')
    o.append(f'<g transform="translate(200,186) rotate(-17)">{hull}<g class="thing">{person(-40, -16, 1.0)}</g></g>')
    o.append(arrow(120, 60, 120, 104, fid) + txt(128, 86, "gravity", "t2"))
    # deck space
    o.append(txt(690, 28, "In deck space", "tit", "middle", "font-size:17px") + txt(690, 46, "a motionless copy of the deck", "t2", "middle"))
    o.append('<rect x="540" y="96" width="300" height="150" class="ln2 dash"/>')
    o.append(f'<g transform="translate(690,196)">{hull}<g class="thing">{person(-40, -16, 1.0)}</g></g>')
    ax, ay = 590, 64
    o.append(arrow(ax, ay, ax + 44 * math.sin(math.radians(17)), ay + 44 * math.cos(math.radians(17)), fid, "lnacc", acc=True) + txt(ax + 22, ay + 6, "gravity is rotated, so people slide", "tacc"))
    o.append(f'<path class="ln" d="M400,150 H520" marker-end="url(#{fid}-a)"/>' + txt(460, 136, "same position,", "t2", "middle") + txt(460, 172, "stored relative", "t2", "middle") + txt(460, 187, "to the deck", "t2", "middle"))
    o.append(txt(450, 296, "Boarding, stepping onto a dock and going overboard convert position and velocity between the two.", "", "middle"))
    o.append(txt(450, 314, "Your client proposes the change; the server accepts it if it is plausible.", "t2", "middle"))
    o.append("</svg>")
    return fig("".join(o), "A position relative to the deck does not depend on where the deck is. The boat can lag or be corrected and nobody on it moves relative to it.", scroll=True, minw=720, pad=True)


def art_rule():
    o = ['<svg class="dg" viewBox="0 0 900 340" role="img" aria-label="The art rule in two panels. Elements such as water and sky are drawn smooth and modern. Things such as boats and people are drawn as chunky low-polygon models.">']
    o.append('<defs><linearGradient id="ar-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sky-top)"/><stop offset="1" style="stop-color:var(--sky-low)"/></linearGradient>'
             '<linearGradient id="ar-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--sea-top)"/><stop offset="1" style="stop-color:var(--sea-bottom)"/></linearGradient></defs>')
    o.append('<rect x="20" y="20" width="410" height="250" fill="url(#ar-sky)"/><circle cx="300" cy="118" r="18" style="fill:var(--sun)"/>')
    o.append('<path d="M20,160 C80,96 130,150 170,128 S250,84 300,140 S390,110 430,150 V170 H20Z" style="fill:var(--ridge-2)"/><path d="M20,170 C70,120 110,170 150,160 V172 H20Z" style="fill:var(--ridge-4)"/>')
    o.append('<rect x="20" y="168" width="410" height="102" fill="url(#ar-sea)"/>')
    for x, y, w in [(250, 186, 90), (280, 198, 60), (220, 214, 110), (300, 232, 70), (120, 240, 50)]:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="2" rx="1" style="fill:var(--sea-glint)" opacity=".5"/>')
    o.append('<rect x="32" y="32" width="196" height="28" class="fsurf"/>' + txt(42, 51, "ELEMENTS ARE HD", "tpx", "start", "font-size:14px"))
    o.append(txt(225, 292, "water · sky · cloud · fog · rain · snow", "", "middle") + txt(225, 310, "ice · light · terrain · rock", "", "middle"))
    # things
    o.append('<rect x="470" y="20" width="410" height="250" class="bx2"/>')
    o.append('<g class="thing" transform="translate(560,150)">' + poly([(0, 30), (200, 30), (188, 62), (30, 62)], "--t-white") + poly([(0, 30), (40, 30), (30, 62)], "--t-white-2")
             + poly([(24, 54), (191, 54), (188, 62), (30, 62)], "--t-red") + rect(-4, 25, 208, 6, "--t-navy") + rect(110, -4, 50, 30, "--t-white-2") + rect(118, 2, 24, 12, "--t-teal")
             + person(50, 25, 0.9) + person(86, 25, 0.9, coat="--t-teal", coat2="--t-teal-2", hat="--t-yellow", arms="up") + "</g>")
    o.append('<rect x="482" y="32" width="186" height="28" class="fsurf"/>' + txt(492, 51, "THINGS ARE PS1", "tpx", "start", "font-size:14px"))
    o.append(txt(675, 292, "people · fish · birds · boats", "", "middle") + txt(675, 310, "buildings · trees · props", "", "middle"))
    # vertex snap inset
    gx, gy = 772, 44
    dots = "".join(f'<rect x="{gx + i * 16 - 1}" y="{gy + j * 16 - 1}" width="2" height="2" class="fmuted"/>' for i in range(6) for j in range(5))
    o.append(dots + f'<polygon points="{gx + 9},{gy + 58} {gx + 41},{gy + 5} {gx + 73},{gy + 50}" class="ln2 dash"/>'
             f'<polygon points="{gx + 16},{gy + 64} {gx + 48},{gy + 0} {gx + 80},{gy + 48}" class="lnacc"/>')
    o.append(txt(gx + 40, gy + 84, "vertices snap to a grid", "t2", "middle"))
    for i, c in enumerate(["--t-white", "--t-white-2", "--t-red", "--t-red-2", "--t-yellow", "--t-yellow-2", "--t-skin", "--t-skin-2", "--t-navy", "--t-navy-2", "--t-wood", "--t-wood-2", "--t-metal", "--t-teal", "--t-green", "--t-pink"]):
        o.append(f'<rect x="{494 + i * 14}" y="238" width="13" height="13" style="fill:var({c})"/>')
    o.append(txt(724, 249, "16 colours per texture", "t2"))
    o.append("</svg>")
    return fig("".join(o), "The art rule. Whether it reads as a style or as mismatched assets cannot be settled on paper, so one approved frame is an exit test of the first milestone.", scroll=True, minw=720)


def layers():
    a = [("1", "Unit and property tests"), ("2", "Simulation scenarios"), ("3", "World checks"), ("4", "Data checks")]
    b = [("5", "Engine tests"), ("6", "Pictures"), ("7", "Soak and performance")]

    def col(title, sub, items):
        chips = "".join(f'<li class="chip"><b>{k}</b> {e(v)}</li>' for k, v in items)
        return f'<div class="card"><span class="px">{title}</span><p>{sub}</p><ul class="chips">{chips}</ul></div>'
    return ('<div class="two">' + col("Runs anywhere", "No engine, no graphics card. Agents can run these in any cloud session, on every change.", a)
            + col("Runs on your PC", "Needs the engine and a graphics card. Agents run these overnight and leave a report.", b) + "</div>")


def lanes():
    def loop(steps):
        return '<ul class="chips">' + "".join(f'<li class="chip alt">{e(s)}</li>' for s in steps) + "</ul>"
    cards = ('<div class="two">'
             f'<div class="card"><span class="px">Lane A · the core</span><p class="card-title">Runs anywhere, any time, unattended</p>'
             f'<p>World generation, ecology, weather, chaos director, items, fishing rules, saves, data, tools, docs.</p>{loop(["edit", "build", "tests", "images and metrics"])}<p><strong>Seconds to minutes</strong> per loop.</p></div>'
             f'<div class="card"><span class="px">Lane B · the shell</span><p class="card-title">Runs on your PC, whenever it is on</p>'
             f'<p>Rendering, physics, netcode, UI, audio, Steam.</p>{loop(["edit", "compile", "engine tests", "screenshots and captures"])}<p><strong>Minutes</strong> per loop.</p></div></div>')
    w, lw = 780, 150

    def X(hh):
        return lw + hh / 24 * (w - lw - 20)
    o = [f'<svg class="viz" viewBox="0 0 {w} 150" role="img" aria-label="An example weekday: lane A can run around the clock; lane B runs in the evening with you and overnight without you">']
    o.append('<text class="v-title" x="0" y="14">An example weekday</text>')
    for hh in range(0, 25, 6):
        o.append(f'<line class="grid" x1="{n(X(hh))}" x2="{n(X(hh))}" y1="28" y2="118"/><text x="{n(X(hh))}" y="134" text-anchor="middle">{hh:02d}:00</text>')
    rows = [("Lane A, anywhere", [(0, 24, "bar")]), ("Lane B, your PC", [(0, 7, "seq"), (19, 23, "bar"), (23, 24, "seq")]), ("You", [(19, 21, "bar")])]
    for i, (name, bars) in enumerate(rows):
        y = 34 + i * 28
        o.append(f'<text x="{lw - 10}" y="{y + 13}" text-anchor="end" style="fill:var(--ink)">{name}</text>')
        for a, b, kind in bars:
            fill = "var(--series-1)" if kind == "bar" else "var(--seq-2)"
            o.append(f'<rect x="{n(X(a) + 1)}" y="{y}" width="{n(X(b) - X(a) - 2)}" height="16" rx="3" fill="{fill}"/>')
    o.append("</svg>")
    legend = '<ul class="legend"><li><span class="sw" style="background:var(--series-1)"></span>working</li><li><span class="sw" style="background:var(--seq-2)"></span>working unattended, overnight</li></ul>'
    return cards + fig("".join(o) + f'<div style="padding:0 0 4px">{legend}</div>', "Queue lane B before bed and read its report at breakfast. Lane A never depends on your PC being on.", scroll=True, minw=600, pad=True)
