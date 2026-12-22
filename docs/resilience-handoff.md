# The resilience page: the contract with the Mapunity session

Bengaluru South's resilience page is **rendered from Mapunity's API**, not merged from their HTML.
Mapunity owns the data and the words; City Latte owns the arrangement.

    GET https://resilience.mapunity.com/api/city/bengaluru-south.json

Open CORS, no key, `no-cache`, rebuilt three times a day (about 07:35, 12:35, 18:35 IST).
`schema_version` 1 promises additive changes only.

## The rules this page follows

- **Never compose an advisory.** The sentences in `status.triggers[].advisory` are printed verbatim;
  Mapunity resolves them from `data/advisories.json`.
- **Show both clocks.** `generated_at` is when the payload was built; every block carries its own
  `as_of`, and those lag — air by an hour or two, reservoirs by a day. Each block prints its own.
- **Always show `stations_reporting`.** The air range is computed from reporting stations only; a
  range of 121 to 121 is one station, not a flat city.
- **Do not scrape `cities.html`.** Its markup changes; the endpoint is the contract.

## What is not ours to render

`map` is a drawing, not geography: an SVG path in a `[640, 363.3]` viewBox with 28 pre-projected
sites. It is drawn here as given, with its own caption. Real lat/lon for the water bodies does not
exist yet, so the map cannot be placed on tiles.

## Fallback

If the fetch fails, the page offers `resilience-live.html`, which frames the platform's own page
with `?embed=1`.

## Retired

The merge tool (`tools/sync_resilience.py`) and its receipt are gone, along with the archival
snapshot they maintained. Nothing in this repository holds a copy of Mapunity's data any more.
