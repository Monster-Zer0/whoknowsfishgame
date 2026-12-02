# Plan site

Builds `docs/site/index.html`: the whole plan as one illustrated page.

The text comes from the nine Markdown docs under `docs/`. Edit those, then rebuild. Do not edit `index.html` by hand; it is generated.

## Build

```bash
pip install -r tools/plan-site/requirements.txt
```

```bash
python3 tools/plan-site/build.py
```

Then open `docs/site/index.html` in a browser. The output is deterministic: the same docs give the same page.

To also write the page in the form a claude.ai artifact takes (no document shell):

```bash
python3 tools/plan-site/build.py --artifact /path/to/plan.html
```

## What is in here

| File | What it does |
|---|---|
| `build.py` | Converts the docs, places every figure, assembles the page. It fails loudly if a heading a figure hangs on has been renamed. |
| `maps.py` | Generates the three chart-style maps, the hero landscape and the postcard sheet from designed height fields. |
| `charts.py` | Static SVG charts. |
| `figs_a.py`, `figs_b.py` | Hand-drawn diagrams and illustrations, and the pixel icons. |
| `style.css`, `app.js` | Page styles and the three interactive pieces: the chaos dial, the paint demo, the scorecard sliders. |

## Things to know

- The maps are examples drawn for the page from the recipes in `docs/design/worlds.md`. They are not output from the game's world generator, which does not exist yet.
- Figures captioned "illustration" show how a system behaves. They are not data.
- Figures are attached to headings by their text. If you rename a heading in a doc, update the matching line in `build.py`.
- The scorecard and the chaos tier table are duplicated as data in `build.py` and `figs_a.py`. If you change them in the docs, change them there too; the build checks the scorecard totals.
