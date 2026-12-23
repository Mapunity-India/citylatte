# The pages in this template

Every page here is one HTML file with its own stylesheet, so it can be sent to
someone on its own and still work. Nothing is generated at load time and no
server is needed.

| File | What it is | State |
|---|---|---|
| `index.html` | the hub: the mark, the city's name, a boundary card, the card grid | shell — put your city in |
| `wards.html` | the wards: a table, a notes table, and a Map tab of every boundary | shell — filled by `build_wards.py` |
| `wards/_ward.html` | one ward page: map, Profile, Infra and amenities, Public officials | shell — copied once per ward |
| `assets/_asset.html` | one asset page: a table of records, editable cells, Create JSON | shell — copied once per kind of asset |
| `standards.html` | the standards card | placeholder — stays empty until a standard is adopted |
| `assets/wards-data.js` | the city's geometry: boundary, wards, located layers | empty — this is the one file to fill first |
| `assets/ward-map.js` | draws one ward, and every ward at once for the Map tab | code — leave as it is |
| `assets/gifmaker.js` | exports a ward's map as a GIF | code — leave as it is |
| `assets/vendor/` | html2canvas and gifenc, for that export | code — leave as it is |
| `shared-footer-city.js` | the footer on every page | code — edit once to change every page |
| `logos/city-latte.png` | the mark | replace with your own if you are not publishing as City Latte |
| `build_wards.py` | writes one page per ward and fills the ward tables | script — optional |
| `docs/data-schema.md` | what goes in the data file, and the one trap in it | read this before editing the data |
| `README.md` | how to use the set, and the conventions worth keeping | read this first |
| `pages.md` | this list | keep it true as you add pages |

## Not in this template

These exist in Bengaluru South and are not extracted here, so there is no shell
to copy. The guide in the City Latte repository says what each one needs.

- `map.html` — the whole city on one map. 682 KB, with its own controls and an
  inline copy of the data.
- `assets/field-data.html` — the collecting page, map only, no table.
- `resilience.html` and `resilience-live.html` — rendered from an API, not built
  from local data.
- The eighteen asset pages themselves — `assets/_asset.html` is the pattern they
  are all made from.
- The written pages: budget, campaigns, projects, elevated roads, the flyover
  page, the review page.
