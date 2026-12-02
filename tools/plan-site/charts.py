"""Static SVG charts. Marks carry data-tip="value|label" for the shared tooltip."""
import math
import html
import numpy as np

e = html.escape


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def tip(value, label):
    return f'tabindex="0" data-tip="{e(str(value))}|{e(str(label))}"'


def svg(w, h, body, label):
    return f'<svg class="viz" viewBox="0 0 {n(w)} {n(h)}" role="img" aria-label="{e(label)}">{body}</svg>'


def col_path(x, y0, bw, bh, r=4):
    r = min(r, bh, bw / 2)
    y = y0 - bh
    return f"M{n(x)},{n(y0)}V{n(y + r)}Q{n(x)},{n(y)} {n(x + r)},{n(y)}H{n(x + bw - r)}Q{n(x + bw)},{n(y)} {n(x + bw)},{n(y + r)}V{n(y0)}Z"


def bar_path(x0, y, bl, bh, r=4):
    r = min(r, bl, bh / 2)
    x1 = x0 + bl
    return f"M{n(x0)},{n(y)}H{n(x1 - r)}Q{n(x1)},{n(y)} {n(x1)},{n(y + r)}V{n(y + bh - r)}Q{n(x1)},{n(y + bh)} {n(x1 - r)},{n(y + bh)}H{n(x0)}Z"


def columns(cats, vals, title, ymax, ticks, fmt=lambda v: f"{v:g}", labels="all", sub=None, w=420, h=230,
            tip_fmt=None, note=None, tick_fmt=None, value_text=None, names=None):
    tick_fmt = tick_fmt or fmt
    tip_fmt = tip_fmt or fmt
    ml, mr, mt = 44, 10, 34
    mb = 30 + (14 if sub else 0) + (16 if note else 0)
    pw, ph = w - ml - mr, h - mt - mb
    y0 = mt + ph
    o = [f'<text class="v-title" x="0" y="14">{e(title)}</text>']
    for t in ticks:
        y = y0 - t / ymax * ph
        cls = "axis" if t == 0 else "grid"
        o.append(f'<line class="{cls}" x1="{ml}" x2="{w - mr}" y1="{n(y)}" y2="{n(y)}"/>')
        o.append(f'<text x="{ml - 7}" y="{n(y + 4)}" text-anchor="end">{e(tick_fmt(t))}</text>')
    band = pw / len(cats)
    bw = min(24, band * 0.6)
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = ml + i * band + (band - bw) / 2
        cx = x + bw / 2
        bh = (v or 0) / ymax * ph
        vt = value_text[i] if value_text else fmt(v)
        o.append(f'<g {tip(tip_fmt(v) if not value_text else vt, names[i] if names else (c if not sub else f"{c} ({sub[i]})"))}>')
        o.append(f'<rect class="hit" x="{n(ml + i * band)}" y="{mt}" width="{n(band)}" height="{n(ph)}"/>')
        if bh > 0.5:
            o.append(f'<path class="bar" d="{col_path(x, y0, bw, bh)}"/>')
        o.append("</g>")
        show = labels == "all" or (isinstance(labels, (list, tuple)) and i in labels)
        if show:
            o.append(f'<text class="v-val" x="{n(cx)}" y="{n(y0 - bh - 6)}" text-anchor="middle">{e(vt)}</text>')
        o.append(f'<text x="{n(cx)}" y="{n(y0 + 16)}" text-anchor="middle">{e(str(c))}</text>')
        if sub:
            o.append(f'<text x="{n(cx)}" y="{n(y0 + 30)}" text-anchor="middle" style="font-size:10.5px">{e(sub[i])}</text>')
    if note:
        o.append(f'<text x="{ml}" y="{h - 4}" style="font-size:11px">{e(note)}</text>')
    return svg(w, h, "".join(o), title)


def hbars(rows, title, xmax, ticks, fmt=lambda v: f"{v:g}", w=600, rowh=28, label_w=170, de=(), tick_fmt=None, note=None, mr=56):
    tick_fmt = tick_fmt or fmt
    mt, mb = 34, 26 + (16 if note else 0)
    pw = w - label_w - mr
    h = mt + rowh * len(rows) + mb
    y_ax = mt + rowh * len(rows)
    o = [f'<text class="v-title" x="0" y="14">{e(title)}</text>']
    for t in ticks:
        x = label_w + t / xmax * pw
        cls = "axis" if t == 0 else "grid"
        o.append(f'<line class="{cls}" x1="{n(x)}" x2="{n(x)}" y1="{mt - 4}" y2="{y_ax}"/>')
        o.append(f'<text x="{n(x)}" y="{y_ax + 16}" text-anchor="middle">{e(tick_fmt(t))}</text>')
    bh = min(16, rowh - 10)
    for i, (name, v) in enumerate(rows):
        y = mt + i * rowh + (rowh - bh) / 2
        bl = v / xmax * pw
        cls = "bar-de" if i in de else "bar"
        o.append(f'<text x="{label_w - 10}" y="{n(y + bh / 2 + 4)}" text-anchor="end" style="fill:var(--ink)">{e(name)}</text>')
        o.append(f'<g {tip(fmt(v), name)}><rect class="hit" x="{label_w}" y="{n(mt + i * rowh)}" width="{pw}" height="{rowh}"/>'
                 f'<path class="{cls}" d="{bar_path(label_w, y, bl, bh)}"/></g>')
        o.append(f'<text class="v-val" x="{n(label_w + bl + 7)}" y="{n(y + bh / 2 + 4)}">{e(fmt(v))}</text>')
    if note:
        o.append(f'<text x="{label_w}" y="{h - 4}" style="font-size:11px">{e(note)}</text>')
    return svg(w, h, "".join(o), title)


def ranges_log(rows, title, xmin, xmax, ticks, fmt, w=640, rowh=30, label_w=190, note=None):
    mt, mb, mr = 34, 26 + (16 if note else 0), 110
    pw = w - label_w - mr
    h = mt + rowh * len(rows) + mb
    y_ax = mt + rowh * len(rows)
    lx0, lx1 = math.log(xmin), math.log(xmax)

    def X(v):
        return label_w + (math.log(v) - lx0) / (lx1 - lx0) * pw

    o = [f'<text class="v-title" x="0" y="14">{e(title)}</text>']
    for t, lab in ticks:
        x = X(t)
        o.append(f'<line class="grid" x1="{n(x)}" x2="{n(x)}" y1="{mt - 4}" y2="{y_ax}"/>')
        o.append(f'<text x="{n(x)}" y="{y_ax + 16}" text-anchor="middle">{e(lab)}</text>')
    o.append(f'<line class="axis" x1="{label_w}" x2="{label_w + pw}" y1="{y_ax}" y2="{y_ax}"/>')
    for i, (name, lo, hi) in enumerate(rows):
        cy = mt + i * rowh + rowh / 2
        txt = fmt(lo) if lo == hi else f"{fmt(lo)} to {fmt(hi)}"
        o.append(f'<text x="{label_w - 10}" y="{n(cy + 4)}" text-anchor="end" style="fill:var(--ink)">{e(name)}</text>')
        o.append(f'<g {tip(txt, name)}><rect class="hit" x="{label_w}" y="{n(cy - rowh / 2)}" width="{pw}" height="{rowh}"/>')
        if lo == hi:
            o.append(f'<circle class="dot" cx="{n(X(lo))}" cy="{n(cy)}" r="5.5"/>')
        else:
            o.append(f'<rect class="bar" x="{n(X(lo))}" y="{n(cy - 4)}" width="{n(X(hi) - X(lo))}" height="8" rx="4"/>')
        o.append("</g>")
        o.append(f'<text class="v-val" x="{n(X(hi) + 10)}" y="{n(cy + 4)}">{e(txt)}</text>')
    if note:
        o.append(f'<text x="{label_w}" y="{h - 4}" style="font-size:11px">{e(note)}</text>')
    return svg(w, h, "".join(o), title)


def dots_log(items, title, xmin, xmax, ticks, w=680, note=None):
    """items: (label, value, hi_or_None, level, text). level >0 above the axis, <0 below."""
    ml, mr = 24, 24
    up = max([it[3] for it in items if it[3] > 0] + [1])
    dn = max([-it[3] for it in items if it[3] < 0] + [0])
    mt = 30 + up * 34
    y_ax = mt
    h = y_ax + 26 + dn * 34 + (18 if note else 4)
    pw = w - ml - mr
    lx0, lx1 = math.log(xmin), math.log(xmax)

    def X(v):
        return ml + (math.log(v) - lx0) / (lx1 - lx0) * pw

    o = [f'<text class="v-title" x="0" y="14">{e(title)}</text>',
         f'<line class="axis" x1="{ml}" x2="{w - mr}" y1="{y_ax}" y2="{y_ax}"/>']
    for t, lab in ticks:
        x = X(t)
        o.append(f'<line class="axis" x1="{n(x)}" x2="{n(x)}" y1="{y_ax}" y2="{y_ax + 5}"/>')
        o.append(f'<text x="{n(x)}" y="{y_ax + 18}" text-anchor="middle">{e(lab)}</text>')
    for label, v, hi, level, text in items:
        x = X(v)
        if level > 0:
            ly = y_ax - 14 - (level - 1) * 34
            o.append(f'<line class="grid" x1="{n(x)}" x2="{n(x)}" y1="{y_ax - 7}" y2="{n(ly + 6)}"/>')
            ty1, ty2 = ly - 14, ly
        else:
            ly = y_ax + 40 + (-level - 1) * 34
            o.append(f'<line class="grid" x1="{n(x)}" x2="{n(x)}" y1="{y_ax + 22}" y2="{n(ly - 12)}"/>')
            ty1, ty2 = ly, ly + 14
        anchor = "start" if x < w * 0.7 else "end"
        tx = x - 4 if anchor == "start" else x + 4
        o.append(f'<text class="v-val" x="{n(tx)}" y="{n(ty1)}" text-anchor="{anchor}">{e(text)}</text>')
        o.append(f'<text x="{n(tx)}" y="{n(ty2)}" text-anchor="{anchor}">{e(label)}</text>')
        o.append(f'<g {tip(text, label)}><circle class="hit" cx="{n(x)}" cy="{y_ax}" r="14"/>')
        if hi:
            o.append(f'<rect class="bar" x="{n(x)}" y="{y_ax - 4}" width="{n(X(hi) - x)}" height="8" rx="4"/>')
        else:
            o.append(f'<circle class="dot" cx="{n(x)}" cy="{y_ax}" r="6"/>')
        o.append("</g>")
    if note:
        o.append(f'<text x="{ml}" y="{h - 4}" style="font-size:11px">{e(note)}</text>')
    return svg(w, h, "".join(o), title)


def dumbbell(rows, title, xmax, ticks, fmt, w=680, rowh=30, label_w=250):
    mt, mb, mr = 34, 28, 120
    pw = w - label_w - mr
    h = mt + rowh * len(rows) + mb
    y_ax = mt + rowh * len(rows)

    def X(v):
        return label_w + v / xmax * pw

    o = [f'<text class="v-title" x="0" y="14">{e(title)}</text>']
    for t in ticks:
        x = X(t)
        cls = "axis" if t == 0 else "grid"
        o.append(f'<line class="{cls}" x1="{n(x)}" x2="{n(x)}" y1="{mt - 4}" y2="{y_ax}"/>')
        o.append(f'<text x="{n(x)}" y="{y_ax + 16}" text-anchor="middle">{e(fmt(t))}</text>')
    for i, (name, lo, hi) in enumerate(rows):
        cy = mt + i * rowh + rowh / 2
        txt = fmt(lo) if lo == hi else f"{fmt(lo)} to {fmt(hi)}"
        o.append(f'<text x="{label_w - 12}" y="{n(cy + 4)}" text-anchor="end" style="fill:var(--ink)">{e(name)}</text>')
        o.append(f'<g {tip(txt, name + ": lean to full")}><rect class="hit" x="{label_w}" y="{n(cy - rowh / 2)}" width="{pw}" height="{rowh}"/>')
        if hi > lo:
            o.append(f'<line class="link" x1="{n(X(lo))}" x2="{n(X(hi))}" y1="{n(cy)}" y2="{n(cy)}"/>')
        o.append(f'<circle class="dot-light" cx="{n(X(lo))}" cy="{n(cy)}" r="5.5"/>')
        o.append(f'<circle class="dot" cx="{n(X(hi))}" cy="{n(cy)}" r="5.5"/></g>')
        o.append(f'<text class="v-val" x="{n(X(hi) + 12)}" y="{n(cy + 4)}">{e(txt)}</text>')
    return svg(w, h, "".join(o), title)


def scatter(points, title, xlabel, ylabel, w=520, h=400):
    ml, mr, mt, mb = 56, 26, 34, 48
    pw, ph = w - ml - mr, h - mt - mb

    def X(v):
        return ml + v / 5 * pw

    def Y(v):
        return mt + ph - v / 5 * ph

    o = [f'<text class="v-title" x="0" y="14">{e(title)}</text>']
    for t in range(0, 6):
        cls = "axis" if t == 0 else "grid"
        o.append(f'<line class="{cls}" x1="{n(X(t))}" x2="{n(X(t))}" y1="{mt}" y2="{mt + ph}"/>')
        o.append(f'<line class="{cls}" x1="{ml}" x2="{ml + pw}" y1="{n(Y(t))}" y2="{n(Y(t))}"/>')
        o.append(f'<text x="{n(X(t))}" y="{mt + ph + 16}" text-anchor="middle">{t}</text>')
        o.append(f'<text x="{ml - 8}" y="{n(Y(t) + 4)}" text-anchor="end">{t}</text>')
    o.append(f'<text x="{ml + pw / 2}" y="{h - 8}" text-anchor="middle">{e(xlabel)}</text>')
    o.append(f'<text transform="translate(14,{mt + ph / 2}) rotate(-90)" text-anchor="middle">{e(ylabel)}</text>')
    for name, x, y, anchor, dx, dy in points:
        o.append(f'<g {tip(f"knows it {x} of 5, runs without you {y} of 5", name)}><circle class="hit" cx="{n(X(x))}" cy="{n(Y(y))}" r="15"/>'
                 f'<circle class="dot" cx="{n(X(x))}" cy="{n(Y(y))}" r="7"/></g>')
        o.append(f'<text class="v-val" x="{n(X(x) + dx)}" y="{n(Y(y) + dy)}" text-anchor="{anchor}" style="font-size:13px">{e(name)}</text>')
    return svg(w, h, "".join(o), title)


def gantt():
    w, label_w, mr, mt, rowh = 860, 150, 30, 58, 34
    rows = [("M0", "Prove it", 0, 1.5, None, "60 h"), ("M1", "First cast", 1.5, 4, None, "110 h"), ("M2", "Crew", 4, 8, None, "170 h"),
            ("M3", "Public playtest", 8, 12, None, "170 h"), ("M4", "Early Access", 12, 18, 24, ""), ("M5", "Toward 1.0", 24, 26.2, None, "")]
    pw = w - label_w - mr
    months = 26.5
    h = mt + rowh * len(rows) + 40

    def X(m):
        return label_w + m / months * pw

    y_ax = mt + rowh * len(rows)
    o = ['<text class="v-title" x="0" y="14">Milestones on the recommended baseline, in months from the start</text>']
    for m in range(0, 25, 3):
        cls = "axis" if m == 0 else "grid"
        o.append(f'<line class="{cls}" x1="{n(X(m))}" x2="{n(X(m))}" y1="{mt - 6}" y2="{y_ax}"/>')
        o.append(f'<text x="{n(X(m))}" y="{y_ax + 16}" text-anchor="middle">{m}</text>')
    o.append(f'<text x="{n(X(12))}" y="{y_ax + 32}" text-anchor="middle">months</text>')
    # month-12 marker and the Early Access window
    o.append(f'<rect x="{n(X(18))}" y="{mt - 22}" width="{n(X(24) - X(18))}" height="{y_ax - mt + 22}" fill="var(--seq-1)" opacity=".45"/>')
    o.append(f'<text class="v-val" x="{n((X(18) + X(24)) / 2)}" y="{mt - 28}" text-anchor="middle">Early Access, estimated</text>')
    o.append(f'<line x1="{n(X(12))}" x2="{n(X(12))}" y1="{mt - 22}" y2="{y_ax}" stroke="var(--accent)" stroke-width="1.5"/>')
    o.append(f'<text class="v-val" x="{n(X(12) - 6)}" y="{mt - 28}" text-anchor="end">Month 12: public playtest opens</text>')
    for i, (code, name, a, b, est, hours) in enumerate(rows):
        y = mt + i * rowh + 8
        bh = 18
        o.append(f'<text x="{label_w - 12}" y="{n(y + 13)}" text-anchor="end" style="fill:var(--ink)"><tspan style="font-weight:600">{code}</tspan> {e(name)}</text>')
        tiptxt = f"months {a:g} to {b:g}" + (f", possibly to {est}" if est else "") + (f"; about {hours} of your time" if hours else "")
        o.append(f'<g {tip(tiptxt, code + " " + name)}><rect class="hit" x="{label_w}" y="{n(mt + i * rowh)}" width="{pw}" height="{rowh}"/>')
        if est:
            o.append(f'<path d="{bar_path(X(a), y, X(est) - X(a), bh)}" fill="var(--seq-2)"/>')
            o.append(f'<rect class="bar" x="{n(X(a))}" y="{n(y)}" width="{n(X(b) - X(a))}" height="{bh}"/>')
        elif code == "M5":
            o.append(f'<path d="M{n(X(a))},{n(y)}H{n(X(b) - 8)}L{n(X(b))},{n(y + bh / 2)}L{n(X(b) - 8)},{n(y + bh)}H{n(X(a))}Z" fill="var(--seq-2)"/>')
        else:
            o.append(f'<path class="bar" d="{bar_path(X(a), y, X(b) - X(a), bh)}"/>')
        o.append("</g>")
        if hours:
            lx = X(b) + 7
            o.append(f'<text class="v-val" x="{n(lx)}" y="{n(y + 13)}">{hours}</text>')
    return svg(w, h, "".join(o), "Milestone timeline: M0 weeks 1 to 6, M1 months 2 to 4, M2 months 5 to 8, M3 months 9 to 12, M4 from month 13 and estimated to finish between months 18 and 24, M5 after")


def baselines():
    w, label_w, mr, mt, rowh = 760, 160, 30, 34, 54
    pw = w - label_w - mr
    months = 25.0

    def X(m):
        return label_w + m / months * pw

    h = mt + rowh * 2 + 34
    y_ax = mt + rowh * 2
    o = ['<text class="v-title" x="0" y="14">Two baselines for the same twelve months</text>']
    for m in range(0, 25, 6):
        o.append(f'<line class="grid" x1="{n(X(m))}" x2="{n(X(m))}" y1="{mt}" y2="{y_ax}"/>')
        o.append(f'<text x="{n(X(m))}" y="{y_ax + 16}" text-anchor="middle">month {m}</text>')
    ya, yb = mt + rowh * 0.5, mt + rowh * 1.5
    o.append(f'<text x="{label_w - 12}" y="{n(ya - 2)}" text-anchor="end" style="fill:var(--ink);font-weight:600">A: recommended</text>')
    o.append(f'<text x="{label_w - 12}" y="{n(ya + 13)}" text-anchor="end">the date moves</text>')
    o.append(f'<text x="{label_w - 12}" y="{n(yb - 2)}" text-anchor="end" style="fill:var(--ink);font-weight:600">B: the date holds</text>')
    o.append(f'<text x="{label_w - 12}" y="{n(yb + 13)}" text-anchor="end">the scope shrinks</text>')
    o.append(f'<line class="axis" x1="{n(X(0))}" x2="{n(X(24))}" y1="{n(ya)}" y2="{n(ya)}"/>')
    o.append(f'<line class="axis" x1="{n(X(0))}" x2="{n(X(12))}" y1="{n(yb)}" y2="{n(yb)}"/>')
    o.append(f'<g {tip("month 12", "Baseline A: free public playtest")}><circle class="hit" cx="{n(X(12))}" cy="{n(ya)}" r="14"/><circle class="dot-light" cx="{n(X(12))}" cy="{n(ya)}" r="7"/></g>')
    o.append(f'<text x="{n(X(12))}" y="{n(ya - 13)}" text-anchor="middle" style="fill:var(--ink)">free public playtest</text>')
    o.append(f'<g {tip("months 18 to 24 (estimate)", "Baseline A: Early Access")}><rect class="bar" x="{n(X(18))}" y="{n(ya - 5)}" width="{n(X(24) - X(18))}" height="10" rx="5"/></g>')
    o.append(f'<text class="v-val" x="{n((X(18) + X(24)) / 2)}" y="{n(ya - 13)}" text-anchor="middle">Early Access</text>')
    o.append(f'<g {tip("month 12, with the cuts", "Baseline B: paid Early Access")}><circle class="hit" cx="{n(X(12))}" cy="{n(yb)}" r="14"/><circle class="dot" cx="{n(X(12))}" cy="{n(yb)}" r="7"/></g>')
    o.append(f'<text class="v-val" x="{n(X(12) + 14)}" y="{n(yb + 4)}">paid Early Access, with the cuts</text>')
    return svg(w, h, "".join(o), "Baseline A puts a free public playtest at month 12 and Early Access between months 18 and 24. Baseline B puts a cut-down Early Access at month 12.")


def risk_matrix(risks):
    cols = ["Low to medium", "Medium", "High", "Certain"]
    rows = ["Fatal", "High", "Medium", "Low"]
    cw, ch, ml, mt = 150, 62, 86, 40
    gapx = 26
    w = ml + cw * 4 + gapx + cw + 10
    h = mt + ch * 4 + 44
    o = ['<text class="v-title" x="0" y="14">Sixteen risks by likelihood and impact</text>']
    for r_i, r in enumerate(rows):
        y = mt + r_i * ch
        o.append(f'<text x="{ml - 10}" y="{n(y + ch / 2 + 4)}" text-anchor="end" style="fill:var(--ink)">{r}</text>')
        for c_i in range(5):
            x = ml + c_i * cw + (gapx if c_i == 4 else 0)
            o.append(f'<rect x="{x + 1}" y="{y + 1}" width="{cw - 2}" height="{ch - 2}" fill="var(--surface-2)"/>')
    for c_i, c in enumerate(cols + ["Not rated"]):
        x = ml + c_i * cw + (gapx if c_i == 4 else 0)
        o.append(f'<text x="{n(x + cw / 2)}" y="{mt + ch * 4 + 16}" text-anchor="middle" style="fill:var(--ink)">{c}</text>')
    o.append(f'<text x="{n(ml + cw * 2)}" y="{mt + ch * 4 + 34}" text-anchor="middle">likelihood</text>')
    o.append(f'<text transform="translate(12,{mt + ch * 2}) rotate(-90)" text-anchor="middle">impact</text>')
    cells = {}
    for num, name, lik, imp in risks:
        cells.setdefault((lik, imp), []).append((num, name))
    for (lik, imp), items in cells.items():
        c_i = (cols + ["Not rated"]).index(lik)
        r_i = rows.index(imp)
        x0 = ml + c_i * cw + (gapx if c_i == 4 else 0)
        y0 = mt + r_i * ch
        per = 4
        for k, (num, name) in enumerate(items):
            cx = x0 + 24 + (k % per) * 33
            cy = y0 + (20 if len(items) > per else ch / 2) + (k // per) * 26
            o.append(f'<g {tip(f"{lik.lower()} likelihood, {imp.lower()} impact", f"{num}. {name}")}><circle class="hit" cx="{cx}" cy="{n(cy)}" r="15"/>'
                     f'<circle cx="{cx}" cy="{n(cy)}" r="12" fill="var(--series-1)"/>'
                     f'<text x="{cx}" y="{n(cy + 4)}" text-anchor="middle" style="fill:#fff;font-weight:600">{num}</text></g>')
    return svg(w, h, "".join(o), "Risk matrix. Scope against your hours is certain and fatal if ignored; most other risks are of medium likelihood and high impact.")


def eco_grid(seed=3):
    rng = np.random.default_rng(seed)
    cols_, rows_ = 26, 11
    cs = 15
    yy, xx = np.mgrid[0:rows_, 0:cols_]
    base = (np.sin(xx / 3.1 + 0.6) * np.cos(yy / 2.3 + 0.2) + 0.6 * np.sin(xx / 1.7 + yy / 2.9)) * 0.5 + 0.5
    base = np.clip(0.2 + 0.75 * base + rng.normal(0, 0.05, base.shape), 0, 1)
    dep = 1 - 0.92 * np.exp(-(((xx - 4) / 3.2) ** 2 + ((yy - 5) / 2.6) ** 2))
    bio = base * dep
    track = 6.5 - 3.5 * np.sin((xx - 6) / 6.0)
    taint = np.exp(-((yy - track) / 1.5) ** 2) * np.clip((xx - 6) / 6, 0, 1) * np.clip((cols_ - 1 - xx) / 4, 0, 1)
    w = 2 * (cols_ * cs) + 60
    h = rows_ * cs + 74
    o = []

    def panel(x0, data, title, kind):
        o.append(f'<text class="v-title" x="{x0}" y="14">{title}</text>')
        for r in range(rows_):
            for c in range(cols_):
                v = float(data[r, c])
                k = min(4, int(v * 5))
                x, y = x0 + c * cs, 26 + r * cs
                if kind == "bio":
                    fill = f"var(--seq-{k + 1})"
                    o.append(f'<rect x="{x}" y="{y}" width="{cs - 1}" height="{cs - 1}" fill="{fill}"/>')
                else:
                    op = [0.06, 0.28, 0.5, 0.75, 1.0][k]
                    o.append(f'<rect x="{x}" y="{y}" width="{cs - 1}" height="{cs - 1}" fill="var(--series-2)" opacity="{op}"/>')
        yb = 26 + rows_ * cs + 14
        o.append(f'<text x="{x0}" y="{yb + 4}">low</text>')
        for k in range(5):
            x = x0 + 30 + k * 16
            if kind == "bio":
                o.append(f'<rect x="{x}" y="{yb - 6}" width="15" height="12" fill="var(--seq-{k + 1})"/>')
            else:
                o.append(f'<rect x="{x}" y="{yb - 6}" width="15" height="12" fill="var(--series-2)" opacity="{[0.06, 0.28, 0.5, 0.75, 1.0][k]}"/>')
        o.append(f'<text x="{x0 + 30 + 5 * 16 + 6}" y="{yb + 4}">high</text>')

    panel(0, bio, "Fish biomass per cell", "bio")
    x1 = cols_ * cs + 60
    panel(x1, taint, "Taint: share of mutants", "taint")
    # harbor marker on the depleted patch, storm track on the taint panel
    hx, hy = 4 * cs + cs / 2, 26 + 5 * cs + cs / 2
    o.append(f'<rect x="{hx - 5}" y="{hy - 5}" width="10" height="10" fill="var(--ink)"/>')
    o.append(f'<text class="v-val" x="{hx + 12}" y="{hy + 4}" style="paint-order:stroke;stroke:var(--surface);stroke-width:3px">harbor: fished out</text>')
    pts = " ".join(f"{n(x1 + c * cs + cs / 2)},{n(26 + (6.5 - 3.5 * math.sin((c - 6) / 6.0)) * cs + cs / 2)}" for c in range(6, cols_))
    o.append(f'<polyline points="{pts}" fill="none" stroke="var(--ink)" stroke-width="1.5"/>')
    o.append(f'<text class="v-val" x="{x1 + 6 * cs}" y="{26 + 1.2 * cs}" style="paint-order:stroke;stroke:var(--surface);stroke-width:3px">path of a tier-8 crew</text>')
    return svg(w, h, "".join(o), "Illustration of the ecology grid: biomass is depleted around a heavily fished harbor, and taint follows the path a high-chaos crew sailed")
