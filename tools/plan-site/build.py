#!/usr/bin/env python3
"""Builds the single-page plan from the nine docs in the repo plus generated visuals."""
import re
import json
import html
import sys
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify

import maps
import charts
import figs_a as A
import figs_b as B

REPO = Path(__file__).resolve().parents[2]
SITE = Path(__file__).resolve().parent
e = html.escape

DOCS = {"PLAN.md": ("plan", "the overview"), "decisions.md": ("decisions", "Decisions"), "roadmap.md": ("roadmap", "Roadmap"),
        "game-design.md": ("design", "Game design"), "worlds.md": ("worlds", "Worlds"), "customization.md": ("gear", "Customization"),
        "engine-decision.md": ("engine", "Engine decision"), "architecture.md": ("architecture", "Architecture"),
        "agent-workflow.md": ("workflow", "Workflow")}


def link_docs(h):
    def rep(m):
        name = m.group(1).split("/")[-1]
        if name in DOCS:
            a, lab = DOCS[name]
            return f'<a href="#{a}">{lab}</a>'
        return m.group(0)
    h = re.sub(r"<code>((?:\.\./)?(?:design/|tech/)?[a-zA-Z\-]+\.md)</code>", rep, h)
    h = re.sub(r'<a href="((?:\.\./)?(?:docs/)?(?:design/|tech/)?[a-zA-Z\-]+\.md)">[^<]*</a>', rep, h)
    return h


def convert(text, chap):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"],
                           extension_configs={"toc": {"slugify": lambda v, s: f"{chap}-" + slugify(v, s)}})
    h = md.convert(text)
    for a, b in ((4, 5), (3, 4), (2, 3)):
        h = h.replace(f"<h{a} ", f"<h{b} ").replace(f"</h{a}>", f"</h{b}>")
    h = h.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    return link_docs(h)


def inline(s):
    h = link_docs(markdown.markdown(s))
    return re.sub(r"</?p>", "", h).strip()


def split_doc(path):
    lines = (REPO / path).read_text().split("\n")
    assert lines[0].startswith("# "), path
    body = "\n".join(lines[1:])
    i = body.find("\n## ")
    return body[:i].strip(), body[i:]


# ---------------------------------------------------------------- html surgery
def find_heading(h, prefix):
    m = re.search(r'<(h[3-5]) id="([^"]+)">' + re.escape(prefix), h)
    assert m, f"heading not found: {prefix}"
    return m


def section_bounds(h, prefix):
    m = find_heading(h, prefix)
    level = int(m.group(1)[1])
    end = len(h)
    for mm in re.finditer(r"<h([3-5]) id=", h[m.end():]):
        if int(mm.group(1)) <= level:
            end = m.end() + mm.start()
            break
    return m, end


def after_heading(h, prefix, frag):
    m = find_heading(h, prefix)
    i = h.index(f"</{m.group(1)}>", m.end()) + 5
    return h[:i] + frag + h[i:]


def section_end(h, prefix, frag):
    m, end = section_bounds(h, prefix)
    return h[:end] + frag + h[end:]


CLOSE = {"p": "</p>", "table": "</table></div>", "ul": "</ul>", "ol": "</ol>", "pre": "</pre>"}


def after_nth(h, prefix, frag, tag="p", nth=1):
    m, end = section_bounds(h, prefix)
    i = m.end()
    for _ in range(nth):
        i = h.index(CLOSE[tag], i) + len(CLOSE[tag])
    assert i <= end, f"{prefix}: {tag} #{nth} is outside the section"
    return h[:i] + frag + h[i:]


def replace_next_table(h, prefix, frag):
    m, end = section_bounds(h, prefix)
    a = h.index('<div class="tbl">', m.end())
    b = h.index("</table></div>", a) + len("</table></div>")
    assert b <= end, prefix
    return h[:a] + frag + h[b:]


def edit_next_table(h, prefix, fn):
    m, end = section_bounds(h, prefix)
    a = h.index('<div class="tbl">', m.end())
    b = h.index("</table></div>", a) + len("</table></div>")
    assert b <= end, prefix
    return h[:a] + fn(h[a:b]) + h[b:]


def wrap_section(h, prefix, tag="Pushback"):
    m, end = section_bounds(h, prefix)
    return h[:m.start()] + f'<div class="callout"><span class="callout-tag">{tag}</span>' + h[m.start():end] + "</div>" + h[end:]


def wide(t):
    return t.replace('<div class="tbl">', '<div class="tbl wide">', 1)


def stats(items):
    return '<div class="stats">' + "".join(f'<div class="stat"><span class="stat-v">{e(v)}</span><span class="stat-l">{e(l)}</span></div>' for v, l in items) + "</div>"


def chart_fig(svgs, caption, scroll=False, minw=None, row=""):
    if isinstance(svgs, (list, tuple)):
        body = f'<div class="fig-row {row}">' + "".join(f"<div>{s}</div>" for s in svgs) + "</div>"
    else:
        body = svgs
    return A.fig(body, caption, scroll=scroll, minw=minw, pad=True, tag="Chart")


def md_table(text, start):
    """Rows of the first markdown table after `start` in text."""
    i = text.index(start)
    rows = []
    for line in text[i:].split("\n"):
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not set("".join(cells)) <= set("-: "):
                rows.append(cells)
        elif rows:
            break
    return rows


# ---------------------------------------------------------------- chapters
def ch_decisions(h):
    tiles = stats([("8–16", "players in one world"), ("3", "maps, each a recipe plus a seed"), ("64 km²", "per map, at most"), ("0–10", "chaos tiers on your personal dial"),
                   ("10 h", "of your time each week"), ("$2k–$10k", "first-year budget"), ("12 mo", "your target for Early Access")])
    h = after_heading(h, "What you decided", tiles)
    h = edit_next_table(h, "Tensions between your answers", wide)
    h = edit_next_table(h, "Defaults I chose", wide)
    return h


def ch_design(h):
    h = after_heading(h, "3. Core loops", A.loops())
    h = section_end(h, "4.2 How it spreads", A.tier_explorer())
    h = after_nth(h, "4.3 The director", A.pacing(), "p", 1)
    pct = lambda v: f"{v:g}%"
    mut = charts.columns([str(i) for i in range(11)], [t[3] for t in A.TIERS], "Mutation chance by chaos tier", 70, [0, 20, 40, 60], fmt=pct, labels=[0, 5, 10], w=430)
    siz = charts.columns([str(i) for i in range(11)], [float(t[4]) for t in A.TIERS], "Size ceiling by chaos tier", 3, [0, 1, 2, 3], fmt=lambda v: f"×{v:.1f}", tick_fmt=lambda v: f"×{v:g}", labels=[0, 5, 10], w=430)
    h = section_end(h, "4.4 Tiers", chart_fig([mut, siz], "Rewards climb with the tier. Danger comes from the chaos level where you stand; these rewards come from your own tier."))
    h = wrap_section(h, "4.6 Pushback")
    h = replace_next_table(h, "5.2 Shared grammar", A.grammar())
    icons = '<ul class="chips" style="gap:14px">' + "".join(
        f'<li style="display:grid;justify-items:center;gap:4px;font-size:.84rem">{A.icon(k, 52)}<span>{e(lab)}</span></li>'
        for k, lab in [("rod", "Cast and retrieve"), ("troll", "Trolling"), ("net", "Cast net"), ("trap", "Traps and pots"), ("spear", "Harpoon"), ("ice", "Ice")]) + "</ul>"
    h = after_heading(h, "5.3 Methods", icons)
    dur = charts.ranges_log([("Cast and retrieve", 20, 60), ("Trolling and big game", 60, 300), ("Cast net", 10, 10), ("Traps and pots, per pot", 30, 30), ("Harpoon, gig, bow", 5, 15), ("Ice", 20, 60)],
                            "Typical length of one catch, by method", 4, 420, [(5, "5 s"), (10, "10 s"), (30, "30 s"), (60, "1 min"), (300, "5 min")],
                            lambda v: f"{v:g} s" if v < 60 else f"{v / 60:g} min", note="Logarithmic scale.")
    h = after_nth(h, "5.3 Methods", chart_fig(dur, "Every method is short. Only big-game fights run to minutes, and they are a job for the whole crew.", scroll=True, minw=560), "table", 1)
    h = section_end(h, "6.2 Mutations", A.mutant())
    h = section_end(h, "6.3 Ecology", chart_fig(charts.eco_grid(), "Illustration, not data. Left: a hammered harbor empties, so the bite moves and crews must move with it. Right: chaos leaves taint along the path a reckless crew sailed, and mutants turn up there for hours afterwards.", scroll=True, minw=640))
    boats = [("Skiff", 9, 60), ("Center console", 18, 250), ("Workboat", 9, 1200), ("Sportfisher", 16, 600), ("Houseboat", 4, None)]
    kw = dict(w=340, label_w=112, mr=66)
    sp = charts.hbars([(b[0], b[1]) for b in boats], "Top speed", 20, [0, 5, 10, 15, 20], fmt=lambda v: f"{v:g} m/s", tick_fmt=lambda v: f"{v:g}", **kw)
    hold = charts.hbars([(b[0], b[2]) for b in boats if b[2]], "Hold", 1200, [0, 400, 800, 1200], fmt=lambda v: f"{v:,.0f} kg", tick_fmt=lambda v: f"{v:,.0f}", **kw)
    cross = charts.hbars([(b[0], 8000 / b[1] / 60) for b in boats], "Time to cross the 8 km map, flat out", 36, [0, 10, 20, 30], fmt=lambda v: f"{v:.0f} min", tick_fmt=lambda v: f"{v:g}", **kw)
    h = after_nth(h, "7. Boats and seamanship", A.boats_lineup() + chart_fig([sp, hold, cross], "Speed and hold from the table above. Crossing time is 8 km divided by top speed. The houseboat has no hold; it is a home.", row="three"), "table", 1)
    h = section_end(h, "7. Boats and seamanship", A.flooding())
    pace = charts.dots_log([("First boat upgrade", 1.5, None, 2, "90 min"), ("First waiver", 2, None, 1, "about 2 h"), ("Tier 5", 20, None, 1, "about 20 h"), ("Tier 10", 60, 80, 1, "60 to 80 h")],
                           "Pace targets, in hours played", 1, 100, [(1, "1 h"), (2, "2"), (5, "5"), (10, "10"), (20, "20"), (50, "50"), (100, "100 h")], note="Logarithmic scale. To be tuned by playtest.")
    h = section_end(h, "9. Progression", chart_fig(pace, "How long each step of a career should take.", scroll=True, minw=560))

    def stakes(t):
        t = t.replace("<td>Not possible</td>", '<td><span class="st st-no">Not possible</span></td>')
        t = t.replace("<td>Never lost</td>", '<td><span class="st st-yes">Never lost</span></td>')
        return wide(t)
    h = edit_next_table(h, "10. Stakes", stakes)
    # the pushback paragraph in multiplayer rules
    a = h.index("<p><strong>Pushback: the economy cannot carry real stakes.</strong>")
    b = h.index("</p>", a) + 4
    h = h[:a] + '<div class="callout"><span class="callout-tag">Pushback</span>' + h[a:b] + "</div>" + h[b:]
    h = after_nth(h, "13. The Fish Strippers", A.club(), "p", 1)
    stages = ["First", "Public", "Early", "1.0"]
    subs = ["playable", "playtest", "Access", ""]
    names = ["First playable", "Public playtest", "Early Access", "1.0"]
    ct = [charts.columns(stages, v, t, ym, tk, labels="all", w=250, h=226, value_text=vt, note=nt, sub=subs, names=names)
          for t, v, ym, tk, vt, nt in [
              ("Species per map", [6, 12, 20, 35], 40, [0, 20, 40], ["6", "12", "20", "35–40"], None),
              ("Mutation genes", [0, 10, 25, 60], 70, [0, 35, 70], ["none", "10", "25", "60+"], None),
              ("Event cards", [0, 8, 25, 60], 70, [0, 35, 70], ["none", "8", "25", "60+"], None),
              ("Parts, all categories", [15, 60, 150, 400], 450, [0, 200, 400], ["15", "60", "150", "400+"], None)]]
    h = section_end(h, "14. Content targets", chart_fig(ct, "The same targets as the table, as growth. The 1.0 bars are floors: the table gives them as a range or as a minimum.", row="four"))
    return h


def ch_worlds(h):
    h = wrap_section(h, "Pushback: procedural worlds default to bland")
    h = edit_next_table(h, "3.1 Pipeline", wide)
    h = section_end(h, "3.2 Scoring a view", B.vista())
    h = section_end(h, "3.3 Postcards", A.fig(maps.postcards(), "An example contact sheet: six viewpoints at four times of day. An agent screens them; you approve or reject the sheet in about five minutes.", scroll=True, minw=640, pad=True))

    def mapfig(svg, cap):
        return A.fig(svg, cap, scroll=True, minw=620, tag="Chart", maxw=900)
    h = after_nth(h, "4.1 The fjord", B.fjord_section(), "p", 2)
    h = after_nth(h, "4.1 The fjord", mapfig(maps.fjord_map(), "One fjord from the recipe, drawn as a chart. Water names are slanted and land names upright, as on real charts. A different seed moves every feature and keeps every one of them."), "p", 1)
    h = after_nth(h, "4.2 The great lake", mapfig(maps.lake_map(), "One great lake from the recipe. The dashed magenta pair is the shipping lane; the black bar on it is an ore freighter."), "p", 1)
    h = section_end(h, "4.2 The great lake", B.seiche())
    h = after_nth(h, "4.3 The archipelago", B.atoll_stages(), "p", 2)
    h = after_nth(h, "4.3 The archipelago", mapfig(maps.arch_map(), "One archipelago from the recipe: a young volcano, a sunken island inside its barrier reef, and an atoll. The green rings are reef."), "p", 1)

    def cost(t):
        t = re.sub(r"<td><strong>([^<]*)</strong></td>", r'<td><span class="st-new">\1</span></td>', t)
        t = t.replace("<td>—</td>", '<td><span class="st-muted">—</span></td>')
        return wide(t)
    h = edit_next_table(h, "5. What each map costs", cost)
    return h


def ch_gear(h):
    h = wrap_section(h, "1. Pushback, and the answer to it")
    h = after_nth(h, "2. The socket graph", B.part_card(), "pre", 1)
    h = after_nth(h, "2. The socket graph", B.rod_tree(), "table", 1)
    h = after_heading(h, "2. The socket graph", B.one_system())
    h = section_end(h, "5.1 Three depths, one format", B.paint_demo())
    h = section_end(h, "6. Characters", B.character())
    h = section_end(h, "7. The houseboat", B.houseboat())
    tri = charts.ranges_log([("Small part", 50, 200), ("Character segment", 30, 120), ("Fish", 100, 300), ("Boat hull", 400, 1500), ("Building kit piece", 100, 600), ("Tree, rock, prop", 20, 200)],
                            "Triangle budget per asset", 15, 2400, [(20, "20"), (50, "50"), (100, "100"), (200, "200"), (500, "500"), (1000, "1,000"), (2000, "2,000")],
                            lambda v: f"{v:,.0f}", note="Logarithmic scale.")
    tex = ('<div class="tex-row">' + "".join(f'<div class="tex"><i style="width:{s}px;height:{s}px"></i><span>{s} px</span></div>' for s in (32, 64, 128, 256)) + "</div>")
    h = after_nth(h, "8. Asset rules", chart_fig(tri, "The whole game is built from models this small.", scroll=True, minw=560)
                  + A.fig(tex, "Texture sizes at their actual size on your screen. A character's face is the smallest square.", pad=True), "table", 1)
    return h


CRITERIA = [("Water, terrain, sky", 20, [1, 3, 4, 5]), ("Multiplayer with boats", 15, [3, 2, 4, 5]), ("Model knows it; it holds still", 15, [1, 4, 5, 4]),
            ("Agents run and check without you", 15, [5, 4, 3, 1]), ("Language catches mistakes", 10, [5, 3, 4, 2]), ("UI, animation, your tools", 10, [2, 5, 5, 4]),
            ("Proof", 10, [1, 3, 5, 2]), ("Cost and vendor", 5, [5, 5, 3, 3])]
ENGINES = ["Bevy", "Godot", "Unity", "Unreal"]


def scorecard():
    totals = [round(sum(w * s[j] / 5 for _, w, s in CRITERIA)) for j in range(4)]
    assert totals == [52, 69, 83, 69], totals
    head = "<tr><th>Criterion</th><th class=\"num\">Weight</th>" + "".join(f'<th class="eng" style="text-align:center">{n_}</th>' for n_ in ENGINES) + "</tr>"
    rows = "".join(f'<tr><td>{e(c)}</td><td class="num">{w}</td>' + "".join(f'<td class="h h{v}">{v}</td>' for v in s) + "</tr>" for c, w, s in CRITERIA)
    rows += '<tr class="total"><td>Total</td><td class="num">100</td>' + "".join(f'<td class="h">{t}</td>' for t in totals) + "</tr>"
    table = f'<div class="tbl wide"><table class="heat"><thead>{head}</thead><tbody>{rows}</tbody></table></div>'
    sliders = "".join(f'<div class="field"><label for="w-{i}">{e(c)}: <output id="w-{i}-out" for="w-{i}">{w}</output></label><input type="range" id="w-{i}" min="0" max="40" step="1" value="{w}"></div>' for i, (c, w, _) in enumerate(CRITERIA))
    bars = "".join(f'<div class="meter-row"><div class="mr-top"><span id="score-name-{j}">{n_}</span><b id="score-val-{j}">{totals[j]}</b></div><div class="meter"><span id="score-bar-{j}" style="width:{totals[j]}%"></span></div></div>' for j, n_ in enumerate(ENGINES))
    body = (f'<div class="two" style="padding:16px"><div class="stack" style="gap:10px"><span class="px">Move the weights</span>{sliders}</div>'
            f'<div class="stack"><span class="px">Totals out of 100</span><div class="meter-list">{bars}</div><p id="score-lead" style="font-weight:600">Leads: Unity</p>'
            f'<div class="btn-row"><button type="button" class="btn" id="score-mine">My weights</button><button type="button" class="btn" id="score-tilt">Tilt toward Bevy</button></div>'
            f'<label style="display:flex;gap:8px;align-items:flex-start;font-size:.92rem"><input type="checkbox" id="score-nopc" style="margin-top:4px"><span>Agents may never run on your PC. Unity\'s score for running without you drops from 3 to 1.</span></label></div></div>')
    return table + A.fig(body, "Try to break it. “Tilt toward Bevy” puts half of all weight on the two rows Bevy wins; add the checkbox and Godot edges Bevy, 70 to 69.", tag="Try it")


def ch_engine(h):
    cards = [("Unity 6 LTS", "st-yes", "Recommended", "On its Universal Render Pipeline, with a bought ocean, around a plain C# core.", "83"),
             ("Godot 4", "st-part", "Fallback", "With C#. The same core runs in it unchanged.", "69"),
             ("Bevy 0.20", "st-part", "Challenger", "If working from a terminal alone matters more to you than time.", "52"),
             ("Unreal 5.8", "st-no", "Rejected", "Binary assets and a minutes-long build loop remove the premise.", "69")]
    c = '<div class="cards">' + "".join(f'<div class="card"><span class="st {st}">{lab}</span><p class="card-title">{e(nm)}</p><p>{e(tx)}</p><p class="stat-l">Scorecard: <strong>{sc}</strong> of 100</p></div>' for nm, st, lab, tx, sc in cards) + "</div>"
    h = after_heading(h, "1. Verdict", c)
    sc = charts.scatter([("Bevy", 1, 5, "start", 12, 5), ("Godot", 4, 4, "start", 12, 5), ("Unity", 5, 3, "end", -12, 5), ("Unreal", 4, 1, "start", 12, 5)],
                        "Two different kinds of friendly", "the model knows it, and it holds still (score of 5)", "agents can run it without you (score of 5)", w=440, h=380)
    churn = charts.columns(["0.17", "0.18", "0.19", "0.20"], [117, 64, 103, 75], "Breaking changes per Bevy release", 120, [0, 40, 80, 120], sub=["Sep 2025", "Jan 2026", "Jun 2026", "Oct 2026"], w=380, h=380, note="Entries in each release's migration guide.")
    h = section_end(h, "3. Your premise, examined", chart_fig([sc, churn], "Left: the two rows of the scorecard that “LLM-friendly” blurs together. Bevy is top on one and bottom on the other. Right: why the model's knowledge of Bevy goes stale."))
    h = edit_next_table(h, "4. What each engine gives this game", wide)
    h = replace_next_table(h, "5. Scorecard", scorecard())
    tiles = stats([("$240", "Crest, the bought ocean"), ("1M players", "How to Fish, in its first two days"), ("2017 → 2021", "Valheim: solo start to Early Access"), ("5 people", "Valheim's team at launch")])
    h = after_heading(h, "6. The case for Unity, and the case against", tiles)
    h = edit_next_table(h, "8. What would change the verdict", lambda t: t)
    return h


def ch_arch(h):
    a = h.index("<pre><code>┌")
    b = h.index("</pre>", a) + 6
    h = h[:a] + B.core_shell() + h[b:]
    ticks = charts.dots_log([("Simulation step", 0.02, None, 2, "50 per second"), ("Network send", 0.05, None, 1, "20 per second"), ("Director, ecology", 1, None, 1, "every second"),
                             ("Weather", 5, None, 2, "every 5 seconds"), ("World day", 2400, None, 1, "about 40 minutes")],
                            "How often each clock ticks", 0.01, 3600, [(0.01, "10 ms"), (0.1, "100 ms"), (1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h")], note="Logarithmic scale.")
    h = section_end(h, "3.1 Time", chart_fig(ticks, "Five clocks, five orders of magnitude apart. Only the fastest two cost anything.", scroll=True, minw=560))
    h = after_nth(h, "3.3 Waves: two bands", B.two_bands(), "table", 1)
    h = section_end(h, "3.4 Boats", B.boat_forces())
    h = after_nth(h, "3.5 People on boats: deck space", B.deck_space(), "ul", 1)
    meters = ('<div class="meter-list" style="max-width:560px">'
              '<div class="meter-row"><div class="mr-top"><span>Download per client</span><b>about 100 kbit/s typical, 256 peak</b></div><div class="meter"><span style="width:39%"></span></div></div>'
              '<div class="meter-row"><div class="mr-top"><span>Host upload at 16 players</span><b>about 2 Mbit/s, capped at 4</b></div><div class="meter"><span style="width:50%"></span></div></div></div>')
    h = section_end(h, "4.2 Budgets", A.fig(meters, "Typical use against each limit. A player-hosted world has to fit a home connection.", pad=True, tag="Chart"))
    h = section_end(h, "5.1 The art rule", B.art_rule())
    fb = charts.hbars([("Headroom", 6), ("Sky, cloud, fog", 5), ("Ocean", 4), ("Shadows", 4), ("Simulation and networking", 4), ("Terrain", 3), ("Things", 3), ("Post-processing, upscaling", 3), ("UI", 1)],
                      "Frame budget on a Steam Deck: 33 ms in all", 6, [0, 2, 4, 6], fmt=lambda v: f"{v:g} ms", tick_fmt=lambda v: f"{v:g}", w=620, label_w=220, de=(0,), note="Budgets, not measurements. M0 measures them.")
    h = after_nth(h, "5.4 Frame budget", chart_fig(fb, "Largest first. The sky is the single most expensive thing on screen; the PS1 things are nearly free.", scroll=True, minw=520), "table", 1)
    h = after_nth(h, "9. Testing and observability", B.layers(), "table", 1)
    h = edit_next_table(h, "10. Stack", wide)
    h = edit_next_table(h, "4.1 Who decides what", wide)
    return h


def ch_workflow(h):
    hours = ('<div class="two"><div class="stats" style="grid-template-columns:1fr 1fr">'
             '<div class="stat"><span class="stat-v">520 h</span><span class="stat-l">of you, in a year of ten-hour weeks</span></div>'
             '<div class="stat"><span class="stat-v">8,760 h</span><span class="stat-l">in that year, any of which an agent can work</span></div></div>'
             '<div class="meter-row" style="align-self:center"><div class="mr-top"><span>Your share of the year</span><b>6%</b></div><div class="meter"><span style="width:5.9%"></span></div></div></div>')
    h = section_end(h, "1. The real constraint", hours)
    h = section_end(h, "2. Two lanes", B.lanes())
    parts = [("Play", 4, 1, ""), ("Direct", 2, 2, ""), ("Look", 1.5, 3, ""), ("Decide", 1, 4, " on-light"), ("People", 1.5, 5, "")]
    seg = '<div class="segbar" role="img" aria-label="Your ten-hour week: play 4, direct 2, look 1.5, decide 1, people 1.5">' + "".join(
        f'<span class="{cls.strip()}" style="flex:{hrs} 1 0;background:var(--series-{k})" tabindex="0" data-tip="{hrs:g} h|{nm}">{hrs:g} h</span>' for nm, hrs, k, cls in parts) + "</div>"
    leg = '<ul class="legend">' + "".join(f'<li><span class="sw" style="background:var(--series-{k})"></span>{nm}</li>' for nm, _, k, _ in parts) + "</ul>"
    h = after_heading(h, "5. Your week", A.fig(f'<div class="stack" style="gap:10px">{seg}{leg}</div>', "Ten hours, split. Play is the biggest block on purpose.", pad=True, tag="Chart"))
    h = edit_next_table(h, "4. Rules for a codebase nobody reads", wide)
    h = edit_next_table(h, "9. How this way of working fails", wide)
    return h


def ch_roadmap(h, md):
    h = section_end(h, "1. The arithmetic", stats([("520 h", "of you in the next twelve months"), ("2017 → 2021", "Valheim, the closest precedent, from solo start to Early Access"), ("5 people", "on Valheim by its launch"), ("16", "players per world in your design, against Valheim's ten")]))
    h = after_heading(h, "2. Two baselines", chart_fig(charts.baselines(), "The same year, read two ways.", scroll=True, minw=560))
    # M0 exit tests as cards
    rows = [r for r in md_table(md, "| # | Test | Pass means |") if r[0].isdigit()]
    assert len(rows) == 5, rows
    ic = {"Deck": "crew", "Sea": "waves", "Look": "eye", "World": "world", "Loop": "night"}
    cards = '<div class="cards" style="--cardw:300px">' + "".join(
        f'<div class="card" style="grid-template-columns:auto minmax(0,1fr);column-gap:14px">{A.icon(ic[re.sub("[*]", "", r[1])], 56)}'
        f'<div class="stack" style="gap:4px"><span class="px">Test {r[0]}</span><p class="card-title">{inline(r[1])}</p><p>{inline(r[2])}</p></div></div>' for r in rows) + "</div>"
    h = replace_next_table(h, "M0", cards)
    # money
    mrows = [r for r in md_table(md, "| Item | Lean | Full | Note |") if not r[0].startswith("**") and r[0] != "Item"]
    money = [(r[0], int(re.sub(r"[^0-9]", "", r[1])), int(re.sub(r"[^0-9]", "", r[2]))) for r in mrows]
    assert sum(m[1] for m in money) == 2500 and sum(m[2] for m in money) == 9940, money
    short = {"Agent subscriptions and usage": "Agent subscriptions and usage", "Model, texture and audio generators": "Asset generators",
             "Ocean asset and small code assets": "Ocean and code assets", "Music and sound licences": "Music and sound", "Steam fee": "Steam fee",
             "Capsule and key art by a human illustrator": "Key art by an illustrator", "Steam Deck for testing, if you lack one": "Steam Deck for testing",
             "Test server hosting": "Test server hosting", "Contractor: an animation set or a technical-art pass": "Contractor: animation or tech art"}
    db = charts.dumbbell([(short[m[0]], m[1], m[2]) for m in money], "Year one, item by item: lean plan to full plan", 3000, [0, 1000, 2000, 3000], lambda v: f"${v:,.0f}", w=720, label_w=230)
    leg = '<ul class="legend"><li><span class="sw" style="background:var(--seq-2);border-radius:50%"></span>lean</li><li><span class="sw" style="background:var(--series-1);border-radius:50%"></span>full</li></ul>'
    h = after_nth(h, "6. Money", stats([("$2,500", "the lean year"), ("$9,940", "the full year"), ("$2k–$10k", "what you said you can spend")])
                  + chart_fig(db + f'<div style="padding-top:6px">{leg}</div>', "Where the difference between the two plans goes. Agents, a contractor and human key art are most of it.", scroll=True, minw=600), "p", 1)
    h = after_nth(h, "7. Market and launch", stats([("$5", "the price of How to Fish"), ("20 Aug 2026", "its launch"), ("1M players", "in its first two days"), ("268k–370k", "reported peak on Steam, by outlet and date")]), "p", 1)
    risks = []
    for r in md_table(md, "| # | Risk | Likelihood | Impact |"):
        if not r[0].isdigit():
            continue
        lik = "Not rated" if r[2] == "—" else r[2]
        imp = "Fatal" if r[3].startswith("Fatal") else r[3]
        risks.append((int(r[0]), r[1], lik, imp))
    assert len(risks) == 16, len(risks)
    h = after_heading(h, "8. Risks", chart_fig(charts.risk_matrix(risks), "Each number is a row of the table below. Hover or focus a marker for its name.", scroll=True, minw=700))
    h = edit_next_table(h, "8. Risks", wide)
    h = edit_next_table(h, "2. Two baselines", wide)
    return h


# ---------------------------------------------------------------- overview (from PLAN.md)
def overview():
    t = (REPO / "docs/PLAN.md").read_text()

    def sec(title):
        i = t.index(f"\n## {title}\n") + len(title) + 5
        j = t.find("\n## ", i)
        return t[i:j if j > 0 else len(t)].strip()

    intro = t[t.index("\n", 2):t.index("\n## ")].strip().split("\n\n")
    game = sec("The game")
    pitch = game.split("\n\n")[0]
    pillars = [r for r in md_table(game, "| Pillar | In one line |")][1:]
    pic = ["sea", "crew", "dial", "fish", "paint"]
    pill = '<div class="cards pillars">' + "".join(f'<div class="card">{A.icon(pic[i], 56)}<p class="card-title">{inline(r[0])}</p><p>{inline(r[1])}</p></div>' for i, r in enumerate(pillars)) + "</div>"

    verd = []
    for m in re.finditer(r"^(\d)\. \*\*(.+?)\*\* (.+)$", sec("Four verdicts"), re.M):
        verd.append(f'<div class="card verdict"><span class="v-n">{m.group(1)}</span><p class="card-title">{inline(m.group(2))}</p><p>{inline(m.group(3))}</p></div>')
    assert len(verd) == 4

    push_sec = sec("Where I pushed back")
    items = re.split(r"\n### ", "\n" + push_sec)[1:]
    cards, flags = [], ""
    for it in items:
        head, body = it.split("\n", 1)
        if head.startswith("Smaller flags"):
            flags = link_docs(markdown.markdown(body.strip()))
            continue
        num, title = head.split(". ", 1)
        cards.append(f'<article class="card" id="pushback-{num}"><span class="p-n">{num}</span><p class="card-title">{inline(title)}</p>{link_docs(markdown.markdown(body.strip()))}</article>')
    assert len(cards) == 13, len(cards)

    mt = md_table(sec("The three maps"), "| | Fjord |")
    names, rows = mt[0][1:], mt[1:]
    thumbs = [maps.fjord_map(True), maps.lake_map(True), maps.arch_map(True)]
    mapcards = '<div class="cards mapcards">' + "".join(
        f'<div class="card mapcard">{thumbs[k]}<div class="mc-body"><p class="card-title">{e(names[k])}</p><dl>'
        + "".join(f"<div><dt>{inline(r[0])}</dt><dd>{inline(r[k + 1])}</dd></div>" for r in rows) + "</dl></div></div>" for k in range(3)) + "</div>"

    path_rows = md_table(sec("The path"), "| | Milestone | When | Ends when |")[1:]
    path = '<div class="tbl"><table><thead><tr><th></th><th>Milestone</th><th>When</th><th>Ends when</th></tr></thead><tbody>' + "".join(
        "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in path_rows) + "</tbody></table></div>"

    needs = []
    for m in re.finditer(r"^(\d)\. \*\*(.+?)\*\*[ \t]*(.*)$", sec("What I need from you"), re.M):
        needs.append(f'<div class="card"><span class="px">Decision {m.group(1)}</span><p class="card-title">{inline(m.group(2))}</p>' + (f"<p>{inline(m.group(3))}</p>" if m.group(3) else "") + "</div>")
    assert len(needs) == 5

    docs = md_table(sec("Documents"), "| Doc | What it holds |")[1:]
    doccards = '<div class="cards" style="--cardw:250px">' + "".join(
        f'<a class="card" style="text-decoration:none;color:inherit" href="#{DOCS[re.search(r"([a-z-]+\.md)\]", r[0]).group(1)][0]}">'
        f'<span class="px">{e(re.search(r"\[(.+?)\]", r[0]).group(1))}</span><p class="card-title">{DOCS[re.search(r"([a-z-]+\.md)\]", r[0]).group(1)][1]}</p><p>{inline(r[1])}</p></a>' for r in docs) + "</div>"

    scene = (f'<svg viewBox="0 0 1200 480" role="img" aria-label="A smooth, modern fjord at sunrise. On the water, a chunky low-polygon boat with three blocky crew: one fights a three-eyed antlered fish, one bails, one holds a net. A small storm cloud hangs over the boat.">'
             f'{maps.hero_background()}{A.hero_things()}</svg>')
    hero = (f'<section id="plan" class="hero"><div class="wrap hero-in">'
            f'<p class="eyebrow px">Fish Strippers · working title · the plan of 2 December 2026</p>'
            f'<h1>Sea of Thieves, <em>with rods.</em></h1>'
            f'<p class="lede">{inline(pitch.replace("**Sea of Thieves, with rods.** ", ""))}</p></div>'
            f'<figure class="hero-scene">{scene}<figcaption class="wrap">The art rule in one frame. The sea, sky and land are modern; everything that floats or walks escaped from a 1998 PlayStation. In a dark theme this scene is the same fjord at night, under the aurora.</figcaption></figure></section>')
    body = (f'<div class="wrap stack" style="padding-block:28px 56px">'
            f'<p>{inline(intro[0]).replace("This page is the summary; the linked docs carry the detail.", "This chapter is the summary; the chapters after it carry the detail.")}</p><p>{inline(intro[1])}</p>'
            f'<h2 class="section-h">The game</h2><p>The pitch is at the top of the page. These are the five pillars it rests on; when two features compete, the higher pillar wins.</p>{pill}'
            f'<h2 class="section-h">Four verdicts</h2><div class="cards verdicts">{"".join(verd)}</div>'
            f'<h2 class="section-h">Where I pushed back</h2><p>Thirteen places where the plan disagrees with the brief, or adds a guardrail to it. Each links to the chapter that carries the detail.</p>'
            f'<div class="cards push">{"".join(cards)}</div>'
            f'<h3 style="font-size:1.14rem;margin:8px 0 0">Smaller flags</h3>{flags}'
            f'<h2 class="section-h">The three maps</h2>{mapcards}<p>The full charts, with every place named, are in <a href="#worlds">Worlds</a>.</p>'
            f'<h2 class="section-h">The path</h2>{chart_fig(charts.gantt(), "Bars are milestones. Hours are your own time, not the agents’. The pale stretch of M4 is the uncertainty in when Early Access is ready.", scroll=True, minw=720)}{path}'
            f'<h2 class="section-h">What I need from you</h2><div class="cards" style="--cardw:200px">{"".join(needs)}</div>'
            f'<h2 class="section-h">Chapters</h2>{doccards}</div>')
    return hero + body


CHAPTERS = [
    ("decisions", "Decisions", "Decisions", "docs/decisions.md", None, ch_decisions),
    ("design", "Game design", "Game design", "docs/design/game-design.md", None, ch_design),
    ("worlds", "Worlds", "Worlds", "docs/design/worlds.md", None, ch_worlds),
    ("gear", "Customization", "Customization", "docs/design/customization.md", None, ch_gear),
    ("engine", "Engine", "Engine decision", "docs/tech/engine-decision.md", None, ch_engine),
    ("architecture", "Architecture", "Architecture", "docs/tech/architecture.md", None, ch_arch),
    ("workflow", "Workflow", "Working with agents at ten hours a week", "docs/tech/agent-workflow.md",
     "Checking is the bottleneck, not writing. This chapter arranges the work so that tests do the checking and your hours go only to what a human must judge.", ch_workflow),
    ("roadmap", "Roadmap", "Roadmap", "docs/roadmap.md",
     "Milestones end when their exit tests pass, not when the calendar says so. This chapter has the arithmetic, the milestones, the cuts, the money, the market and the risks.", None),
]


def chapter(cid, nav, title, path, summary, fn):
    intro, rest = split_doc(path)
    h = convert(rest, cid)
    if cid == "roadmap":
        h = ch_roadmap(h, rest)
    elif fn:
        h = fn(h)
    summ = summary or inline(intro.replace("\n\n", " "))
    toc = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", tx)}</a></li>' for i, tx in re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', h))
    return (f'<section id="{cid}" class="chapter"><header class="chapter-head"><div class="wrap">'
            f'<p class="eyebrow px">{e(path)}</p><h2 class="chapter-title">{e(title)}</h2><p class="chapter-sum">{summ}</p>'
            f'<ol class="mini-toc">{toc}</ol></div></header><div class="wrap prose">{h}</div></section>')


def build(artifact_path=None):
    css = (SITE / "style.css").read_text()
    data = {"tiers": [list(t) for t in A.TIERS], "palettes": B.PALETTES, "engines": ENGINES,
            "scores": [c[2] for c in CRITERIA], "weights": [c[1] for c in CRITERIA]}
    js = (SITE / "app.js").read_text().replace("/*DATA*/{}", json.dumps(data))
    nav = '<a href="#plan">Overview</a>' + "".join(f'<a href="#{c[0]}">{c[1]}</a>' for c in CHAPTERS)
    fonts = "https://fonts.googleapis.com/css2?family=DotGothic16&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&display=swap"
    page = [f'<title>Fish Strippers Game Plan</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<link rel="stylesheet" href="{fonts}">\n<style>\n{css}\n</style>\n',
            f'<header class="topbar"><div class="wrap topbar-in"><a class="brand" href="#plan"><span class="px">Fish Strippers</span><span class="brand-sub">the plan</span></a>'
            f'<nav class="chapnav" aria-label="Chapters">{nav}</nav></div></header>\n<main>\n', overview()]
    for c in CHAPTERS:
        page.append("\n" + chapter(*c))
    page.append('\n</main>\n<footer class="foot"><div class="wrap">Built from the nine planning documents in the repository, under <code>docs/</code>. '
                'Charts marked “illustration” are sketches of how a system behaves, not measurements. Sources and confidence notes are at the end of the <a href="#engine">Engine decision</a> chapter.</div></footer>\n')
    page.append(f"<script>\n{js}\n</script>\n")
    head = page[0]
    body = "".join(page[1:])
    # charts and diagrams render at their natural size, never scaled up
    body = re.sub(r'<svg class="(viz|dg)" viewBox="0 0 ([0-9.]+) ', lambda m: f'<svg class="{m.group(1)}" style="max-width:{m.group(2)}px" viewBox="0 0 {m.group(2)} ', body)

    # the standalone page, for opening straight from the repo
    standalone = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                  '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                  '<style>:root{color-scheme:light}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
                  + head + "</head>\n<body>\n" + body + "</body>\n</html>\n")
    out_dir = REPO / "docs" / "site"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(standalone)
    print(f"wrote {out_dir / 'index.html'}: {len(standalone) / 1024:.0f} KB")

    # the same page without the document shell, which is the form a claude.ai artifact takes
    if artifact_path:
        Path(artifact_path).write_text(head + body)
        print(f"wrote {artifact_path}")


if __name__ == "__main__":
    args = sys.argv[1:]
    build(args[args.index("--artifact") + 1] if "--artifact" in args else None)
