# City Latte — where things stand

Last updated 23 December 2026. Read this first in a new session, then `README-split.md` for the
history of the split and `docs/resilience-handoff.md` for the resilience contract.

## The two repositories

| repo | visibility | what it is |
|---|---|---|
| `Mapunity-India/citylatte` | public | **this repo.** The cities layer. Hosted at `citylatte.in` from Netlify. |
| `Mapunity-India/districtmocha` | public | districts, Meghalaya, MeghalAI, Regen, Public AI. Its own session. |

**No links between them.** District Mocha's references to city pages are inert anchors carrying
`data-cl-href`; they become full URLs once City Latte is hosted. Never add a cross-repo link.

The GitHub App has read **and write** on `Mapunity-India/citylatte`. Push normally.

## What City Latte is now

- **`index.html` is the City Latte landing page** (30 December): the idea, the Bengaluru South
  example, the guide. **Bengaluru South lives under `bscc/`** — its hub is `bscc/index.html`.
  The search page and the 165-city index were removed on 22 December.
- **433 pages:** the South hub, its 18 asset pages, 72 ward pages, `resilience.html`,
  `standards.html`, and 164 other city folders with partial builds.
- **`libr/`** holds documents that belong to City Latte rather than to a city — currently the road
  works SOP, with a README saying no city has adopted it.
- **Dead links: 0.** Keep it that way; the audit is at the foot of this file.
- **One footer:** `shared-footer-city.js`. The verify line was removed on 22 December; the District
  Mocha and Re Gen footers were deleted from this repo.

## Standing decisions

- **City Latte is the cities layer.** City pages belong here with no exceptions; missions,
  panchayats and districts belong in District Mocha.
- **One city is built for real: Bengaluru South.** Every other city becomes a **blank set of files**
  published as a commons — same structure, no data, free to download and change. The template repo
  is not made yet; extract it from this repo rather than writing it clean.
- **No archival snapshots.** The resilience page fetches the API; nothing in the repo carries a copy
  of anyone's data.
- **Mapunity owns the resilience data and the words.** City Latte owns the arrangement: header,
  footer, palette. Advisories and thresholds are printed exactly as the payload carries them.
- **The standards card is a placeholder** on all eleven Karnataka hubs. It stays, so a city can add
  a standard when it adopts one.
- **Deliver files, not screenshots** — copy to `/scratch/output`; show an image only when asked.

## The resilience page

Built by **`tools/make_resilience.py`**, which takes the resilience project's own source
(`resilience-page-source.zip`: `cities.html`, `build_city.py`) and produces
`karnataka/ulbs/bengaluru-south/resilience.html`: their stylesheet, their markup and their renderers,
City Latte's header and footer, and a fetch from `/api/city/bengaluru-south.json` in place of the
inlined dataset.

    RESILIENCE_SRC=/path/to/cities.html python3 tools/make_resilience.py

Three things to keep when touching it:

- **The palette block must come after their stylesheet** — their `:root` sets its own `--accent`,
  and placed before, it wins.
- **Their renderer reads `c.advisories` as the per-trigger map**; the payload nests it under
  `advisories.triggers`, so the page unwraps it. A hazard with no current level makes the renderer
  print its first level's sentences, so the level is taken from the trigger.
- **`resilience-live.html`** frames their own page with `?embed=1` and is the fallback.

Not yet verified: whether the deployed endpoint sends `Access-Control-Allow-Origin`. If it does not,
the page shows its fallback — ask Ashwin to check the response headers.

## Open work, in order

1. **Publish the template repo.** It is extracted and working — `tools/make_template.py` builds it
   from the live Bengaluru South pages, and `tools/template/` holds the words a city reads (README,
   the data schema, `build_wards.py`). What is not in it yet: `map.html` and the resilience page,
   both named in the template README. Licence is stated there as MIT for code, CC0 for templates.
   It is not a repository yet; publish it as its own public repo when Ashwin says so.
2. **Decide the 164 other city folders** — published as blanks, or removed from this repo.
3. **Netlify.** `CNAME` is deleted and `netlify.toml` pins the publish directory to the root with no
   build command. Still to confirm: that the site is linked to this repository at all, and that the
   domain points at that site. On 23 December the live site was serving the build from 15:23 while
   fifteen later commits sat on `main`.
4. **Restore District Mocha's links** to full URLs once hosting is live.
5. **The map.** The resilience `map` block is a drawing in a fixed viewBox, not geography. The
   boundary exists as GeoJSON; the 28 water bodies do not have lat/lon yet.

## Working in a fresh session

- `/scratch/work` starts empty — clone: `git clone https://github.com/Mapunity-India/citylatte.git`
- `pip install --quiet playwright` each session; chromium is at `/usr/local/bin/chromium`.
- **The sandbox cannot reach `resilience.mapunity.com`.** Test the resilience page with a sample
  payload from Ashwin and Playwright request interception, or expect the fallback.
- Link audit:

      python3 - <<'PY'
      import re, os, glob
      pat = re.compile(r'(?<![\w-])(?:href|src)="([^"#:]+\.(?:html|js|png|jpg))"')
      dead = [(f, h) for f in glob.glob('**/*.html', recursive=True)
              for h in pat.findall(open(f, encoding='utf-8', errors='ignore').read())
              if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), h)))]
      print(len(dead), dead[:5])
      PY

- Hero metrics, taken from the hub: `padding:20px 0 23px`, `margin:0 0 34px`, mark **104 px**,
  crumb at 28, title at 51, standfirst at 99 inside the hero.
