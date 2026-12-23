# City Latte — the cities layer

City Latte is the city layer of the Mapunity work: a page set for every urban local body, with its
assets, wards, budgets and officials. It is one site now, with one city built for real.

Checked against the tree on 23 December 2026. Read `docs/HANDOFF.md` first for where things stand and
`docs/resilience-handoff.md` for the resilience contract; `CHANGELOG.md` is the change record.

## What is here

- **`index.html` is the Bengaluru South hub**, at the root. The site is one city, so there is no
  landing page and no index of cities: the search page and the 165-city index were removed on
  22 December 2026.

- `sources.html`, `logo-compare.html` — reference pages.
- `shared-footer-city.js` — the one footer every page uses.
- `karnataka/ulbs/bengaluru-south/` — the city that is built for real: the hub, 18 asset pages under
  `assets/`, 72 ward pages under `wards/`, `resilience.html` and `resilience-live.html`,
  `standards.html`, and the budget, campaigns, map, newsletter, projects, review, schemes, students
  and works pages. 162 pages in all.
- `<state>/ulbs/<city>/` — 164 other city folders holding partial builds, 267 pages between them.
- `libr/` — documents that belong to City Latte rather than to a city: currently the road works SOP,
  with a README recording that no city has adopted it.
- `tools/`, `MANIFEST.json`, `CHANGELOG.md`, `verify_changelog.py` — the build and release record.

433 HTML pages, dead links 0. Hosting is not live yet: `citylatte.in` is the intended address, and
`CNAME` is still in the tree — it is a GitHub Pages file and goes when Netlify does.

## What is not here

**District Mocha** holds the district layer at `github.com/Mapunity-India/districtmocha`. It is
private, runs as its own session, and keeps its own changelog: the district pages, Meghalaya,
MeghalAI, Regen and Public AI. Districts, missions and panchayats belong there, not here.

There are no links between the two repositories. District Mocha's references to city pages are inert
anchors carrying `data-cl-href`; they become full URLs once City Latte is hosted. Never add a
cross-repo link.

## Known gap — accepted for now

Ashwin's call, 11 December 2026: the cross-repo links stay broken until the pages are hosted. Both
sides will carry full URLs to the other once there is an address to point at; until then, treat a
missing district or city page as expected rather than a fault.
