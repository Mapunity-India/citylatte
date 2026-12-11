# The resilience page: the contract with the Mapunity session

The Bengaluru South resilience page is **not written here**. It is built in another session, from
`Mapunity-India/resilience`, and merged into City Latte's shell by `tools/sync_resilience.py`.

The rule between the two: **identical between the header and the footer.** City Latte supplies the
header (eyebrow, title, gold-and-red band, mark) and the footer (`shared-footer-city.js`). Everything
between them is Mapunity's, untouched.

## What the merge needs from `cities.html`

- **Self-contained** — styles in a `<style>` block, data and scripts inline. No separate assets.
- **`<div class="wrap">`** around the content, and the suite's own **`<header class="header">`**,
  which is what gets replaced by City Latte's header.
- A **`</style>`** and a **`</body>`**, which is where the shell's CSS and the footer go.

Everything else can change freely. If one of those anchors moves, the merge fails loudly rather than
writing a broken page — tell the CL session and the tool is adjusted.

## Syncing

    python3 tools/sync_resilience.py path/to/cities.html          # merge and write
    python3 tools/sync_resilience.py path/to/cities.html --check   # exit 1 if the page is behind
    python3 tools/sync_resilience.py --repo                        # pull from GitHub, then merge
    python3 tools/sync_resilience.py --state                       # what was last synced

The receipt, `karnataka/ulbs/bengaluru-south/resilience.sync.json`, records the upstream hash and the
time, so either session can see what the other last delivered.

## The page moves three times a day

Roughly 07:30, 12:30 and 17:30 IST. A hand-run sync is therefore always behind, and the parts that
stale first — the standing trigger, the air-quality readings, the reservoir levels — are the parts the
page exists to show.

## The platform stays Mapunity's

The resilience platform is Mapunity's work, and City Latte does not re-present its data. So the
integration is **framing, not absorption**: City Latte shows the live page and says whose it is; it
does not redraw the trigger state, the readings or the reservoir levels in its own type.

## The one thing that would end the sync problem

**An embed mode.** `?embed=1` rendering the body only — no header, no footer, no outer padding — plus
a `postMessage` of its content height so the frame sizes itself. The page can then be framed and stays
live, with no sync at all, and Mapunity remains the publisher.

A JSON endpoint was considered and set aside for that reason: it would move the presentation of
Mapunity's work into City Latte, which is not the intent.

Until one of those exists, the merged snapshot in this repository is the record, and it is correct as
of its last sync.

## Status: the embed is live (11 December 2026)

`?embed=1` is in place upstream. `karnataka/ulbs/bengaluru-south/resilience-live.html` frames it,
the height message is received and the frame follows the content when the trigger tabs change — all
verified in a browser. The hub card points at the live page; `resilience.html` remains as the record
of the last merge.

The frame carries no border and sits on the page's own cream, so there is no seam between it and the
page. The embedded page credits Mapunity itself; the credit line under the frame says City Latte does
not redraw the numbers.
