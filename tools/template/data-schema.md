# The city data schema

One file holds a city's geometry: `assets/wards-data.js`, which sets
`window.WARD_DATA`. The map page, every ward page and `build_wards.py` read it,
so there is one place to change and no copy to fall out of step.

It is a JavaScript file rather than JSON on purpose: the pages are opened from
disk as well as from a server, and a `fetch` of a `.json` file fails on `file://`
in most browsers while a `<script>` does not.

## The shape

```js
window.WARD_DATA = {
  "boundary": [ ring, ... ],
  "wards":    [ { "name": "Ward name", "rings": [ ring, ... ] }, ... ],
  "lakes":          [ [ "Name", lat, lon ], ... ],
  "junctions":      [ [ "Name", lat, lon ], ... ],
  "metro":          [ [ "Name", lat, lon ], ... ],
  "air":            [ [ "Name", lat, lon ], ... ],
  "parks":          [ [ "Name", lat, lon ], ... ],
  "toilets":        [ [ "Name", lat, lon ], ... ],
  "playgrounds":    [ [ "Name", lat, lon ], ... ],
  "clinics_uphc":   [ [ "Name", lat, lon ], ... ],
  "clinics_namma":  [ [ "Name", lat, lon ], ... ]
};
```

`ring` is a list of `[longitude, latitude]` pairs. A ring is closed by repeating
its first pair at the end. A ward with a hole in it, or two separate pieces, is
two or more rings in its `rings` list.

## The one trap

**Rings are `[lon, lat]`. Points are `[lat, lon]`.**

That is how Bengaluru South's data arrived: boundaries were exported in GeoJSON
order, and asset points were written down in the order people say them. The map
code flips rings (`ring()` in `ward-map.js`) and reads points as they are. Keep
the two orders as they are or every dot moves to the wrong place — and check a
known point after any edit: if your first lake lands in the sea, this is why.

## What each layer is

| key | what it holds | used by |
|---|---|---|
| `boundary` | the corporation's outline | the map, the hub's boundary card |
| `wards` | one entry per ward, with its own rings | the map, each ward page, `build_wards.py` |
| `lakes`, `junctions`, `metro`, `air`, `parks`, `toilets`, `playgrounds`, `clinics_uphc`, `clinics_namma` | located assets, one point each | the map's layers, the asset pages |

Any layer you do not have stays as an empty list. Nothing breaks; the map simply
has no toggle for it.

## Ward order is ward number

`build_wards.py` numbers wards by their position in the list, so the first entry
is Ward 1. Keep the list in official ward order. If your city's numbering has
gaps or reserved numbers, put the ward in its own position and the number will
match.

## What is not in this file

The asset pages keep their records as rows in the page itself, not here: one row
per record, with a stable `data-row` key and editable cells that carry
`data-key="row::field"`. What a person types is kept in the browser and exported
through the page's **Create JSON** button. That is deliberate — the record
belongs to the person who gathered it, and the page works with no server.

The resilience page does not use this file at all. It is rendered from an API and
is described separately; see the City Latte repository's
`docs/resilience-handoff.md`.
