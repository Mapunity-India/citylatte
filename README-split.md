# City Latte — the cities layer

City Latte is the city layer of the Mapunity work: the national index, and a page for every
urban local body, with its assets, wards, budgets and officials.

## What is here

- `india.html` — the home page: the mark, a search box and a Go button. It carries an index of
  the 167 cities built from the tree itself, so it cannot fall out of step with the pages.
- `india-browse.html` — the previous home: a map of states, regions, districts and cities. Kept
  for reference, no longer the entry point.
- `sources.html`, `logo-compare.html`, `india-old.html` — reference and archive pages.
- `<state>/ulbs/` — **419 city pages**, each with its asset pages and, for Bengaluru South, 72 ward
  pages.
- `<state>/missions/`, `<state>/panchayats/` — two Karnataka dashboards that are not cities; they are
  kept here pending a decision.
- `logos/`, `shared-footer*.js`, `external-link.png` — shared assets.
- `tools/`, `MANIFEST.json`, `CHANGELOG.md` — the build and release record.

## What is not here

**District Mocha** holds the district layer at `github.com/appinmahesh/districtmocha`: 192 district
pages, the 12 Meghalaya districts, MeghalAI, Regen and Public AI, and the 6 regional dashboards —
225 pages. In future it will carry links back to the city pages rather than its own copies of them.

## Known gap — accepted for now

Ashwin's call, 11 December 2026: the cross-repo links stay broken until the pages are hosted. Both
sides will carry full URLs to the other once there is an address to point at; until then, treat a
missing district or city page as expected rather than a fault.



`india.html` still carries its district list — 204 of its 507 data-block links point at district
pages that now live in District Mocha. They will 404 until the India page is repointed at cities,
which is a decision not yet taken.
