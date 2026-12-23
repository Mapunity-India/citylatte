# Governance Suite — Project README

> **This is the suite's memory from before the split, kept as the record.** It
> describes the whole governance suite — districts, missions, Re Gen, Public AI and
> the cities — as one tree, and its counts and page paths are those of that tree.
> City Latte is now a cities-only repository, and **`docs/HANDOFF.md` is the file to
> read first in a new session**; `README-split.md` says what is here. Nothing in
> this file is a description of the tree you are standing in.
>
> It is kept rather than deleted because it is the only copy of the suite's
> reasoning, and District Mocha does not carry it. The pages it describes that are
> not here live in `appinmahesh/districtmocha`.

> **Delivered copies are self-contained.** The preview panel resolves no relative
> paths, so an `<img src="logos/dmocha.jpg">` shows as a broken link there and he
> cannot judge a header until the page is uploaded somewhere. `deliver.py` therefore
> rewrites every local image to a data URI **in the delivered copy only** — the file
> in the tree keeps its ordinary `src`, so the suite stays lean and one logo change
> still updates all 451 pages that use it. Never inline images in the tree itself.

> **STANDING RULE — when he asks for a file, put the FILE in the panel. Every time.**
> He has said this ten times or more. The panel has no search and fills with files, so he cannot
> hunt for one; when he says "show me X", "render it" or "send me X", he wants that file in front of
> him **even if nothing in it has changed since the last delivery**. Never answer with a screenshot,
> never with a description, never with "it is already there". Use `python3 deliver.py <path>` — it
> refreshes the register's build stamp to the current IST time and copies the file to
> `/scratch/output` under its tree name, so every delivery is a distinct file he can spot and date.
> If it does not appear, he will say so; that is the only signal available, because nothing in the
> toolset reports on the panel. Do not explain the mechanism to him — just deliver.

> **STANDING RULE — junction lists run north to south, then west to east.**
> Any list of junctions — a road page, a dashboard, an export — is ordered by
> latitude descending (north first) and, within that, longitude ascending (west
> first), **whenever the junctions carry a coordinate**, verified or not. A
> junction without one cannot be placed, so it follows at the end in register
> order rather than being interleaved on a guess. Implemented in
> `build_road.py`'s `road_order()`; the junctions register itself is exempt — it
> keeps its stable order with new rows at the bottom (see below) — unless Ashwin
> says otherwise.

> **STANDING RULE — show pages in the chat as ONE image at a time.** When Ashwin asks to see a
> page, render it with Chromium and post a **single** screenshot in the reply. Posting several
> slices in one `view_image` call does not reach him — he sees nothing, and the page looks unseen
> even though the images were generated. If a page is too tall for one image, render at a narrower
> width so it fits, rather than splitting it. **A page must also be shown as it currently stands**:
> rendering, then editing, then rendering again is not "showing him the page" — he sees only the
> second one and cannot tell what changed.

> **STANDING RULE — when Ashwin asks for a file, deliver it under the name it has in the tree.**
> Copy it straight to `/scratch/output/<name-as-in-tree>` — `index.html`, `map.html`,
> `playgrounds.html` — not a prefixed name like `bengaluru-south-index.html`. Re-saving a file
> under a *new* name is what makes it appear in the chat again; re-saving identical bytes under
> the *same* name is deduplicated and never surfaces, which is what caused the confusion over the
> index. Do not explain the mechanism at him — just send the file under its own name.

> **STANDING RULE — the other four corporations mirror South, file for file.** Bengaluru
> Central, East, North and West are to be presented exactly as South is. **Do not create a file
> for them that has no counterpart in South** — ask first. South's shape is the template:
> `index.html`, `wards.html`, `map.html`, `budget.html`, `works/`, `schemes/`,
> `standards.html`, `climate.html`, `review.html`, `campaigns.html`, `projects.html` and
> `assets/` with its registers. Anything else needs Ashwin's agreement.

> **Junction metrics — UTCL has been split.** The old "Utilities and Clutter" square is gone.
> **UTIL** now means *utilities placed without obstruction* — the agency-owned item, BESCOM,
> BWSSB or a telco, which is an ask rather than a campaign job. **DBCL** is new: *debris and
> clutter*, covering unauthorised posters, hoardings and dumped material, which is the
> corporation's own crew and a truck. **CLEAN** is unchanged. Junctions therefore carry 19
> squares, not 18, and the old `::utcl` key was renamed `::util` in place so its recorded states
> carried over. The campaign's own-staff list is now: CLEAN, DBCL, LSCP, SIGN, RM, RSF, DRN, RUB,
> M-REF.

> **Junction metric — DRN means desilting only.** The legend reads "Drain desilting", not
> "Drainage". Building a drain is a different job and will live in the Storm Drains register when
> that is built. Do not stretch DRN to cover construction.

> **Street lighting and bus shelters are the corporation's own.** In Bengaluru, LGHT and BUS are
> not another agency's responsibility — both sit with the corporation. So neither carries the
> "agency" flag that BWSSB, BESCOM and BMRCL work does. LGHT still needs material and a crew, so
> it is a works item rather than a days-long clean-up, but the city cannot pass it off.

> **STANDING RULE — the notified source wins.** Where a notified or official source
> exists for a name, a boundary, a number or a date, the suite takes it verbatim and
> does not substitute a friendlier or more familiar version. Ward names and boundaries
> come from the **GBA 2025 delimitation** (369 wards, notified 19 Nov 2025, renamed
> 1 Dec 2025) — S.G Palya, J.P Nagar, Kane Muneshwara Ward and Iblur are correct even
> where a campaign or a habit says otherwise. When a source and the suite disagree,
> the source is right and the suite is edited.

> **STANDING RULE — do NOT build or deliver zip files unless Ashwin explicitly
> asks for one.** Make edits in the working tree and hand over the individual
> file(s) involved; cut a version zip only on request.

## What this project is

A suite of static HTML pages forming an **India District Development
Dashboard** — district-level development/governance review pages organised by
state, plus state dashboards and an all-India index page. Built by Ashwin
Mahesh. Pages are self-contained; a small `shared-footer.js` and a `logos/`
folder provide shared branding (logos include dmocha.jpg, citylatte.png,
gramkaapi.png).

## Guiding vision

The suite exists to serve two goals. They come from the project's founding
proposal, *Public AI — Harnessing Artificial Intelligence for Governance
Dashboards + Officer Agents*, which frames a dual governance crisis: citizens
have almost no visibility into governmental processes, and officers struggle
with information overload, steep learning curves, and little access to what
their peers have learned.

1. **Public dashboards — governance transparent to citizens.** Aggregate
   scattered government data into digestible form, so citizens can track
   district development, monitor grievance resolution and engage with local
   governance. The proposal is explicit that citizens should also be able to
   build their own monitoring on top of what is public, adding local context
   and knowledge that agents cannot gather.
2. **Officer AI agents — governance effective internally.** Role-specific
   agents, reachable through a mobile app in each officer's own language,
   giving daily and weekly summaries, peer comparisons within the state and
   across India, task assistance (evaluating contracts, developing SOPs,
   identifying training needs), qualitative insight from peer officers about
   what worked, and behavioural nudges when performance slips — with
   multilingual access so officers can learn across states.

The proposal's own illustration is a District Magistrate in Kalaburagi solving
a water crisis with no easy way to know that her counterpart in Raichur faced
the same problem the year before. Karnataka alone has 31 districts, 227 taluks,
hundreds of urban local bodies and thousands of gram panchayats.

**Where the suite stands.** Everything built so far serves goal 1: the
state → district → corporation hierarchy, the district dashboards, the
corporation hubs, the asset registers (roads, lakes, parks, junctions, signals,
metro, air quality), the works and schemes registers, the budgets, and the
road-works SOP — every record traceable back to a source document, and pages
a citizen can edit to add local knowledge and export as JSON.

Goal 2 is untouched: there is no officer-facing agent, no peer benchmarking, no
multilingual assistant. Two properties of the current design matter for it,
though — the registers are browser-editable and export as JSON, so they are
machine-readable for an agent; and the records carry Kannada alongside English,
which is what a multilingual assistant needs.

**Anything added from here should be judged against both goals** — the second
one especially: data no officer can query, or that is not traceable to a
source, serves neither.

## Where we are — 30 October 2026

> A snapshot, kept as it was written. **Everything after it is in the release log
> below**: v126 to v162 in *Current version*, the earlier releases in *Version
> history*, and every individual change since 10 November 2026 in `changelog.json`.
> The 10 November deadline named in the next paragraph has passed.

**Deadline: a full Bengaluru South corporation dashboard for the Minister and the
Commissioner on 10 November 2026 or earlier.** Everything below is aimed at that.

**Every hub now opens with the map panel.** The five Bengaluru corporations have
their OSM boundary drawn; the other seven — Belagavi, Hubballi-Dharwad, Kalaburagi,
Mangaluru, Mysuru, Raichur, Udupi — have the zoom-12 hint with the city centre
ringed, because **OSM has no boundary polygon for any of them**: "Belagavi City
Corporation" resolves to an 80 m building footprint, "Raichur City Corporation" to a
power plant in Yelahanka, and the rest to points or lines. `build_city_hint.py` builds
those seven from the city centre. A drawn outline for them would be invention.

**Udupi added as a twelfth hub** (`karnataka/ulbs/udupi/index.html`). It is a **City
Municipal Council**, not a corporation — the district site lists it as the district's
one CMC, and an upgrade to corporation is proposed but not notified. The page follows
the hub pattern: map panel, then six cards, then the asset cards, **every one marked
"Not yet built"** and no link pointing anywhere, because nothing exists for Udupi yet.
Its body text says "the city", never "corporation".

**No boundary for Udupi.** OSM has the town as a point and the district as a
MultiPolygon, but no polygon for the CMC area, so the panel shows the zoom-12 hint
with the town centre ringed and no outline. A drawn boundary there would have been
invented.

**Create JSON sits under the rule, and the instructions are gone.** Every register
and road page now carries the button as a **black pill, right-aligned, immediately
below the hero's gold-and-red rule** — one consistent position rather than a corner of
a toolbar. On the road pages it disappears entirely on tabs that have nothing to
export (`.exportbar:has(#tb-export[style*="display: none"])` collapses the empty bar).

**Every "Click a cell … changes save in this browser" line is deleted** — 64 of them
across the corporation pages. Ashwin's reasoning: that is worth saying once, aloud, to
a person; it should not live forever in a file. The registers now open on their
counts and their tables with no instructional prose at all.

**Wording is the other lever.** Rather than agonising over city versus corporation,
Ashwin's rule is to say less: the wards pages have dropped their standfirst
("The city's 72 wards, in ward-number order … blank fields for the city to fill"),
which removes both the awkward sentence and the need to name anyone. The page now
opens on the summary strip — 72 wards, area, road length, schools — and the table
beneath it. **When the framing is hard, delete the sentence rather than choose a
word for it.**

### "Corporation" is gone from the corporation pages (v117)

Ashwin's call: everywhere the word described the platform's unit, it now says
**city** — with the understanding that "city" means *the incorporated city*. 152 files
changed, 407 prose mentions replaced in the first pass and the rest after: card notes
("every work on the city's assets"), section intros ("what the city owns and
maintains"), eyebrows ("Bengaluru South · Major Roads"), budget line items ("city
assets", "city limits", "city buildings"), and the aria-labels. The three generators
(`build_road.py`, `build_lakes.py`, `build_project.py`) were changed too, so a rebuild
cannot bring the word back.

**Where it survives, deliberately**: the statutory name on the district pages'
hub listings ("Belagavi City Corporation", "Mangaluru City Corporation"), factual
statements about a place's standing ("Davanagere city is a full municipal
corporation", "City Corporation Status"), a revenue line reading "Municipal
Corporation — 15%", and the bank name "Canara, Syndicate, Corporation and Vijaya
Bank". Those name real things; changing them would be wrong.

Watch for **"city city"** artefacts when doing this again — three appeared where the
original read "North City Corporation office" and "owned by the corporation city".
They are repaired, but a bulk replace of this kind needs that check.

**The eleven ULB indexes are titled by place, not by body.** "City Corporation" and
"Municipal Corporation" came off both the browser `<title>` and the `<h1>`: the pages
read **Bengaluru South**, **Belagavi**, **Hubballi-Dharwad**, **Mysuru** and so on.
The reason is the one Ashwin gave: the platform is a citizen's, and a title naming the
corporation borrows authority it doesn't have. The word survives where it names the
body in fact — source lines, the district pages' hub listings, and the card
descriptions ("every work on the corporation's assets"), which still say it.

**All five Bengaluru corporation indexes now open with the map.** The four others
(Central, East, North, West) were brought to South's pattern: a 1260px frame, the
boundary panel on the left with its own zoom-12 hint, and the cards four across to
its right (four then two, since those hubs have six cards not eight). Each
corporation's boundary came from OSM by name — all four resolve as polygons — and
`build_ulb_map.py` builds the hint and SVG for each. Their asset cards still read
"Not yet built", which is true: only South has registers.

**The South index opens with the map.** The top row is a two-column block: a small
**SVG of the corporation boundary** on the left — filled pale red, with the located
lakes and junctions as faint dots — and the eight cards four across and two deep to
its right. Under it sits the city hint at **zoom 12 over a box 42% wider than the corporation
on every side**, so the outline sits inside a view of the region rather than filling
the frame — Bommanahalli, Anekal and the city centre are visible around it. The
raster is **inside the SVG** as an `<image>` element sharing the same projection as
the boundary and dots, which is what keeps the streets and the outline in register;
a CSS background could not, because `cover` crops it.

The SVG **fills the card and crops** — `preserveAspectRatio="xMidYMid slice"` on a
box inset to the card's edges — so the streets run edge to edge and the boundary
sits in the middle of them. The whole region is no longer visible in the frame, which
is the point: crop and resize, never zoom, so the streets stay in register with the
outline. No caption — the card is the map, and it links to `map.html`.

It is **embedded as a base64 data URI**, not linked. A relative `assets/city-hint.jpg` looked right in the tree and rendered
white everywhere else, because a single page dropped into a folder without its
`assets/` directory has no image. The suite's rule is that pages are
self-contained; this one now is, at the cost of about 68 KB of base64.
(`assets/city-hint.jpg` is kept in the tree as the source for the data URI.)

The image itself: **ESRI World Street Map** tiles at zoom 13,
stitched, cropped to the corporation's bounding box, desaturated and faded to about
half, so the streets, the airport and the lakes read as a faint suggestion rather
than a map competing with the boundary. A white veil at 42% sits over it. Both the
SVG and the JPEG are local, so the panel needs no network.

The map is an inline SVG (about 14 KB, no tiles, no network) and links to
`map.html`. Below 820px it stacks above the cards.

**One page width, and it is now the district width.** Every page under every
`ulbs/` folder — all 358 city pages, not only the ones whose eyebrow says City
Latte — is framed at **1190px**, the same as the district pages. They were 1260px
until 22 November 2026, when Ashwin asked for the two families to match; the city
pages had themselves been unified at 1260 from four widths (980, 1190, 1260, 1420),
and the five `review.html` pages once ran full-bleed with no frame at all. The
change was made in place in each page's stylesheet (`.page` and, where the footer
carried its own frame, `.footer`): **358 `.page` rules and 136 `.footer` rules**,
no other rule touched, and the 121 remaining `1260` strings under `ulbs/` are
coordinates. The junction tables were the only thing that might have needed the
extra 70px — they do not: no table declares a `min-width` near the 1142px of
usable width, and the register carries `overflow-x` wrappers anyway.
`build_lakes.py` used to write 1260 into every lakes page it rebuilt; it is not in
the tree, so if it is ever re-created it must be changed to 1190 first or a rebuild
will put the city pages back out of step.

### No more 2011 as the present (v119 policy)

Ashwin's rule: **the census is too old to be quoted as a current figure.** Serious readers
now discount it. So:

- **Card text never says "census 2011".** The sweep removed 111 delta-line references
  across 61 pages; footers now say "2011 base counts" where provenance needs it, and the
  word census appears nowhere except the unrelated *tree census* in Bengaluru's works.
- **Where a figure was a raw 2011 count, it is now a projection** with its method named on
  the card: Lucknow 56.4 L (2026 projection, damped from the last two decades), Anantapur
  26.5 L, Bhubaneswar 12.7 L inside Khordha's 25.5 L.
- **Where a figure exists only from 2011 and cannot be projected honestly — literacy, sex
  ratio — it comes off the card** rather than being shown undated. Anantapur's literacy
  card became per capita income; Lucknow's sex ratio and decadal-growth cards became
  corporation area, annexed villages and wards.

**The rule is Karnataka's gold-and-red only in Karnataka; everywhere else it is the tricolour.**
The gold/red band had leaked onto **140 pages outside the state** — every non-Karnataka ULB hub
(which uses `.hero::after`) and the Andhra, Bihar, Maharashtra and Uttarakhand district pages.
All now carry the tricolour: `#E88B1A` over `#1F7A33` with the translucent white between, at
4px bands instead of 5px. Karnataka's own 213 pages kept gold/red until **22 November 2026**,
when Ashwin asked for the same three-band treatment in the state's own two colours.

**Karnataka's band is now three bands too, in gold and red.** The two-tone rule
(`height:5px; border-top:5px solid #E9B422; background:#B3212D`) is gone from every page in
`karnataka/` — 265 pages, 446 rules — and each one now reads
`height:2px; border-top:4px solid #E9B422; border-bottom:4px solid #B3212D;
background:rgba(0,0,0,0.12)`, which is the tricolour's geometry with `#E9B422` where the
saffron sat and `#B3212D` where the green did. The middle translucent stripe is the same
`rgba(0,0,0,0.12)` as everywhere else, so **only the two colours differ, as asked**. Nothing
moved: the old band was 5px + 5px and the new one is 4 + 2 + 4, **10px either way**, so header
padding, the 19px of clear space under the mark, and the `band10` check in
`verify_changelog.py` are all untouched. Three shapes were converted:

- `.hero::after` and `.header::after` (the rule under the header) — 265 rules, 4 / 2 / 4
- `.footer::before` (the strip at the top of the footer) — 93 rules, 2 / 2 / 2, from 3 + 3
- `.kpi::before` and `.kpi-grid::before` (panchayat KPI cards) — 88 rules, and these keep
  `height:5px` because that is what the other states' KPI strips use

The colours elsewhere in the pages — the gold tab at rest, the red active tab, the
`ongoing` square, the tab pills — are **not** the band and were left alone.
`karnataka/panchayats/raichur-zp.html` has no header band at all (a different layout) and was
not given one.

**The rule under the header sits with equal air above and below, on every page.** The real
cause was `align-items:center` on the header: with a tall logo and a title that wraps at
narrow widths, the text block floated in the middle and the gap to the rule changed with the
viewport — 35px at 1400px wide, 8px at 1100px. **Bottom-aligning the header contents**
(`align-items:flex-end`) plus 34px bottom padding pins the gap regardless of wrapping or logo
height: **27px above, 27px below** on Puri, Kalaburagi, Thrissur, Salem — the same at 1400 and
1100px. Pages with the map row get their spacing from `.toprow3`, the rest from `.grid`. Hub
pages (`.hero`) measure 32/35 and were left alone.

**The India map is drawn from LGD boundaries, not a raster basemap.** Ashwin's call, and the
right one: the tiles carried foreign labels and de facto lines, and no amount of overlaying
fixed that. `india.html` now draws **all 36 states and UTs** as vector polygons from
**Bharatlas / India Geodata** — layer `lgd_states` (LGD 2024), decoded from
`docs/maps/data/states.topo.json` (295 KB) — which is *India-correct by construction*: full
Jammu & Kashmir and Ladakh, the Aksai Chin claim, and all of Arunachal Pradesh. The selected state fills **green** (`#1F7A33`, the flag green), the other covered states
**light saffron** (`#E88B1A` at 38%), and the rest are beige and inert. A thick stroke drawn behind
the state group gives one clean national outline, and the internal borders sit on top as thin
white lines. The projection is built from the **geometry's own bounding box with a 1.8% margin
on all four sides**, so Kashmir and Kanyakumari sit the same distance from the card's edges —
an earlier bbox guessed at 6.5-37.3 N left the landmass touching the top. No basemap, no foreign labels, no external requests.

Source: `github.com/yashveeeeeeer/india-geodata` (CC0/CC-BY, LGD). The sandbox cannot reach
`bharatlas.com` or its R2 bucket directly — `web_get_contents` can read the API, and raw
GitHub serves the same layers.

**The India map draws the national boundary as India claims it.** The basemap alone could not
show where the country ends, and a de facto outline would be the wrong thing to publish: the
government is sensitive about this. `india.html` now draws a **national outline from the
DataMeet composite boundary** (`Country/india-composite.geojson`), which follows the Survey of
India's official depiction — including the whole of Jammu & Kashmir and Ladakh — over a
washed-out basemap, with the covered states filled in red on top and a note under the map
saying whose depiction it is. Keep that source if the map is ever rebuilt: OSM/Nominatim
boundaries are de facto and will not match the official claim.

**Every name in the city list is an actual ULB.** Checked against the official ULB lists rather
than inferred from district headquarters:

- **Meghalaya** — municipal boards: Shillong, Jowai, Tura, Williamnagar, Resubelpara, Baghmara;
  town committees: Nongstoin, Nongpoh, Mairang. **Khliehriat, Mawkyrwat and Ampati are minor
  towns with no ULB at all**, so they are out of the list (their district pages still carry a
  City Latte card pointing at a placeholder hub — to be removed).
- **Kerala** — Idukki's hub is **Thodupuzha** (a municipality), not Painavu, which is only the
  district's administrative headquarters; Ernakulam's is **Kochi**, the corporation.
- **Odisha** — Paralakhemundi, Chhatrapur, Phulbani, Bhawanipatna and Baripada are all
  municipalities/NACs, so those renames stand.

**Cities in the city list are cities, not districts.** The bulk hub build named hubs after
districts, so the list carried entries like *Bengaluru Rural* — a district with no city of that
name. Corrected: **23 hubs renamed to their headquarters town** (Kodagu → Madikeri, Vijayanagara
→ Hosapete, Gajapati → Paralakhemundi, **Ernakulam → Kochi**, all twelve Meghalaya districts → Shillong, Tura, Jowai
and so on, North Goa → Panaji, Idukki → **Thodupuzha** (not Painavu — see below), Wayanad → Kalpetta), and **two dropped from
the list** — `bengaluru-rural` (no city) and `ntr` (a duplicate of Vijayawada). The folder names
are unchanged, so every district page's City Latte link still resolves; only the displayed name
and the hub page's own title changed. 163 cities.

**The seven state pages are out of the root, in `archive/states/`.** `goa.html`, `karnataka.html`,
`kerala.html`, `meghalaya.html`, `odisha.html`, `punjab.html` and `tamilnadu.html` had no inbound
links from anywhere once `india.html` took over navigation. They are not empty, though: each
carries a **state baseline** (per capita income, GSDP, HDI, literacy, projected population) and a
ranked district snapshot that nothing else in the suite reproduces. Moved rather than deleted so
the data can be linked or lifted later. The other five states never had a state page.

**A one-sentence instruction sits at the foot of the cities card**, pinned below the scrolling
list so it stays visible: *"Click on any state on the map to list the districts for which we
have built pages, and click on any district name to get the cities for which we have built
pages."*

**Ward One is a live campaign from 1 November 2026, covering twelve wards.** Ashwin named them:
Subramanyapura, Yelachenahalli, Vasanthapura, SG Palya, JP Nagar, Abdul Kalam Nagar, Jayanagar
East, Kadirenahalli, HSR Layout, Kanemuneshwara Temple, Ibbaluru, Bilekahalli — which map to
wards 51, 46, 48, 22, 14, 10, 11, 2, 72, 5, 70 and 60 in the South register. Together they are
**23.11 sq km and 642.9 km of road**. The page reads its figures from the wards register rather
than restating them. **Four ward names were changed in the register** to match the campaign's
spelling, so there is one name per ward and no dual display: S.G Palya → **SG Palya**, J.P Nagar
→ **JP Nagar**, Kane Muneshwara Ward → **Kanemuneshwara Temple**, Iblur → **Ibbaluru** — in both
`wards.html` and the ward layer in `map.html`. **The parks register is filled from the BBMP KGIS park map.** `assets/parks.html` now holds **198
rows** — every BBMP park point inside the notified South boundary — 52 of them in the twelve
Ward One wards. The source carries **no names** (`Data_ParksName` is empty for all 887 citywide)
and its ward-ID column is corrupted, so each row is labelled by its KGIS code (`PR0513` and so
on) with the full code and the ward in the tooltip. Area, note and history are left for filling.
Coordinates are parsed and held in `south_parks.json` if a location column is wanted later.

**A roads KML is expected from Ashwin (flagged 1 Nov 2026, "a day or two").** When it arrives it
replaces the current workaround where a road is placed by the junctions tagged to it — the road
register holds no polylines, only named segments in free text, so roads cannot be tested against
ward boundaries. With real geometry the arterial list on the campaign page becomes reliable, and
roads can be clipped to wards like the junctions already are.

> **STANDING RULE — the Create JSON pill appears only on tabs that can be edited.** A tab with
> nothing editable has no export button and no status line. Implemented as a small standalone
> script at the foot of every tabbed register (55 files: lakes, junctions, roads, metro, parks and
> all 48 road pages), which tests the visible panel for an editable control and shows or hides the
> bar accordingly. Read-only tabs in the suite are now: Map everywhere, the Parks tab, and metro's
> five line tabs.

> **Roads are split: Major Roads now, ward-level files later.** `assets/roads.html` was renamed
> `assets/major-roads.html` — the page was already titled Major Roads, only the filename lagged. It
> holds arterials, arterial links, collectors and elevated roads, 48 roads with their own pages.
> **Smaller roads will not live here**: they get a file per ward, held by that ward's official, with
> only aggregate figures fed up to this site. Do not add minor roads to the major register.

> **STANDING RULE — legends state the good outcome, never the problem.** A green square means the
> thing is now right, so the legend must name what is right, not what is wrong. DBCL is not "debris
> and clutter", it is "free of debris, posters and hoardings"; RSF is "surface sound, no patching
> needed"; UTIL is "utilities clear of the carriageway and footpath". Apply this to every new
> metric, and re-check old ones when a legend is touched.

> **STANDING RULE — counters and the Create JSON pill share one row, counters first.** The gap
> from that row to the tabs is **18px in every register** (`.tabbar{margin:18px 0 18px}`, and
> `18px 0 0` for metro's `.tabs`), with 16px above the bar. Metro's pill was left without its
> label by the earlier splice and has been rebuilt. `roads.html` and `metro.html` still carry no
> counter pills — neither uses `.imp` squares, so there is nothing for a tally to count. The status
> line sits left, the four counter pills and the black pill sit right, all on the same line at the
> top of every register. Implemented in all 55 tabbed files by folding the old `.toolbar` block
> into `.exportbar`. Do not put the counters on a line of their own.


**Edit lesson — splice by match, not by stale index.** Folding `.toolbar` into `.exportbar` across
55 files corrupted 48 of them: the code found the toolbar's offsets, then inserted a longer block
earlier in the string, and removed the toolbar using offsets that had already shifted. The result
cut the export bar in half and dropped the Create JSON button. It was caught only by opening a
road page and seeing no pill. **Rule: after any insertion, re-find the next anchor by pattern, or
do the removals before the insertions — never reuse an index taken before a splice.**

**Every asset tab has its own legend.** A small pill at the top right of each of the five asset
tabs opens a modal with that asset's column meanings — the same words the registers use — and the
four-state colour key along the bottom. Metro's legend carries the extra line explaining that a
tick means the connection exists and an empty box means it does not or has not been surveyed.

**Each asset tab shows attributes, not records.** Every row carries the asset's own check-squares
in their current state, read from the register: parks and playgrounds FENC/WALK/TOIL; junctions
the 13 engineering and 5 other-improvement columns; lakes the 8 water and 6 access columns; metro
its 7 multimodal and station columns. Read-only, coloured as the registers colour them —
terracotta needed, yellow ongoing, green done, grey not needed. Metro is the exception: it stores
its facilities as checkboxes rather than states, so a tick shows as a green square and an unticked
box as an empty outline.

**The campaign page is one row of seven tabs.** Map, Wards, Parks, Playgrounds, Junctions, Lakes,
Metro stations — the suite's own tab component, gold `#E9B422` at rest and Karnataka red `#B3212D`
when active, so it matches lakes and junctions exactly rather than the dark pills I first used.
The facts strip stays above the tabs; every panel is read-only.

**The campaign page lists its assets on five tabs.** Parks 52, Playgrounds 18, Junctions 11,
Lakes 7, Metro stations 4 — every asset whose recorded position falls inside the twelve wards,
read from the registers, each tab a table of name, ward and coordinates. The ward map now uses
**numbered badges with a key underneath** rather than inline names: twelve labels in the Jayanagar
cluster could not be placed without overlapping, and two attempts at collision avoidance still
collided in the render. Numbers cannot.

**Playgrounds is a second asset, built by copying the parks page.** `assets/playgrounds.html` holds
**98 playgrounds inside the South boundary** — the KGIS land-use polygons, taken at their
representative point, with **real areas** (185.6 acres in all) which parks could not have because
its source is points. Same four tabs (Playgrounds, Notes, Map, Manage), same FENC/WALK/TOIL
squares, same one-row counters-then-pill band, same single `::coords` JSON key, and a **change
link plus lat/lon box** on Manage as lakes and junctions have. Names come from **Nominatim** on
each centroid — 70 distinct localities, 47 rows disambiguated with their PG number. Storage key
`playgrounds-v1`. Linked from a new **Playgrounds card** on the city index beside Parks, and from
the map page's quick links.

**Parks now carries three metrics, as the other assets do.** The Parks tab has **FENC, WALK and
TOIL** — fencing, a walking path, a toilet — as the same cycling squares used on lakes and
junctions: terracotta *needed*, yellow *ongoing*, green *done through works*, grey *not needed*.
All 594 squares start at *needed*, nothing is stated in prose, and the toolbar shows the four
counts for whichever tab is on screen. Each square is a key in the JSON (`park-pr0513::fenc`), so
a metric can be set from the export as well as clicked. Parks are therefore no longer a bare list
of names — the shape now matches lakes.

**The Manage tab stacks latitude over longitude and carries delete in its own column.** The two
numbers are **one key in the JSON** — `"park-pr0513::coords": "12.940904, 77.615752"` — exactly
as junctions does it, so a coordinate is corrected by editing the JSON and handing it back, not
by opening a map. Editing the numbers in the page writes back to that same key, and a JSON value
renders into the two stacked cells on load. There is deliberately **no Google Maps link** here:
the point of this tab is the JSON, not the map.
Delete sits in a `rowdel` column of its own with a header, asks before removing and can be
undone for eight seconds. **Layout note:** `table.roads` is `width:auto` in the shared sheet, so
the Manage table needs `width:100%` inline and **id-scoped** column rules — class-scoped ones lose
to the shared `th:nth-child(2)` width and collapse the columns to 40 px.

**The city map carries parks and playgrounds as layers.** `map.html` now has eight layers — city
boundary, wards, lakes, **parks (green, 198)**, **playgrounds (violet, 98)**, junctions, air,
metro — each a checkbox with a count, and both new ones link through to their registers. Points,
not polygons: the map plots a dot per asset. `DATA` gained `parks` and `playgrounds` arrays of
`[name, lat, lon]`.

**Parks has a Map tab.** Pins, not polygons — the BBMP source is 887 point placemarks, so a
centroid *is* the record and there is nothing to draw as a shape. Each pin carries the park's
name and coordinates and takes its label from the Manage tab at the time the map opens, so a
rename moves the pin's tooltip. The city boundary and the 72 notified wards sit underneath for
context. Leaflet from unpkg with Esri tiles and an OSM fallback, exactly as lakes does it —
**both the Leaflet CSS and JS are needed**; omitting the CSS leaves the tiles scattered outside
the container. `parks.html` is now 442 KB, mostly the embedded ward geometry.

**Park names are seeded from OpenStreetMap, not invented.** All 198 parks were reverse-geocoded
through **Nominatim** (zoom 16, one request a second, User-Agent naming the project) and each row
now carries the locality OSM puts it in — "Koramangala 8th Block, Adugodi", "Sector 7, HSR
Layout". There are **116 distinct localities**; where one repeats, the KGIS number is appended so
the row stays findable (**124 of 198 rows** are disambiguated this way). No blanks, no failed
lookups. The KGIS code stays in the tooltip. **This is a starting point for Ashwin to edit on the
Manage tab, not an authority** — OSM is a community source, so under the notified-source rule it
yields to any official naming when one appears. Raw lookups are cached in `park_localities.json`
and the composed names in `park_names.json`.

**The parks register now follows the suite's tab pattern.** `assets/parks.html` has three tabs —
**Parks** (name + area), **Notes** (current note + history, one line per park) and **Manage**
(name editable, location with a Google Maps link and a lat/lon box, and delete with an
eight-second undo). Names are editable **only on Manage**, and the registers mirror them live via
`data-mirror`, so a rename travels to both other tabs. Edits and deletions export as JSON from
the black Create JSON pill and are folded back in by the agent, as with junctions, lakes and
roads. Storage key is `parks-v2` — the old `parks-v1` edits are deliberately not carried over.

**Playgrounds are held separate, by Ashwin's call.** The `blr_playgrounds` KML has 728 polygons
citywide, **98 inside South and 18 in the campaign wards**. They are parsed and ready but have
no page — South has no counterpart for them, and none was created.

**All five corporations have a `map.html`, on South's model.** The four were built by taking
South's page and removing what they have no data for — the lakes, junctions, air and metro layers
and the quick links — leaving the **boundary and ward layers** over the Esri tiles. Geometry is
simplified to 0.00004° (about 4 m) to keep the files light: Central 306 KB, East 301, North 281,
West 427, against South's 472 which carries its asset layers too. Each corporation's index map
card, previously a dead `href="#"`, now opens its `map.html`. **The four earlier `wards-map.html`
files were deleted** — they had no counterpart in South, which is now a standing rule.

**All five corporations now have a ward map drawn from the notified KML.** South's is the full
`map.html`; the other four got `wards-map.html` — Central 63 wards, East 50, North 72, West 112 —
each linked from its own wards register. The KML is `/scratch/input/1c5bbd4e-…kml`; the parsed
geometry is cached as `gba_all_simp.json` (simplified to 0.00012°, about 13 m).

**West's ward register does not match the notification.** It holds **111 wards against the KML's
112** — Hosakerehalli is missing — and **28 names differ**, some spelling (Goraguntepalaya vs
Goraguntepalya, Da.ra Bendre vs Da.ra. Bendre Ward) and some substantive (register 25 is
Hegganahalli where the KML says Vinayaka Layout). Central, East, North and South all match their
counts exactly. **West needs reconciling against the notified list before its register can be
trusted.**

**The ward layer is now the GBA 2025 delimitation itself.** Ashwin supplied the notified KML
(369 wards, 19 Nov 2025). Its **South corporation holds exactly 72 wards with the same numbers
and names as our register** — so this was never a re-keying job — and every ward's KML area
matches the register within 20%, which confirms the register was built from this delimitation.
The 72 polygons replaced the OSM-derived ones in `map.html`, and the **corporation boundary is now
derived as their union** rather than carried from OSM — the two now agree to 0.0000 sq km, where
they previously differed by 0.14 sq km of slivers: **layer overlap is now 0.00 sq km**,
down from 4.43 and then 0.53. The campaign map and the junction count were rebuilt on it and
**still give 11**, independently confirming the hand repair below.

**Notified spellings are S.G Palya, J.P Nagar, Kane Muneshwara Ward and Iblur**, which is what
the register originally carried. It was briefly changed to the campaign's spellings and has been
reverted; the campaign page now uses the notified names too.

**HSR Layout's ward polygon was wrong, and is now repaired.** It measured **6.74 sq km against
2.66 in the register** — 2.53x too large, and the only ward of 72 out of line by more than 35%.
It was swallowing Ibbaluru (1.89 sq km), Agara (1.39) and Jakkasandra (0.55), which is why the
two appeared to sit on top of each other. Fixed by subtracting the other 71 wards from it, which
leaves **2.84 sq km** — near the register figure. Overlap across the whole layer fell from
**4.43 to 0.53 sq km**. The repair is in `map.html`'s ward layer; the register's area figures were
not touched. Watch for this when the layer is next regenerated.

**Eleven of the register's junctions fall inside the campaign wards.** Point-in-polygon against
the ward layer in `map.html`, using the 47 located junctions: JP Nagar 3, HSR Layout 3,
Bilekahalli 3, HSR Layout 1, Ibbaluru 1, Yelachenahalli 1, Vasanthapura 1, SG Palya 1
(Dairy Circle), and none in the other six. **Agara junction (ORR) moved out of the count** when
HSR's polygon was corrected — it belongs to Agara ward, which is not in the campaign. Nine junctions still have no coordinate. The page carries the count in its top row
and a **map panel** — the twelve wards filled inside the corporation boundary, dark dots for the
junctions inside them, pale dots for the rest.

**What the campaign does is not recorded** — no purpose,
targets or works have been invented to fill it.

**Hub maps: published hubs get a light one, shells get none.** The 154 unpublished hubs now
show a plain "map to come" panel instead of an embedded basemap, and the eleven published ones
were recompressed to 480px at quality 70. Embedded image data across the suite fell from
**9.9 MB to 2.3 MB**, and total HTML from 23.0 MB to about 15 MB. This is why v119's zip was
11.6 MB against v118's 3.8 MB: base64 JPEG does not compress, so every embedded map added its
full size to the archive. The district map panels (22 pages, 1.9 MB) were left alone.

**Pune district carries two ULBs: Pune and Pimpri-Chinchwad.** `maharashtra/ulbs/pimpri-chinchwad/`
was built from the Pune template with its own map panel (a centre ring — OSM has no boundary
polygon for PCMC). It is a starting page like Pune's, every card "Not yet built", and it is
**not in `LISTED`**, so it is reachable from the Pune district page but not yet from the India
page. The district → ULB relation picked it up automatically once the second City Latte card
was added.

**Only published ULBs are reachable from `india.html`.** 148 of the 159 hubs are shells with
nothing behind the index page, so the page carries an explicit **`LISTED` array of hub hrefs**
and shows only those. Currently the eleven Karnataka hubs with registers: Belagavi, the five
Bengaluru corporations, Hubballi-Dharwad, Kalaburagi, Mangaluru, Mysuru and Raichur. Unlisted cities **still appear by name, without the out-link icon** — so the lists show every
city we have and the icon alone marks what opens. The "no city page" line now appears only
when a district genuinely has no ULB at all. **To open a city up, add its href to `LISTED`** — one line, no rebuild.

**Clicking a district filters the cities panel; the link icon opens the page.** The chain is
state → districts → cities: click a state on the map and the district list switches to it;
click a district and the third panel switches to that district's ULBs. Clicking the same state or district a second time **does nothing** — a stray double click must not
throw the lists back to all of India. Verified by driving the page in jsdom: Karnataka 31/35 → Mysuru gives 1 →
Odisha gives 30/30 → Khordha gives Bhubaneswar → Odisha again gives 158/159. **The state
handler had gone missing in an earlier rebuild** — the map was not responding at all; check
that `paths.forEach` exists whenever this script is edited. A district name
is a button — click it and the third panel narrows to **that district's ULBs** (Bengaluru Urban
gives the five corporations, head "5 in this district"), with the district highlighted green;
click again to clear. Every district and city row carries the **outbound-link icon** on the
right (inlined as a data URI, so the page stays self-contained — it began as the suite's
`external-link.png`) — that, and only that, opens the page. City names
are plain text, since a city has nothing further to show.

The district → ULB relation is read from each district page's City Latte card, so it cannot
drift from the pages themselves: `district_ulbs.json` is generated by scraping those links.

**`india.html` is three panels — 4:3:3 — map, districts, cities, all one height.** Left, the India basemap with the 12
covered states outlined and clickable; middle, **158 district dashboards**; right, **165 city
hubs**. Every row is a direct link, tagged with its state code, and clicking a state filters
both lists (clicking it again, or *Show all*, resets). The row is a fixed **478px** (`grid-auto-rows`), the panels are flex columns, and the two
lists scroll inside their own cards, so the three cards end level whatever the map's aspect.
The map SVG fills its card (`width:100%;height:100%`) and the sea rectangle is drawn well
beyond the viewBox, so any letterboxing reads as ocean rather than as empty card.
Replaced the dropdown version at
Ashwin's direction — the lists are the navigation now, the map is the filter. **Karnataka is
selected on load** and both lists open on it. The basemap covers **all of India**
(67.6-97.8 E, 6.4-37.4 N), not just the union of the twelve states, so the country reads as a
country; the covered states are drawn over it in red. The state pages existed only to navigate;
this replaces that job. A basemap of India with the **12 covered states outlined and
clickable**, a **state → district** pair of dropdowns, an Open button, and the district list
for whichever state is chosen. Self-contained: basemap embedded, state outlines simplified to
~98 KB of path data, the whole page 161 KB with no external requests.

Built from `india_data.json` (state → district names and hrefs, generated from the tree) and
`state_polys.json` (Nominatim state boundaries). **State pages are still in the tree** — not
deleted, pending Ashwin's decision; `india.html` no longer links to them.

**Every district page links to at least one City Latte hub.** All **158** district pages now
carry the card, and every link resolves. That required building the hubs the suite did not
have: **165 ULB hubs** exist, up from 28 — the 137 new ones are the standard 16-card
placeholder with a zoom-12 centre-ring map, generated by `mk_hubs.py` from `geo.json`
(Nominatim coordinates cached at 1.05 s intervals, 137 towns). Names default to the district
headquarters; Meghalaya's hubs are named for the district because that is what its pages are
titled. `.grid .card--localgov{grid-column:1 / -1 !important}` had to be added to every page —
the older stylesheets style Role-based Actions but never the City Latte card, so it was
landing in a single column of the six-column grid.

**Every row is three equal columns.** `.toprow3` and `.grid` both use
`grid-template-columns:repeat(3,1fr)` with the same gap, so the map card's right edge sits
exactly over the Strengths card's below it. The top row had been `1.05fr 1fr 1fr` — the map
card 5% wider — and the grid below was a six-column track with two-column spans, which gave
widths a hair off a true third. Both are now forced with `!important` in a final style block
on all 22 district pages, and the wide cards (Roles, City Latte, KDEM) still span the row.

**One inner style for district cards, everywhere.** Every district page in every state uses
`<div class="item"><div class="item__title">…</div><div class="item__desc">…</div></div>` — 158
pages, zero exceptions. The eleven pages built during the twelve-city run used bulleted lists
instead; they were converted to the shared item markup, with a title promoted from the first
clause where a bullet had no bold lead.

**The district card grid is fixed, and nothing else gets a card.** Row 2 is
**Strengths · Challenges · Opportunities**; row 3 is **Goals · Core Programs · Industries**;
then Role-based Actions and the City Latte ULB card, full width. Any other topic — health and
households above all — is **folded into Core Programs** as a *Household baseline (NFHS-5)*
bullet, not given a card of its own. All 22 district pages were checked and now follow this
exactly; eleven of them had to be corrected after I added a stray *Health and households* card.

**The top row's fine print is one line, never two.** Every delta line in a `.toprow3` is
**30 characters or fewer** and carries `white-space:nowrap` with an ellipsis as a backstop,
so it cannot wrap however narrow the card gets. The type is **11px**, one step up from the
10px used elsewhere — the row is the first thing a reader meets and was too small to read.

**NFHS-5 is the replacement source, and the older data stays.** Ashwin's rule: use NFHS
wherever a district factsheet exists, and **keep the older figures rather than dropping
them** — labelled, and left in place to be updated in due course.

- **Data route:** district-level NFHS-5 CSVs at
  `raw.githubusercontent.com/pratapvardhan/NFHS-5/master/district-level/NFHS-5-<CODE>-<State>.csv`
  — reachable from the sandbox (GitHub raw works; `rchiips.org`, `dhsprogram.com` and
  `healthnutritionindia.in` do **not** answer curl, though `web_get_contents` can read the
  last of them). Downloaded so far: AP, MH, WB, BR, KL. UP, OD and UK are not in that repo.
- **First cards shipped:** Anantapur and Lucknow each carry a *Health and households —
  NFHS-5, 2019-21* card: sex ratio, improved sanitation, clean fuel, insurance, women's
  literacy, and the trend against the previous round.
- **Findings that change the story:** Anantapur's early marriage is *rising* (37.3% of women
  20-24 married before 18, against 29.0%); Lucknow's improved sanitation *fell* from 80.4%
  to 66.2%, and only 5.9% of households have health insurance.

**Still unresolved:** district literacy across the suite rests on 2011 measurement. The
honest replacements are PLFS district factsheets (2023-24) and NFHS-5, which do not cover
every district. Until they are folded in, the literacy figures are newer-looking than
their evidence.

**Population projections were wrong across the board — caught by Ashwin on Bengaluru
Urban.** Every district page applied a **flat 1.32%/yr** to the 2011 census, i.e. the
state's average, which understates fast-growing districts badly. Bengaluru Urban's
47.2% decadal growth (2001–11) cannot produce 117.3L by 2026; the figure implied
1.33%/yr against an observed 3.9%. It now reads **134.0L**, from the **DES trajectory**
(1.22 Cr in 2021 → 1.47 Cr in 2031, ≈1.87%/yr). **The census is not cited on the card at
all** — Ashwin's call: 2011 is too old to anchor a 2026 figure. The literacy comparison
to 2011 was dropped for the same reason. Published estimates for 2026 range from
1.26 Cr to 1.50 Cr, so 1.34 Cr sits in the defensible band.

**The other 29 districts still carry the flat rate** and need the same treatment:
re-project each from its own 2001–11 growth, damped, and say so on the card.

### The twelve-city list, one at a time

Ashwin's list: Pune, Nashik, Dehradun, Nagpur, Lucknow, Muzaffarnagar, Kolkata, Thane,
Thiruvananthapuram, Patna, Vijayawada, Bhubaneswar. For each: a **district page with the
map-view first row**, plus a **page for the largest municipal corporation** in that
district. **Thiruvananthapuram and Bhubaneswar already have district pages** — edit those,
don't build new ones.

**Done so far: Bhubaneswar (via Khordha), Lucknow, Muzaffarnagar, Nashik, Pune, Nagpur,
Vijayawada (as NTR district), Visakhapatnam, Dehradun, Thiruvananthapuram, Patna.**
**Kolkata dropped** too; **the list is complete at eleven**, every one built.
**Thane dropped** on Ashwin's instruction; the list is now eleven, ten of them built.

- `odisha/khordha.html` — existing page edited: map-view top row added (map + 3 + 3),
  retitled **Khordha District Development Dashboard**. Khordha had six baseline items, so
  the split is 3/3 as on the other pages.
- `uttar-pradesh/lucknow.html` — **new** district page: 45.9 L people, 2,528 km², 77.3%
  literacy, 917 sex ratio, 25.8% decadal growth; city card gives 28.2 L over 350 km² in
  110 wards. Content leans on the capital economy, chikankari and zardozi, the Gomti's
  drainage, and the corporation's expansion to ~568 km² absorbing 88 villages.
- `uttar-pradesh/ulbs/lucknow/index.html` — new hub for **Lucknow Municipal Corporation**,
  16 cards, all "Not yet built". **OSM has no LMC polygon**, so the map is a zoom-11 hint
  with the city centre ringed.

- `maharashtra/nashik.html` — **new** district page, and the first page in a new state
  folder. 74.8 L (2026 projection), 15,582 km² (third largest in Maharashtra), Nashik city
  22.4 L over 259 km² and 108 wards. Economy: half of India's vineyards, the Satpur/Ambad/
  Sinnar MIDC estates, HAL and the currency and security presses, and the Kumbh every
  twelve years. Carries a **Health and households — NFHS-5** card from `MH.csv`: sex ratio
  913 (down from 1,000), sanitation 68.3% (up from 53.0%), insurance only 14.7%, early
  marriage 29.6%.
- `maharashtra/pune.html` — **new** district page. 119.9 L (2026 projection), 15,643 km²,
  Pune city ≈40 L over 331 km² in 15 ward offices. Education, autos and IT in one district;
  water from four ghat dams as the binding constraint. NFHS-5 card: sanitation 79.6% (from
  63.4%), insurance **down to 14.4% from 21.4%**, institutional births 98.0%.
- `maharashtra/nagpur.html` — **new** district page. 52.5 L (2026 projection), 9,892 km²,
  Nagpur city ≈30 L over 393 km² in 10 zones. Zero Mile, MIHAN, Western Coalfields, the
  Ordnance Factory. NFHS-5 card: sanitation 88.9% (from 72.2%), clean fuel 96.0%,
  institutional births 100%, and **health insurance the only one of the three Maharashtra
  districts to rise, 18.0% → 25.6%**. Challenge card leads on NMC having had no elected
  body since 2022.
- `andhra-pradesh/ntr.html` — **new** district page for **NTR**, the district Vijayawada sits
  in since the 2022 reorganisation (carved out of Krishna). 26.8 L projected, 3,316 km²,
  Vijayawada ≈17 L over 61.9 km² in 59 wards. The Krishna and the Prakasam barrage, the
  junction, and Amaravati 30 km downstream.
  **NFHS-5 has no NTR district** — it surveyed undivided Krishna in 2019-21, before the
  split — so the health card is labelled *undivided Krishna* rather than presented as NTR's.
- `andhra-pradesh/visakhapatnam.html` — **new** district page. 21.5 L projected, 1,048 km²
  (Anakapalli carved out in 2022), GVMC ≈24 L over 545 km² in 98 wards. Deep-water harbour,
  RINL steel, HPCL, the Eastern Naval Command, and Araku behind. NFHS-5 card: sex ratio
  1,066, sanitation 77.8% (from 54.7%), insurance 64.9% (down from 70.0%). The health card
  is labelled **pre-2022 boundary**.
- `uttarakhand/dehradun.html` — **new** district page, new state folder. 20.2 L projected,
  3,088 km², Dehradun city ≈7.5 L in 60 wards. The Doon valley: FRI, IMA, Survey of India,
  the capital, Mussoorie and Rishikesh. NFHS-5 card from the district profile: sanitation
  83.9%, clean fuel 88.8%, women literate 85.8%, stunting down to 20.9% — **but anaemia at
  47.9% of women and 59.5% of children**.
- `kerala/thiruvananthapuram.html` — **existing page edited** (not rebuilt): map-view top row
  added, retitled *Thiruvananthapuram District Development Dashboard*, and an **NFHS-5 card**
  inserted from `KL.csv`: sex ratio **1,145 — the highest on the suite** — sanitation 95.4%,
  women literate 98.5%, institutional births 99.5%, but **insurance down to 48.7% from 57.9%**
  and early marriage up to 6.2% from 2.6%.
- `tamilnadu/madurai.html` — **existing page edited** for Ashwin's promise to a friend: map-view
  top row added, retitled, and a health card inserted. **Madurai's NFHS-5 card now carries the district's own figures** — Ashwin's friend supplied
  `NFHS-5_TN.csv`, which is the whole Tamil Nadu district table. Madurai: sex ratio 1,079 (from
  1,007), sanitation 80.1% (from 56.3%), clean fuel 91.2%, insurance **up to 66.3% from 50.5%**,
  women literate 83.9%, institutional births 100%, early marriage down to 11.5% from 18.5%.
  **The same file covers all 32 Tamil Nadu districts** — keep it at `/scratch/input/NFHS-5_TN.csv`
  or copy it to `nfhs/TN.csv`.
- `tamilnadu/ulbs/madurai/index.html` — Madurai Corporation hub, 16 cards all "Not yet built";
  OSM carries a city polygon, so the panel shows the built-up extent.

- `bihar/patna.html` — **new** district page, new state folder. 70.0 L projected, 3,202 km²,
  Patna city ≈20 L over 109 km² in 75 wards. Capital, university, AIIMS, two Ganga bridges —
  and no industrial base. NFHS-5 card: **health insurance 10.2%, the lowest on the suite**;
  sanitation 61.0%, clean fuel 64.6%, sex ratio 950 (down from 964).
- `bihar/ulbs/patna/index.html` — PMC hub, 16 cards all "Not yet built". OSM carries a
  *city* polygon (0.112°) rather than the corporation boundary, so the panel shows the
  built-up extent; `mkcity.py` now also accepts type `city`.

- `kerala/ulbs/thiruvananthapuram/index.html` — corporation hub, 16 cards all "Not yet
  built"; OSM has only the corporation's townhall, so the panel is a centre ring.

- `uttarakhand/ulbs/dehradun/index.html` — DMC hub, 16 cards all "Not yet built".
  **No DMC polygon in OSM**; the only administrative polygon is the tehsil (0.379°, ~42 km
  across), so the panel is forced to a centre ring via the `ring_only` set in `mkcity.py`.

- `andhra-pradesh/ulbs/visakhapatnam/index.html` — GVMC hub, 16 cards all "Not yet built".
  OSM carries a **local_authority polygon** for Visakhapatnam, so the panel shows the real
  corporation outline &mdash; the query must name the *corporation*, not the city, or it
  returns a point.

- `andhra-pradesh/ulbs/vijayawada/index.html` — VMC hub, 16 cards all "Not yet built".
  OSM carries a **local_authority polygon** for Vijayawada, so the panel shows the real
  corporation boundary; `mkcity.py` now accepts `local_authority` and `municipality` types.

- `maharashtra/ulbs/nagpur/index.html` — NMC hub, 16 cards all "Not yet built".

- `maharashtra/ulbs/pune/index.html` — PMC hub, 16 cards all "Not yet built".
  **OSM has no PMC boundary** — the query returns a school, an office and a fire station —
  and "Pune, Maharashtra" returns the *district*. The map builder now rejects polygons
  larger than 0.5° for a city panel, so Pune falls back to a centre ring.

- `maharashtra/ulbs/nashik/index.html` — NMC hub, 16 cards all "Not yet built".
  **OSM's "Nashik Municipal Corporation" polygon is a 100-metre building**, not the city —
  the map builder now rejects polygons under 0.01°, and Nashik falls back to a centre ring.

- `uttar-pradesh/muzaffarnagar.html` — **new** district page. The sugar bowl: eleven mills,
  the largest jaggery market anywhere, the highest agricultural GDP in UP, part of the NCR.
  Population 47.6 L (2026 projection), 3,008 km² undivided (Shamli was carved out in 2011),
  69.1% literacy and a sex ratio of 889 both labelled **older count**, 6 assembly seats and
  one parliamentary.
  **The district headquarters is not a corporation** — it is a **Nagar Palika Parishad with
  55 wards** (2023 election), and the page says so in its Challenges card rather than
  pretending otherwise. UP has 17 municipal corporations; Muzaffarnagar is not one of them.
- `uttar-pradesh/ulbs/muzaffarnagar/index.html` — hub for the parishad, 16 cards, all "Not
  yet built"; OSM has no boundary, so the map is a zoom-12 hint with the centre ringed.

- `odisha/ulbs/bhubaneswar/index.html` — new hub for **Bhubaneswar Municipal Corporation**,
  16 cards, all "Not yet built". The map carries the **real BMC boundary** (OSM has the
  corporation polygon): 186 sq km, 67 wards, 8.44 lakh people (2011), 915 km of road.

**Trap found here:** BeautifulSoup lowercases attribute names when it serialises, so an
inline SVG comes back with `viewbox` and `preserveaspectratio` — **invalid in SVG, which is
case-sensitive**, and the map silently falls back to whatever image it had. When swapping a
map in, replace it with a regex on `<svg[^>]*class="tmap__svg".*?</svg>` and insert the
original markup text, not a bs4 round-trip.

### Odisha: Cuttack, Puri and Paradip (v119)

District pages converted to the map-view top row, and a municipal hub built for each:

| District page | Municipal page | Body |
|---|---|---|
| `odisha/cuttack.html` | `odisha/ulbs/cuttack/` | **Cuttack Municipal Corporation** — 59 wards, 192.5 km², 6.10 L, corporation since 1994 |
| `odisha/puri.html` | `odisha/ulbs/puri/` | **Puri Municipal Corporation** — upgraded from municipality in 2025, 39 wards, 2.00 L at the last count |
| `odisha/jagatsinghapur.html` | `odisha/ulbs/paradip/` | **Paradeep Municipality** — 19 wards, 68,585 |

**Paradip is in Jagatsinghpur district**, not Cuttack and not Puri; **Puri is a district of its
own**. OSM has a polygon for Cuttack MC and for Paradip town but **not for Puri**, so Puri's
map is a centre-ring hint.

**Tooling:** `mkcity.py <name>` builds a city panel from either the OSM boundary or a stated
centre — pass the centre explicitly, because the fallback silently produced Bhubaneswar's
coordinates for both Cuttack and Puri on the first run.

### Andhra Pradesh: Anantapur (v118)

The suite's first page outside the states it covers, built on a relationship rather
than a mandate:

- **`andhra-pradesh/anantapur.html`** — district dashboard, same three-part top row.
  Its figures are for the **post-2022 boundary**: 22.4 L people, 10,205 km², 31 mandals,
three revenue divisions (Anantapur, Guntakal, Kalyandurg), 8 assembly and 2 parliamentary
seats. **OSM already carries the current polygon** — measured at ~10,227 km² against the
official 10,205 — so no external boundary source was needed.

**The reorganisation matters to the content, not just the numbers**: Sri Sathya Sai
district took the Penukonda, Dharmavaram, Kadiri and Madakasira divisions, and with them
**the Kia plant at Erramanchi and the Dharmavaram silk cluster**. The page says so under
the header and in its Challenges card, rather than claiming the car plant as Anantapur's
own.
- **`andhra-pradesh/ulbs/anantapur/index.html`** — preliminary hub: map panel with the
  city centre ringed, 16 cards, **all "Not yet built"** and none linked. The Metro card
  was removed: Anantapur has no metro.

Notes for next time: `build_district.py` now takes any state (it picks the first
administrative polygon rather than assuming Karnataka); the hub pages' footer script
sits at the **suite root**, so a page two levels down needs `../../../shared-footer.js`.

**District pages get the map — six so far: Kalaburagi, Raichur, Udupi, Bengaluru Urban,
Mysuru, Dharwad.** Each dashboard's
top row is now **three parts: the district map, the first three Baseline figures, the
next three** — the old full-width Baseline strip split in two, with the map beside it.
The map **fills its card** and shows the region around the district: the SVG is built
over a box **30% wider than the district on every side** at zoom 9, then sliced. No
label on the map card — the word "district" moved into the page title, **"<X> District
Development Dashboard"**. A **26px gap** separates the row from the two-tone rule.

The row must sit **inside the page's container**: `.toprow3` carries
`max-width:1190px;margin:26px auto 16px;padding:0 24px` to match `.grid`, or it bleeds
to the window edge — which is what the first attempt did on all three.

**Tooling**: `build_district.py <Name> …` fetches the district boundary, builds the map
SVG; `apply_district.py <Name> …` rewrites the page's top row and title. Both use
BeautifulSoup, because regex surgery on this markup broke the page four times — the
same two traps every time: `.card--baseline{grid-column:1/-1}` still matching inside the
new container, and removing a card leaving the grid unclosed.

**State at v119 (1 November 2026).** `india.html` is the way in: a vector map of all 36
states and UTs drawn from LGD boundaries, with the twelve covered states clickable, and
two columns beside it — **158 district pages** and **159 city pages**, each carrying an
outbound-link icon. Click a state to get its districts, click a district to get its
cities; the icon opens the page, the name filters. 162 → 159 cities after the
city-not-district cleanup. **Pimpri-Chinchwad** added as Pune district's second ULB.
Junctions **56, 47 located**; lakes **50**; roads **44**; metro **47 stations, 42
located**.

### What v119 changed

**`india.html` rebuilt from scratch** — three panels, 4:3:3, one height, with the map
drawn as SVG from the Local Government Directory rather than over a raster basemap. The
basemap had to go: it carried foreign labels and de facto borders, and India's own
boundary is not a thing to leave to a tile server.

**Click behaviour:** state → districts → cities, each level a filter, a repeat click
inert, and the out-link icon the only way to open a page. Selecting a state also selects
**its capital district** — or its largest city's district where the capital sits outside
our coverage (Punjab → Ludhiana, Andhra Pradesh → NTR, Maharashtra → Pune). The map is in
the `CAPITAL` object. **Only published ULBs are
reachable** (`LISTED`); everything else still shows by name without an icon.

**Every city in the list is an actual ULB** — 23 district-named hubs renamed to their
municipal town, three dropped, and the generic "Bengaluru" removed.

**Header rule spacing fixed suite-wide** by bottom-aligning the header contents: 27px
above the rule and 27px below on every district page, stable at any width.

**The Karnataka gold-and-red rule is Karnataka's alone**; the other 140 pages outside
the state now carry the tricolour.

**State pages moved to `archive/states/`** — orphaned since `india.html` took over, but
they hold the state baselines (income, GSDP, HDI, literacy) that nothing else has.

**State at v118 (31 October 2026).** Twelve corporation hubs — the five Bengaluru
corporations, Belagavi, Hubballi-Dharwad, Kalaburagi, Mangaluru, Mysuru, Raichur and
Udupi — every one opening with a map panel and cards four across in a 1260px frame.
South's junctions register holds **56 junctions, 728 engineering squares, 47 located**;
lakes **50, all located**, with four states and an Around the Lake tab; roads **44**,
each with its own page; metro **47 stations, 42 located**, seven checks in two groups.
A **map.html** carries the boundary, 72 wards and the located assets.

### What v118 changed

Twelve hubs rather than eleven: **Udupi added**, and **every hub given the map panel**
on its first row — the five Bengaluru corporations with their real OSM boundary, the
other seven with the zoom-12 hint and the city centre ringed, because OSM has no
polygon for any of them.

**"Corporation" is gone from the corporation pages**, replaced by **city** (meaning the
incorporated city) — 152 files, including the three generators.

**Create JSON is a black pill under the hero rule** on every register and road page,
and **64 "Click a cell … saves in this browser" lines were deleted** — that is worth
saying once, aloud, not printing in a file.

Also in this build: the wards standfirst removed; Udupi's cards all marked "Not yet
built"; the wards table's numeric columns centred; and the earlier v117 work — metro's
seven checks, the lakes' fourth state, read-only junction squares on road pages, and
the map page itself.

### Built and working

- Eleven corporation hubs, each with the same top row (Budget · Wards · Works ·
  Schemes · Standards · Climate Plan) and the asset cards beneath, with the
  District Mocha mark and the three-band rule under the header (gold, pale, red). **South now
  carries a seventh card, Campaigns** (v115); the other ten hubs still have six.
- **South's Wards register** — 72 wards with area, road length, an empty
  `40+ FT` column awaiting data, and schools split private/public per ward.
- **South's Climate Plan** — 17 of the corporation's 50 works and schemes judged
  climate-relevant, 9 adaptation and 8 mitigation, each with a reason.
- **South's Junctions register** — 49 junctions, 882 squares, 22 located, and the
  finished pattern below.
- The road-works SOP, the three road records (Bannerghatta, ORR, Sarajpur), the
  district pages, the review pages, and the letter.

### The asset register pattern

Settled on the junctions page; to be applied to every asset register.

1. **Rows are assets.** One row per asset, name editable in place.
2. **Attributes are squares, not ticks.** Three states — **terracotta = needed**,
   **green = done through works**, **grey = not needed**. Click cycles needed →
   done → not needed. Colour rather than a checkbox because the thing worth
   watching is terracotta turning green.
3. **Tabs group the attributes** into coherent families — junctions carry
   *Engg and Safety* (13 attributes) and *Other Improvements* (5). The grouping
   is a judgement call per asset type.
4. **One tabbed legend.** A link under the header opens a popup with a tab per
   attribute set plus a *Colours* tab explaining the states.
5. **Counts on the toolbar** — three inert pills (needed / done / not needed)
   for the active tab, beside the export button.
6. **Delete asks, then offers undo** for eight seconds; the row is hidden rather
   than destroyed, and its squares survive an undo.
7. **A grouping column only where it earns its place** — junctions carried
   *Corridor* from v111 to v114; removed in v115, because the values were wrong
   and Ashwin does not want the column. No register now carries a grouping
   column. Add one only when a narrower view (one road) genuinely needs it, and
   only from a source that can be trusted.
8. **State lives in `localStorage`** under a per-page key and travels in the
   JSON export.

### What is next, in order

1. Bring the remaining South asset registers to the pattern — **lakes done**
   (v115), next **metro** (already carries AUTX, BUS, FOOT, CYC, CARBK),
   **roads** (the register; the three road records already have Junctions /
   Segments / Works tabs), then **parks**, **signals**, **streetlights**,
   **waste**, **storm drains**, **schools**, **clinics**.
2. Rebuild the three road files' embedded junction registers from the master,
   filtered by corridor — this kills both the staleness (Bannerghatta holds the
   pre-merge 16) and the missing filter (it shows Hosur Road junctions).
   **Complication (v115):** the corridor column is gone, so there is no field
   left to filter on. Either the road files carry their own junction lists and
   the filter is built from those, or a trustworthy grouping field has to come
   back first.
3. Build the **corporation dashboard** — the single page the Minister and the
   Commissioner see.
4. Roll the pattern out to Central, East, North and West.

### Roads draw from the register

Ashwin's rule, 30 Oct: the individual road records (Bannerghatta, Sarjapur, ORR)
do not keep their own junction lists. **A junction belongs to a road by being in
the junctions register first** — if a road needs a junction the register does not
have, add it to the register, then the road draws it from there. The old road
files broke this: each carried its own embedded copy, which is why Bannerghatta
was holding a pre-merge list and showing twelve rows of which eight had no data.

He is naming the junctions for Bannerghatta Road one at a time; each is added to
the register as it arrives, and the road page is rebuilt once the list is
complete. So far: **St. Patrick's Cemetery** (added v115 — the register went
from 39 to 40, 507 to 520 squares).

**A junction can belong to more than one road.** St. Patrick's Cemetery is on
both Bannerghatta Road and Hosur Road, so the assignment is a list, not a single
value — which is another reason the old one-value Corridor column was the wrong
shape. The assignment lives on the **+ / - tab**, in a *Roads* column beside each
junction's name: the visible text reads "Bannerghatta Road · Hosur Road" and the
cell carries the slugs in `data-roads="bannerghatta-road hosur-road"`. Road pages
will be built by reading that field, not by keeping their own lists.

**Assignments after the second tagging pass (v115):** Bannerghatta Road 12
(11 plus St. Patrick's, shared with Hosur), Hosur Road 11, Sarjapur Road 4,
Kanakapura Road 4, ORR (Vega Mall - PES) 4, ORR (Iblur - Jayadeva) 2,
Intermediate Ring Road 2. Seven junctions remain untagged.

**Two road tags have no page to land on.** Six junctions are tagged to the two
ORR stretches and one to Bannerghatta — but `orr.html` and
`bannerghatta-road.html` are v54 pages that keep their own junction lists and are
never regenerated, so those tags are recorded in the register and invisible on
the road pages. Migrating those two pages (and Sarjapur) onto the generated
template is the outstanding job.

**Road assignments (as at the end of v115):**
- **Hosur Road (9)** — Central Silk Board, Madiwala Check Post, Bommanahalli
  junction, Hongasandra MS. Junction, Garebavipalya Temple, Kudlu Gate, Manipal
  County / Singasandra, Forum Mall junction (Adugodi), St. Patrick's Cemetery
  (shared).
- **Bannerghatta Road (13)** — St. Patrick's Cemetery (shared), Dairy Circle,
  Jayadeva Hospital Jn, Jedimara, Arekere Gate, Hulimavu Gate, Gottigere
  junction, NICE Rd @ Bannerghatta, Ranka Colony Rd. Jn., MICO - Marble Market,
  Devarachikkanahalli, Bilekahalli / IIM-B junction, Vijaya Bank - Sir MV Rd Jn.
- **Sarjapur Road (5)** — Iblur junction, Haralur junction, Kasavanahalli
  junction, Jakkasandra / Koramangala 1st Block, Madiwala Market junction.
- **Kanakapura Road (7, all located)** — Banashankari Bus Stand / Metro, Sarakki
  junction (Kanakapura Rd - ORR), Yelachenahalli Metro junction, Vasanthapura Rd
  Jn., Konanakunte Cross, Vajrahalli 100-ft Rd Jn, NICE @ Kanakapura Rd.,
  Raghuvanahalli A2B (added last, **no coordinate yet**, so it sits at the end).
  **Sarakki Market**, **Holiday Village Rd** and **BSK-6 100-ft Rd Jn** were added
  after that, all on Kanakapura Road. **Gubbalala 80ft Rd Jn** followed, and
  Sarakki Market and Raghuvanahalli A2B were then located — so **all eleven of
  Kanakapura Road's junctions are now placed** and the page runs entirely by the
  north-to-south rule, with eleven pins on its map. Note
  **BSK-6 100-ft Rd Jn was removed** the next turn: Ashwin confirmed it as a
  duplicate of Vajrahalli 100-ft Rd Jn — the two were 19 m apart. Vajrahalli was
  kept because it was added first. (He also reported it as "showing on the map but
  not in the junctions file"; it was in the file, on all four tabs, under the slug
  `bsk-6-100-ft-rd-jn` — the row id from his browser does not survive the fold-in,
  which is what made it hard to find.) This is
  the first road whose junctions are all placed, so its page is ordered entirely
  by the north-to-south rule and its Map tab plots seven pins.
- **Intermediate Ring Road (2)** — Sony World junction, Ejipura junction, plus
  Koramangala Water Tank Jn (shared with Sarjapur).
- **ORR stretches** — Agara junction, Udupi Garden / BTM 16th Main (Iblur -
  Jayadeva); Puttenahalli, Kadirenahalli, Dollars Layout, Devegowda Petrol Bunk
  (Vega Mall - PES).

**Split in v116:** *Jayanagar 4th Block and 9th Block bus stand junctions* was one
row naming two places; Ashwin confirmed they are two junctions, so it became
**Jayanagar 4th Block Bus Stand Jn** (`jayanagar-4th-block-bus-stand-jn`, the old
slug renamed) and a new **Jayanagar 9th Block Bus Stand Jn**. Register now 56.

**Register growth and removal in v115:** added *Ranka Colony Rd. Jn.*, *MICO
Bosch* (now *MICO - Marble Market*), *Devarachikkanahalli*, *NICE @ Kanakapura
Rd.*, *Vijaya Bank Colony Jn.* (now *Vijaya Bank - Sir MV Rd Jn.*),
*Mangammanapalya Jn*, *Hosa Road Jn*, *Koramangala Water Tank Jn*, *Vasanthapura
Rd Jn.* and *RV Road Junction*; removed *Chunchugutta Rd. Jn.*, which Ashwin
identified as the same junction as Yelachenahalli Metro jn. **Two junctions have
no road tag:** *Vijaya Bank* was given one (Bannerghatta); *RV Road Junction*
still has none.

**Watch for duplicates:** Ashwin asked for "Jayadeva Hospital" and "Gottigere",
both of which the register already held as *Jayadeva junction (double-decker
flyover, metro interchange)* and *Gottigere junction*. They were assigned rather
than duplicated, and he was told. Check the register for a near-match before
adding a name he gives. The same applied to Chunchugutta / Yelachenahalli, which
he caught himself.

**Renamed v115:** *NICE Road junction* is now **NICE Rd @ Bannerghatta** (Ashwin
typed "Banneghatta"; the spelling was corrected and he was told).

Every road now has a page, including Hosur Road.
- **New junctions go at the bottom of the register**, not in a group by
  geography — that is where the + button puts a row, and Ashwin wants additions
  in one predictable place rather than woven into the existing order.

### Road records

**The two ORR rows are now ORR East and ORR West** (v115) — *ORR East* is the
Iblur – Jayadeva stretch (slug `orr-iblur-jayadeva`, 2 junctions: Agara, Udupi
Garden / BTM 16th Main), *ORR West* the Vega Mall – PES stretch
(`orr-vega-mall-pes`, 4 junctions: Puttenahalli, Kadirenahalli, Dollars Layout,
Devegowda Petrol Bunk). Renamed in the register and in the junction road picker.
**Split into two generated pages** the next turn: `roads/orr-east.html` and
`roads/orr-west.html`, drawn from the register like every other road, each with
the four tabs and its own map. Slugs are now `orr-east` and `orr-west`, and the
junction tags moved with them. The old `roads/orr.html` was **removed** — its
three named segments (Jayadeva → Silk Board, Silk Board → HSR Layout, HSR Layout
→ Iblur) were carried into orr-east's Segments tab first, via a `SEGMENTS` table
in `build_road.py`; the file itself survives in the v115 zip if it is ever
wanted. **The v54 generation is gone entirely.** Bannerghatta and Sarjapur were migrated
the next turn: `KEEP` in `build_road.py` is now empty, so all 44 road pages are
generated from the register. Their segment names were carried over first — 11 for
Bannerghatta, 12 for Sarjapur — through the same `SEGMENTS` table. Bannerghatta
now shows all **13** of its tagged junctions (the ones that were invisible before)
and Sarjapur its 6, each with the four tabs and a working map. Every road page in
the suite is now the same kind of object.

**RV Road is now Rashtriya Vidyalaya Rd** (v115) — the display name in the roads
register, the road page's title and heading, and the label in the junction road
picker. The junction named after it became **Rashtriya Vidyalaya Rd Jn**. The
slug stays `rv-road`, so the file is still `assets/roads/rv-road.html` and the
page's store key unchanged — the internal id did not follow the display name.
Two **metro stations** on `assets/metro.html` are still called *RV Road*
(`green-rv-road`, `yellow-rv-road`); those are station names rather than the
road, so they were left alone — say if they should follow.

**"Create JSON" shows only on the editable tabs.** On every road page the button
appears on Junctions, Segments and Works and is hidden on Map, which records
nothing — the tab switch toggles it. (The register pages have no read-only tab, so
nothing changes there; the project pages have no export at all.)

**Unmapped junctions are flagged with a map pin** (v115). On every road page, a
junction with no coordinate carries a small pin after its name — outlined, in the
accent colour, linking to maps.google.com in a new tab so the location can be
found and pasted into the register. Mapped junctions carry no pin, so the pins are
a to-do list: Hosur Road shows six, ORR West four, Bannerghatta two, Kanakapura
none.

### Road pages are read-only for junctions (v116)

The junction squares on road pages are **spans, not buttons**, and they carry the
state recorded in `junctions.html` — `build_road.py` reads `STATES` out of the
register at build time, the way `build_lakes.py` does. Before this they were
hardcoded `needed`, so every road page claimed nothing had been done while the
register held 69 marks.

**Create JSON now appears only on Segments and Works** — the two tabs that hold a
road's own record. It is hidden on Junctions (read-only) and Map (no cells), and
hidden at load because Junctions is the tab that opens. Ashwin's rule: a button that
exports nothing is an invitation to a mistake.

One consequence worth knowing: road pages inherit their CSS from the **junctions
register's** `<style>` block, so anything a road page needs to style must be added
there. `.imp.ro` and the `ongoing` colour were added to the register for that reason.

**The road map now follows the table's order.** The pins and the coordinate table
under them were being built from register order while the junction table above was
sorted north to south — so on Hosur Road the map began at Central Silk Board and
ended at St Patrick's, the reverse of the table. `build_road.py` now builds the map
from the same sorted list (`js`), not from `rows`. Found while checking Hosur Road
after four junctions were located.

**No line on the road maps.** A joining line was added and then removed the same
turn — Ashwin: the named junctions already make the road legible, and a straight
line between them misrepresents a road that curves. The Map tab shows pins only.

**The subtitle on every road page is "Record of Public Works"** (v115), replacing
"Draft road-quality record" on all forty — the 37 generated ones and the three
v54 pages alike, with `build_road.py`'s template changed so a rebuild keeps it.

**Three roads added v115** — *9th Cross JP Nagar* (arterial link), *24th Main JP
Nagar* (arterial) and *11th Main Jayanagar* (arterial link) — taking the register
to 44 roads (Arterials 14, Arterial Links 13, Collectors 17), each with its page.
**Sarakki Market junction** is tagged to *9th Cross JP Nagar* as well as Kanakapura
Road, so that new road's page carries one junction and one pin. *9th Main
Jayanagar* came in the same export but **was already there**, already an
arterial link, so it was not duplicated. `add_road.py "<Name>" <category>` does
this in one step; run `build_all.py` afterwards.

**Every road in the register now has a page.** Forty pages under
`assets/roads/` for the register's 41 rows: three are the v54 generation
(Bannerghatta, Sarjapur, ORR — still on checkboxes, deliberately untouched
because they carry real segment and works data), and thirty-seven are new
(v115), generated by `build_road.py`. Every road name in `roads.html` links to
its page. ORR is the one exception: its two register rows — *ORR (Iblur -
Jayadeva)* and *ORR (Vega Mall - PES)* — both point at the single `orr.html`,
because that page already holds the ORR record; splitting it is a decision for
Ashwin.

- **Four tabs**: Junctions, Segments, Works and **Map** (v115). The Map tab plots
  every junction on the road that has a coordinate as a Leaflet pin, with the
  name and position on hover and a table of the same coordinates underneath.
  Leaflet comes from unpkg; tiles from **ESRI World Street Map** first (OSM tiles
  are blocked on some networks — they are in this build sandbox), then
  OpenStreetMap, then CARTO, and a strip over the map says so plainly if none
  loads — **the pins and the table remain correct either
  way**, which matters on a locked-down network. Junctions without a coordinate
  cannot be plotted and are named in the note above the table. Pages are built by
  `build_road.py`, so **re-run it after adding a location**.
- **The junction list is read from the junctions register at build time**, by
  matching the *Roads* column. The page keeps no copy of its own, so it cannot
  drift the way Bannerghatta did — but it does mean **re-running `build_road.py`
  after any junction assignment changes**. Hosur Road shows its eight; Kanakapura
  shows an empty state because no junction is assigned to it yet.
- **Squares, not checkboxes** — the house idiom, where the three older records
  still use ticks. Migrating those is a separate job.
- **Segments and Works are empty scaffolding**: five segment rows and three work
  rows, with the SOP's six corridor works and eight construction stages. No
  segment list exists for either road yet.
- **Roads are tagged with a picker, not typed** (v115, junctions). The *Roads*
  column on the Manage tab shows each junction's roads as chips; a *+ road*
  input offers the 41 roads from the register as you type, filtered and with the
  ones already tagged removed. Enter or a click adds a chip, ArrowUp/Down moves
  through the matches, and each chip's × removes it. A junction can carry any
  number of roads. The list of roads is embedded in the page, so **adding a road
  to the register means regenerating the junctions page's road list** — the same
  build step that already refreshes the road pages.
- **The picker's menu is fixed-positioned and lives in the body** (v115 fix). It
  was absolutely positioned inside the table cell, so on the *last* row of the
  Manage table the dropdown opened below the table and the scroll wrapper clipped
  it — the picker appeared dead for whichever junction was added most recently.
  It now escapes the table, flips above the input when there is no room below,
  and closes on scroll or resize.
- **Each road carries a category on + / -** (v115), shown as a dropdown beside its
  name: *Arterial*, *Link* or *Collector*, preselected from the tab the road was
  in. Changing it **moves the road to that tab** — the row is moved, not copied,
  so a road is in exactly one category at a time and its length, note and history
  go with it. The choice is stored as `<slug>::category` and travels in the
  export. **A new road is not placed anywhere until its category is chosen**: it
  waits on + / - with the dropdown empty.
- **The register is tabbed** (v115): *Arterials* (13), *Arterial Links* (11),
  *Collectors* (17) and **+ / -**, replacing the three stacked tables and their
  group headings. The delete × came off the three category tabs and now lives
  only on + / -, along with the Add road button; names are editable there and the
  category tabs follow them. Deleting hides the road on every tab. Row-click
  navigation is switched off on + / - so a click there cannot navigate away
  mid-edit. **The register has no undo on delete** — unlike junctions and lakes,
  which offer eight seconds.
- **No hint line above the register**, and *Create JSON* sits at the right in the
  black pill the other registers use — it had been a 6px-cornered white button on
  the left.
- **Every line of the register is a link.** The road name carries a dotted
  terracotta underline, and clicking anywhere on a row opens that road's page —
  except on the Length, Note and History cells, which stay editable, and on the
  delete ×.
- **Fixed v115:** `roads.html` had its script **before** its export panel, so
  `getElementById('xp-close')` was null at parse time and the script died there.
  That killed the JSON export, the copy and download buttons, the add-row and
  everything after them — the panel simply never opened. The script now sits at
  the end of the body. The three v54 road pages do not have this fault.
- **Toolbar alignment fixed in the template** (v115): the count pills sat next to
  the saved-edits status while *Create JSON* was pinned right, because the button
  carried `margin-left:auto`. The slack now comes from the status
  (`margin-right:auto`), so the three pills and the JSON button sit together at
  the right on every road page, whether or not the pills are showing.
- **Known duplication:** each road page keeps its own marking store
  (`road-hosur-v1`, `road-kanapakura-v1`), separate from the register's
  `junctions-v1`. The register owns *which* junctions are on the road and what
  they are called; the road page owns its own squares for now. Worth unifying
  when there is a way to carry state between static pages.

### Metro (v116)

`assets/metro.html` holds the corporation's 48 metro stations by line — Green 13,
Yellow 16, Pink 7, Blue 4, Orange 8, in that tab order — each with **nine checks in
two groups**: *Inside the station* (LFT lifts and escalators, NOSTEP no step-free
route, WTR drinking water, TLT restrooms) and *Multimodal Integration* (AUTX, BUS,
FOOT, CYC, CARBK). **Colour carries the state, with no tick**: every box is filled **terracotta
`#b05529` for needed** and turns **green `#2f6b4f` for done through works**, the
same reading the squares carry on the junctions and lakes registers. (The
interchange checkbox on Manage is deliberately outside this — it records a fact
about the station, not a state, so it stays black and white.) (The first attempt put the explanatory CSS
comment between a selector and its rule, which quietly scoped all five checkbox
rules under the wrong parent and left the ticked state unfilled; worth remembering
when editing that block.)

**Multimodal Integration comes first, Inside the station second** (Ashwin's order),
with a vertical rule between the groups at the same weight as the one before
Delete. The **Create JSON button follows the standard**: a black pill, right-aligned
— this is the design to carry to any new register. Ashwin chose those four in-station checks and rejected the rest
of the proposed list — lighting, seating, cleanliness, signage, security — as
"part of the daily ops of the Metro, not something the corporation cares to check". **Its tabs now use the roads file's colours** — gold pill
when idle, red when active — and **Delete sits in a labelled column of its own
behind a divider**, as on the other registers. The hero subheading is now the **Legend link** — opening a popup that explains the
five column headings (AUTX, BUS, FOOT, CYC, CARBK) — as on the junctions register;
the "Click any cell to edit it" line and the explanation line above the table are
both gone, their content folded into the legend. **Metric labels are 11px** (was
9px) and the **station column is pinned at 240px** while the table keeps the full width
of the page (`table-layout:fixed`), so the five checks share the remaining span
evenly instead of the name column taking it all. **A Manage tab** now sits after the five line tabs: every station with an editable
name, a **Line** dropdown that moves it between panes, an **Interchange** checkbox
that marks it on its line pane, a **Location** cell with the standard click-to-add
(lat/lon stored as `<slug>::coords`), a Delete of its own, and **+ Add station**,
which creates a row in the chosen line pane and on Manage together. **43 of the 48 stations now carry coordinates**, geocoded rather than typed:
a Wikidata SPARQL query for metro stations inside a Bengaluru bounding box
(126 stations returned) matched **38 by name**, three more by their Wikidata
labels — *Konappana Agrahara*, *Bommasandra*, *IIMB* — and **RV Road** from
Nominatim, since Wikidata has no entry under that name. Each is marked
"Geocoded — not checked on the ground" in the cell's tooltip. **Five remain
unplaced, and correctly so:** Dwarka Nagar, Hosakerahalli, Kamakya Bus Depot and
Kadirenahalli are Orange-line stations not yet built, and *JP Nagar 5th Phase* has
no entry (only 4th Phase exists). Overpass is blocked in this sandbox; Nominatim
and Wikidata both answer.

**Deleting a row is click-to-arm, click-to-delete** — not a `confirm()` dialog,
which the preview surface suppresses, so a click appeared to do nothing at all.
The first click turns the × solid red for four seconds, the second deletes, and the
slug goes into the export's `deleted` array. (Mysuru Road was removed this way:
out of the South boundary.)

**Stations are ordered north to south, then west to east** in every tab — the same
rule as the road pages — with unplaced stations last. And there is now a **Map tab**
(sixth, after Manage): ESRI tiles with a pin per located station, a popup with the
coordinates, and the coordinate table beneath. **37 pins, drawn as small dots at half the old size and coloured by line** — green
`#2E8B57`, yellow `#E0B32B`, pink `#E0559A`, blue `#2D6FB8`, orange `#E07B2B` —
with **interchanges in black**: RV Road, Jaya Prakash Nagar, Jayadeva Hospital,
Central Silk Board and JP Nagar 4th Phase, the five stations that serve two lines.
(One trap worth remembering: testing `'ic' in attrs` to find interchanges also
matched `electronic` in a data-key, so Electronic City and Bommasandra came out
black until the test became a proper `class="ic"` match.)

### Unbuilt cards on the South index

The five cards for registers not yet built — Waste Management, Storm Drains,
Streetlights, Schools, Clinics — are **black and white**: a neutral `#fafafa`
ground, a grey dashed border, grey name, note and tag, and `filter:grayscale(1)`,
against the warm tints of the cards that are built. They are `<span>`s, not links,
and carry a "Not yet built" tag.

### The ULB index subtitle (v115)

Every one of the eleven ULB index pages now carries the same subtitle under the
corporation's name: **"A panoramic view of the governance of the city"**,
replacing "Everything the corporation holds — its budget, its assets, the works on
them, and its schemes." Only the South index has been delivered as a file, since
all eleven are called `index.html`; the other ten carry the change in the tree.

### Hero spacing across the ULB pages (v115)

The two-tone rule under a ULB page's header had no room beneath it — on the
corporation indexes and several hub pages the content began hard against it,
while district pages leave about 39px. **All 128 ULB pages that carry a `.hero`
rule now have `padding-bottom` raised by 6px (space above the rule) and
`margin:0 0 18px` (space below)**, which puts the index at the same 39px gap the
district pages have. The five `review.html` pages are untouched: they use
`.header`/`.companions` like the district review pages, which were already
correct. The lakes template in `build_lakes.py` carries the same fix, and the
generated road pages inherit it from the junctions page's stylesheet.

### Manage tab clean-up (v115, in progress)

- **A newly added junction gets every field.** The add-row button was creating
  only a name, a Roads picker and a delete — no Location, no Projects — because
  those cells were added to the static rows and not to the script that builds a
  new one. It now builds all four in the right order. Its name cell also starts
  **empty with a placeholder** rather than carrying the literal text
  "[new junction]", which was being concatenated with whatever Ashwin typed
  (his export came back as `Vasanthapura Rd Jn.[new junction]`).
- **Column order on Manage**: Junction · Roads · Location · Projects · Delete.
  Projects and Location were swapped. The delete × now sits in a **labelled
  column of its own, 64px wide, behind a vertical divider** — before, it was
  tucked against the Projects picker and could read as deleting the tag rather
  than the row.
- **Road tags stack too**: one chip per line with the *+ road* picker beneath
  them, so the Roads column is 170px instead of 240px. Projects gets the same
  treatment (150px instead of 190px); the freed 110px goes to the junction name.
- **Latitude sits above longitude** in the Location column, so the column is
  150px instead of 300px and the space goes to the junction name. The two values
  are separate block spans inside one `.coords` element that still carries
  `data-key="<slug>::coords"`, `data-lat` and `data-lon`; the stored value is
  still one string, `lat, lon`. The UNVERIFIED chip and the *change* link stack
  beneath them. Coordinates are no longer edited by clicking the text — the
  *change* link and its box are the only path, which keeps the two lines and the
  stored value in step.

### Adding a junction, locating one

`add_junction.py "<Name>" [--roads "a b"] [--projects "x"] [--coords "lat, lon"]`
adds one to the register on all four tabs with every field;
`set_coords.py <slug> "lat, lon" [<slug> "lat, lon" ...]` locates one that is
already there. Then `build_all.py` regenerates every derived page. All three live
in the working tree.

### How projects work (Ashwin, v115)

**A project is a set of one or more works and/or schemes.** Its page therefore
keeps no facts of its own: it is a **filtered view of the registers** that hold
the underlying items. Suraksha is a junction improvement project, so its page is
the junctions register filtered to the junctions the project covers — same
squares, same locations, same north-to-south ordering, same map.

**Three projects exist (v115):** Suraksha 75 (11 junctions), **NCAP** — the
National Climate Action Plan, funding junction improvement at five junctions:
Jedimara, Madhavan Park, Dairy Circle, Konanakunte Cross and Subramanyapura Rd
Jn (65 squares; Dairy Circle, Madhavan Park, Jedimara and Konanakunte Cross carry
coordinates, so four pins — only Subramanyapura Rd Jn is unplaced) — and
**Elevated Corridors**, for which no items have been given, so its page shows the
empty state. The junction picker offers all three, so a junction can sit in more
than one project.

**A project page is read-only.** It records nothing: no store, no JSON export, no
clickable squares. It shows each junction's squares **as they stand in the
register file** when the page was built, as flat marks rather than buttons, with
the counts computed at build time. **No explanatory text on the page** — Ashwin
had the read-only line and the two intro paragraphs removed: straight into the
data. To change anything, mark it in the register and rebuild. (This replaces the first cut, which had its own
store and export — Ashwin's point: a project cannot record progress at a junction
without that being marked in the register, so it should not pretend to.)

**Rebuild with `build_all.py`.** Anything derived from the register — every road
page and every project page — is regenerated by one command, so a change cannot
land in one derived page and miss another. That gap bit on 30 Oct: Sarakki's
coordinates were folded in and Kanakapura Road was rebuilt, but the Suraksha page
was not, so the same junction showed a pin on one page and none on the other.
`build_all.py` runs `build_road.py` and then `build_project.py` for each of the
three projects. **Run it after every fold-in.**

Mechanically: the junctions register's Manage tab has a **Projects column** with
the same type-ahead picker as Roads (a junction can be in more than one project),
storing slugs under `<slug>::projects`. `build_project.py <slug> "<Title>"
"<subtitle>"` then emits `<slug>.html` from the register — carrying its own copy
of the map styles (`.roadmap`, `.mapwarn`, the coordinate table), because the
register's stylesheet does not have them and the map div collapsed to zero height
without them. Tiles are ESRI first, as everywhere else — **rebuild it after
tagging junctions**. **Suraksha 75 now has its eleven junctions**, tagged v115 from Ashwin's list
(the register's names are used, not his): Hongasandra MS. Junction · Manipal
County / Singasandra · Garebavipalya Temple · HSR BDA Complex (27th Main - 14th
Main) · Arekere Gate · Kudlu Gate · Sarakki junction (Kanakapura Rd - ORR) ·
Hulimavu Gate · Forum Mall junction (Adugodi) · Devegowda Petrol Bunk junction ·
S C Bose Junction. Four of the eleven carry coordinates, so the Map tab plots
four pins and the rest follow in register order below them.

### Projects card and Suraksha 75 (v115)

The South index's top row gains an **eighth card, Projects**, sitting **fifth** —
after Schemes, before Standards: Budget · Wards · Works · Schemes · Projects ·
Standards · Climate Plan · Campaigns — `hub-grid--eight`,
with the card type stepped down to 17px so eight names still sit on one line at
1280px, and dropping to four then two columns below 1180px. It links to
`bengaluru-south/projects.html`, which carries **one project card: Suraksha 75**,
linking to `suraksha-75.html`. That page is again a **deliberate placeholder** —
no junction count, outlay, dates or work list, because none have been given. It
does record what the suite already holds that bears on the name: the junctions
register has works "taken up under Suraksha-75" against individual junctions, and
the central corporation's budget and works pages refer to a Suraksha scheme of
twelve junction upgrades at ₹50 crore under Goal 42 — flagged as possibly the same
programme, not assumed.

### Campaigns card (v115)

The South corporation index's top row gains a **seventh card, Campaigns** — the
row is `hub-grid--seven` now, wrapping to four then two columns on narrower
screens. The card links to `bengaluru-south/campaigns.html`, which carries a **card per
campaign** in the same idiom as the corporation index. **One campaign exists:
Ward One**, linking to `wardone-campaign.html` — a page created to give it
somewhere to live, holding no dates, targets or figures because none have been
given. Ashwin is defining what a campaign is next; the page says so in as many
words rather than guessing. **Both files post-date the v115 zip** and will travel
in v116. The other four corporations' indexes still use
`hub-grid--six` and have no Campaigns card.

### The Manage tab (v115)

All three registers call their editing tab **Manage**, not *+ / -* — junctions'
fourth tab, lakes' fifth, and the roads register's fourth (after Arterials,
Arterial Links and Collectors). It carries
the row's name, its road tags and its location, plus the delete and the Add
junction button — the one place where a junction's identity is edited.

### Renames applied from Ashwin's exports (v115)

Eleven junction names have been rewritten from browser exports, each in all four
tabs: *Bommanahalli junction*; *Agara junction (ORR)*; *Kasavanahalli junction*;
*Sony World junction*; *Forum Mall junction (Adugodi)*; *Jakkasandra /
Koramangala 1st Block*; **Jayadeva Hospital Jn** (was *Jayadeva junction
(double-decker flyover, metro interchange)*); *Banashankari Bus Stand / Metro*;
*Sarakki junction (Kanakapura Rd - ORR)*; *Yelachenahalli Metro junction*;
*Puttenahalli Underpass junction*. Trailing spaces in two of the exported names
were trimmed.

**Renaming a junction means regenerating the road pages** — they embed the names.
`build_road.py` had silently stopped finding roads when the register's name cell
gained a `<span>` for the mirror; its parser is fixed, and all 37 pages were
rebuilt.

### Locations

**Thirteen of the 43 junctions now carry coordinates**, seeded v115 from the
Nominatim geocoding done back at v54 and still sitting in the three old road
pages — nothing came from Ashwin, and nothing is surveyed. They show on the
**+ / - tab**, in a *Location* column beside Roads, each marked **UNVERIFIED** in
amber; the other thirty read *[no location]*. The cell is editable, so a
correction can be typed in, and the lat/lon are also kept as `data-lat` /
`data-lon` on the cell for later machine use. Editing the visible text does not
update those two attributes — that needs a proper coordinate field, which is the
Coordinates tab Ashwin has parked for now.

**Click to add.** Every location cell on the Manage tab carries a link — *click
to add* when empty, *change* when set. It is a **real anchor**
(`href="https://maps.google.com/" target="_blank" rel="noopener"`), not a
`window.open` call: the first version used `window.open` and the browser's
pop-up blocker swallowed it, so the box appeared but no tab opened. A plain
`target="_blank"` anchor is not subject to that. Clicking it opens the map in a
new tab and reveals a small text box in the cell; paste the coordinates
as `12.9177, 77.6237` (a space also works) and press Enter. The value is written
into the cell, the lat/lon are set as `data-lat`/`data-lon`, and it is saved for
export. A malformed entry is refused and the field turns red rather than
silently doing nothing; Escape cancels. **Setting a location by hand removes the
UNVERIFIED chip**, since that chip means "geocoded, never checked" — a value
Ashwin has pasted is his, not ours.

Five more edits from a browser export (v115): **Madiwala Market junction** tagged
to Sarjapur Road; **Ranka Colony Rd. Jn.** (12.903660, 77.601490),
**Devarachikkanahalli** (12.902070, 77.601146) and **MICO - Marble Market**
(12.944442, 77.602734, renamed from *MICO Bosch*) located. **Seven of Bannerghatta
Road's twelve junctions now have coordinates — and not one of them can be seen**,
because `bannerghatta-road.html` is still the v54 page with its own junction
list. Migrating it is now the most valuable outstanding job.

Four more located by hand from a browser export (v115): **Madiwala Check Post**
(12.921125, 77.620333), **Madiwala Market junction** (12.924334, 77.628827),
**Jakkasandra / Koramangala 1st Block** (12.924941, 77.633676) and **Forum Mall
junction (Adugodi)** (12.930713, 77.614407). Hosur Road now has five of its
eleven junctions placed and they sort correctly: St. Patrick's, Forum Mall,
Madiwala Check Post, Central Silk Board, Bommanahalli. *Madiwala Market* has a
coordinate but **no road tag**, so it appears on no road page yet.

**Central Silk Board** was corrected by hand (12.917344, 77.622718 — it had been
seeded as 12.917741, 77.623698) and **Vijaya Bank - Sir MV Rd Jn.** (renamed from
*Vijaya Bank Colony Jn.*) located at 12.892867, 77.598964. Both carry no
UNVERIFIED chip now. Vijaya Bank is still **untagged to any road** — its new name
suggests Sir MV Road, but Ashwin has not said.

**Bommanahalli junction** was located by hand from a browser export (v115):
12.913077, 77.625186 — no UNVERIFIED chip, and it now sorts into place on Hosur
Road between Central Silk Board and Madiwala Check Post.

Seeded: St. Patrick's Cemetery, Dairy Circle, Jayadeva, Jedimara, Arekere Gate,
Hulimavu Gate, NICE Rd @ Bannerghatta, Iblur, Haralur, Agara, Central Silk Board,
HSR BDA Complex, Kasavanahalli. No Hosur Road junction has a coordinate yet.

### Open questions to settle first

- **The default state — SETTLED (v115), all-terracotta.** Ashwin's call: lakes
  open all-terracotta like junctions, three states, no fourth *not assessed*
  state, accepting that the page overstates until officers mark squares grey.
  Parks and the registers after it should follow the same default.
- **The Commissioner's six schools.** The schools file tags one Local Body school
  (BBMP PU College Uttarahalli, ward 52); he reports running six. Awaiting his
  list before the Schools register is built.
- **The eyebrow and footer still read "City Latte"** above and below a District
  Mocha logo.

### Durable handles

Scripts in `/scratch/work/` — the sandbox recycles, so these may need re-creating;
the tree itself always comes back from the zip.

- `apply_ui.py` — the UI chain (twin rule, tight notes, icons, District Mocha
  logo) applied to the v93 base; idempotent, safe to re-run.
- `readme_v88_v93.py` — writes the version-history entries for v88–v96.
- `build_wards2.py` — regenerates South's Wards page; needs `ward_roads.json`
  and `ward_schools.json` derived from the ward workbook and schools GeoJSON.
- `merge_junctions.py`, `split_junctions.py` — built the junction register.
- `rebuild_tree.sh` — reconstructs the tree from the current zip.
- **`tools/deliver.py` — now lives in the tree**, so it survives a recycled sandbox. It
  refreshes a page's build stamp to the current IST time and writes a self-contained copy
  to `/scratch/output` under its tree name, inlining local `<img>` and CSS `url()` assets as
  data URIs and replacing the shared-footer `<script src>` with an inline script whose logo
  is a data URI. It reads the mark each footer script names (`dmocha.jpg`, `city-latte.png`,
  `regen-mark.svg`) rather than assuming one — assuming City Latte put the wrong mark in
  District Mocha footers on 22 November 2026, in the delivered copies only. Run it from the
  tree root: `python3 tools/deliver.py karnataka/udupi.html`.
- `build_road.py` — generates a page for **every road in the register** (all but
  the three v54 pages), reading each road's junctions from the junctions
  register. Re-run it after changing any junction's Roads assignment, or after
  adding a road to `roads.html`.
- `build_lakes.py` — generates South's `lakes.html` from the v114 row list
  (names and areas) plus the pattern. **If you edit lakes.html by hand, make the
  same edit here**, or the next rebuild will undo it — that is exactly how the
  *+ / -* label reverted once.

## Cutting an archive

**Two manifest shapes — and `patch.py` now writes the right one.** `manifest.py` writes
`{path: [sha256, size]}`; `patch.py` used to write `{path: sha256}`, and a release whose
manifest was in that flat shape could not be used as a base: `manifest.py diff v162`
reported **633 changed, 1 deleted** when one file moved, and a patch cut from v162 carried
the whole tree. **Fixed on 22 November 2026 (v164)**: `patch.py` now records
`[sha256, size]` like `manifest.py`, and its comparison accepts either shape through a
small `h()` helper, so the flat manifests from v147 to v163 still work as bases. `v162` is
still the one release to avoid as a base, because its recorded manifest was written by the
old code and nothing can retro-fit it.

Cut every archive **from inside the tree** — `cd suite && zip -rq <out>.zip .` — never
`zip -r <out>.zip suite`, which nests everything one level down inside a `suite/`
folder. v121 was cut the wrong way and had to be superseded by v122.

**Where the vault lives.** Ashwin keeps the vault archives in his own Google Drive.
He has not connected Drive to this agent and does not want to yet, so do not ask
again unless he raises it. Cut `governance-suite-vault-<date>.zip` whenever the
vault changes, deliver it, and let him file it. The working tree copy is not
durable; the delivered archive is.

**The vault is left out of archives.** `vault/` holds source documents — 19.9 MB in
South alone, against a 32.8 MB tree. Archives carry the vault READMEs but not the
documents, so an archive stays around 13 MB and still says what sources exist and
where they came from. Pass `--with-vault` to `manifest.py` when a full copy of the
sources is actually wanted.

**Delta zips are not in use yet.** Ashwin hands the whole archive to a colleague who
puts it on the host. Until that pipeline can apply an overlay, every release is a
**full** zip (`manifest.py full <tag>`). Keep the delta tooling ready for when it is
wanted, but do not send a delta unless he asks for one.

**Marginal (delta) zips.** `manifest.py` keeps a hash of every file so a release can
carry only what changed:

    python3 manifest.py write v122        record the current tree as v122
    python3 manifest.py diff  v122        show changed / added / deleted since v122
    python3 manifest.py zip   v122 v123   zip only the changed and added files

A delta zip is an overlay: it is unzipped **over** the previous full extraction, not
instead of it. It carries `MANIFEST.json` for the new version so the next delta can be
taken from it. Cut a full zip when the reader may not have the previous one — a new
recipient, a long gap, or a release that renames or moves many files.

## Standing instruction — GitHub (11 December 2026)

**Do not read from or write to any GitHub repository unless Ashwin asks for it in that turn.** No
cloning, no pulling, no pushing, no `gh` calls, no background fetches. The `--repo` mode in
`tools/sync_resilience.py` stays in the tree as a capability but is only used on an explicit request;
the default remains a file path handed over in the conversation.

## Current version

- **v173** — a **full archive**, `governance-suite-nov2026-v173.zip`, cut 11 December 2026. The
  South's `resilience.html` brought up to the 11 December upstream (commit `96f58fc`): water-security
  and air-quality standing view, six-station air quality at 50–108, Cauvery reservoirs at 23.70 TFC,
  recommendations for officials and the public, and 28 actions with 37 budgeted works. Also records
  the standing instruction that GitHub is not read or written unless asked.
- **v172** — a **full archive**, `governance-suite-nov2026-v172.zip`, cut 29 November 2026. The ward
  GIFs are no longer pre-cut: the download tab renders the tabs in the browser with html2canvas and
  encodes them with gifenc, so every page carries its own current GIF without an embed. Pages back to
  15 KB of markup; 5.1 MB of pre-cut GIFs removed.
- **v171** — a **full archive**, `governance-suite-nov2026-v171.zip`, cut 29 November 2026. Every
  ward page carries its own **GIF** of the three tabs (72 files, 5.1 MB), downloadable from the
  icon tab; tab widths redistributed (Profile 133 px, Infra 210 px); the footer rule set 18 px below
  the row to match the 18 px above the map.
- **v170** — a **full archive**, `governance-suite-nov2026-v170.zip`, cut 28 November 2026. The
  South's climate page is now **`resilience.html`** (renamed from `climate.html`, card renamed
  *Resilience*), and its content is the Resilience suite's cities page — map, events, trigger
  register, action plan — inside the City Latte header and footer.
- **v169** — a **full archive**, `governance-suite-nov2026-v169.zip`, cut 27 November 2026. Adds the
  **72 ward pages** for Bengaluru South City Corporation under
  `karnataka/ulbs/bengaluru-south/wards/`, each with the live ward map, a three-tab panel (Profile,
  Infra and amenities, Public officials) and a computed description; every row of `wards.html` now
  links to its page. The builder is `/scratch/work/build_wards.py`.
- **v168** — a **full archive**, `governance-suite-nov2026-v168.zip`, cut 26 November 2026. The day
  that gave every Meghalaya page its map, set the card-rule standard across the suite, and cleaned
  26 pages that were loading no webfonts, 31 with stray `&gt;` artifacts and 18 broken links. Also
  removed the rule above the first card row on 56 pages and rebuilt the Bengaluru Urban and Pune
  grids so every page separates its rows the same way.
- **v167** — a **diff from v166 to v167**, delivered as
  `governance-suite-nov2026-v166-to-v167-diff.zip` on
  26 November 2026. Every Meghalaya page now carries a map: the twelve district pages a
  district map beside the Baseline card, the three region pages a doorway row with the region's
  map and its districts and cities. The MeghalAI mark was redrawn as a cloud with `Ai` over it,
  and the district rows on `meghalai.html` now carry a line on each district's opening instead
  of population, literacy and region. 18 files changed, 5 added — the diff is small because the
  rasters live inside the pages.
- **v166** — delivered as `governance-suite-nov2026-v166.zip` on 25 November 2026. **Meghalaya
  becomes the second state with region pages** (Garo, Khasi and Jaintia Hills), `regen.html`
  now offers it on the map, and **`meghalai.html` with its mark** joins the root as the
  programme sheet for a possible statewide adoption. Plus two delivery fixes: the footer
  scripts no longer print a literal closing tag, and `deliver.py` escapes one anyway. The
  footer mark drops from 108px to **72px** everywhere, so it is never larger than the header
  mark. 644 files, 587 pages.
- **v165** — delivered as `governance-suite-nov2026-v165.zip` on 24 November 2026. The
  **Flow tab**, ported from Ashwin's Downhill tool, arrives as one shared module
  (`assets/flow-south.js`) mounted by **two** pages: `elevation.html` and the renamed
  `drainage.html` (was `storm-drains.html`). Plus one delivery fix: `tools/deliver.py`
  now inlines every local script, not just the footer. 638 files, 583 pages.
- **v164** — delivered as `governance-suite-nov2026-v164.zip` on 22 November 2026. Three
  changes, all of them in this session: **the city pages moved to the district page width**
  (1260 → 1190, 358 pages), **Karnataka's band went to three bands** in gold and red like
  every other state's page, and **the City Latte mark was redrawn** — three buildings instead
  of five — with its two derivative assets rebuilt from the same art. `tools/deliver.py`
  joins the tree and `patch.py` stops writing flat manifests. 635 files, 583 pages.
- **v163** — delivered as `governance-suite-nov2026-v163.zip` on 22 November 2026:
  **no page changed.** This release exists to make the archive self-sufficient again —
  the project memory was stale from v125 and the release log had a 35-release hole.
  The README now records v162 and v161 in full, says plainly that v126 to v160 have no
  surviving entry and where their record does live (the manifests from v147, and
  `changelog.json` from 10 November), dates the 30 October snapshot section and notes
  that its deadline has passed, and corrects "359 pages" to **451** — the number of
  pages that actually reference `logos/`. 634 files, 583 pages, unchanged.
- **v162** — the tree as it stands, 20 November 2026: **634 files, 583 pages**. Cut as
  `governance-suite-patch-v161-to-v162.zip`, a patch rather than a full archive,
  because only three content files moved: `karnataka/ulbs/bengaluru-south/index.html`,
  the same ULB's `map.html`, and a new `assets/sanitation.html`. Two changes, both
  Bengaluru South.
  - **`south-sanitation`** — a **Sanitation card and page**. Of the 613 public toilets
    in BBMP's own KML layer, **126 fall inside the South boundary, spread over 51 of
    the 72 wards**. The limits were applied by point in polygon rather than by ward
    number, because the KML carries the older BBMP numbering; each toilet was then
    matched to the current ward it falls inside. The page gives the counts, the ward
    table and a map, and **claims nothing about condition** — the source carries no
    name, type, seat count or working status.
  - **`south-map-toilets`** — a **Public toilets layer** on `map.html`: the same 126
    points, in teal so they do not read as parks or junctions, off by default like the
    other asset layers, with a toggle that sits after Playgrounds and links to the
    sanitation page. The popup names the ward, because the source gives no name for
    any of them.
- **v161** — delivered as `governance-suite-nov2026-v161.zip` on 19 November 2026:
  the **full District Mocha archive**, cut from the suite as it stands with no
  resilience paths in it — 863 entries, 16 MB, including Bannerghatta Road with the
  merged works-and-bills row. The one resilience file left in it is
  `logos/resilience-mark.png`, which `publicai` uses for its card, so it belongs to
  this site rather than to the other project.
- **v126 to v160 are not recorded here.** No release entry survives for that stretch in
  this README, and the archive carries no manifest before v147 (`v154` and `v155` have
  none either), so the file-level history of those releases cannot be rebuilt. What
  does survive: `tools/manifests/` holds a hash of every file from v147 onward, so a
  diff or a delta against any of those releases is still possible, and
  `changelog.json` records all **62 changes made between 10 and 20 November 2026**,
  each with the check that proves it is still in the tree. For that stretch, treat the
  changelog as the record of what changed rather than a version number.
- **v125** — delivered as `governance-suite-nov2026-v125.zip`. Signals rebuilt as a tag on
  each junction (16 signalised, page derived from the register by `build_signals.py`);
  the half-kilometre elevation grid for South (603 cells, 800 to 957 m, SRTM-derived from
  the AWS Terrain Tiles), its own page and a layer on the city map; layer labels on the
  map page carry their counts; the junctions layer refreshed from the register (62 of 66
  plotted, up from a stale 35).
- **v124** — delivered as `governance-suite-nov2026-v124.zip`. Public AI as the root page
  (`publicai.html`), District Mocha and City Latte as its first two tools; Khanna added
  as a Punjab ULB under Ludhiana; the Footpaths register for South (278 of 3,410 km of
  road with an OSM-mapped footpath, ward choropleth plus the 5,697 mapped lines, both
  toggleable); junction priority notes from the BSCC briefing note; the asset cards on
  the South index reordered. Vault documents excluded from this archive as agreed.
- **v123** — delivered as `governance-suite-nov2026-v123.zip`. The **34 Junctions**
  project (33 junctions from the BSCC briefing note, Jayanagar's two bus stands split,
  so 34 rows), and Suraksha rebuilt from the register after its squares were found
  frozen; both projects carry the legend link in place of a standfirst and no Needed
  column. India.html header tightened and the logo cropped and reduced to 91px.
  The model vault for South (boundary-and-wards KML plus twelve source documents),
  with vault documents excluded from site archives and shipped separately.
- **v122** — delivered as `governance-suite-nov2026-v122.zip`. Same content as v121
  plus the three layout fixes (South index asset grid, Bangalore Urban and Pune ULB
  cards) and, more importantly, **cut from inside the tree so the archive has no
  top-level `suite/` folder** — the v121 archive nested everything one level deep.
- **v121** — delivered as `governance-suite-nov2026-v121.zip`. A Map tab on every
  junctions register, including the six non-Bengaluru ULBs; three basemaps on every
  map (Esri satellite, Esri street, OpenStreetMap); a closable attributes box on the
  maps of 24 registers; the Bus Stops register (908 stops, SEAT/INFO/SHEL/LMAP/FOOT);
  FOOT added to parks, schools and clinics and filled from the walkability scores;
  direction suffixes on 442 bus stops from paired-stop geometry; road width and
  40 ft-plus lengths in every South ward; a `vault/` folder in all eleven ULBs.
- **v120** — delivered as `governance-suite-nov2026-v120.zip`. Parks and Playgrounds
  as full registers (198 and 98 rows, FENC/WALK/TOIL and FENC/AGES/ACCS), both added
  as layers on the city map; the one-row counters-then-pill band in all 55 registers;
  the campaign page rebuilt as seven tabs (Map, Wards, Parks, Playgrounds, Junctions,
  Lakes, Metro) with attribute squares and a legend per tab; junction metrics split
  into UTIL and DBCL; every legend reworded to state the good outcome.
- **v119** — delivered as `governance-suite-oct2026-v119.zip`. `india.html` as the
  three-panel way in, LGD boundaries, the click chain, the ULB access list, the
  city-name cleanup, Pimpri-Chinchwad, and the header-rule and tricolour fixes.
- **v118** — delivered as `governance-suite-oct2026-v118.zip`.
- **v117** — delivered as `governance-suite-oct2026-v117.zip` (383 files). Metro, lakes, read-only road squares, the map page, and the two
  grids four across.
- **v116** — delivered as `governance-suite-sep2026-v116.zip` (328 files).
- **v115** — delivered as `governance-suite-sep2026-v115.zip` (319 files, including
  this README).
- **v114** — delivered as `governance-suite-sep2026-v114.zip` (281 files, including this
  README).
- Naming pattern for releases: `governance-suite-sep2026-vNN.zip` (vNN is
  sequential; increment on every new build).
- **This README.md is the single source of truth for project memory.** It
  lives at the root of the suite and is bundled inside every zip — there is
  no separate standalone copy. (An earlier standalone,
  `governance-suite-project-README.md`, was retired on 2026-09-20 to avoid
  duplicates; if it is found in saved storage, treat it as stale.)

## Version history

### v173 (2026-12-11) — full archive, `governance-suite-nov2026-v173.zip`

The resilience page was re-synced three times after v172 — 1 December, 3 December and 11 December —
each time keeping City Latte's header and footer and taking Mapunity's body unchanged. The last of
them came from the `Mapunity-India/resilience` repository rather than a hand download, which is why
the tool now records the commit it used.

**Standing instruction:** GitHub is not read or written unless Ashwin asks in that turn.

### v172 (2026-11-29) — full archive, `governance-suite-nov2026-v172.zip`

**The GIF is generated on demand, in the browser.** `assets/gifmaker.js` renders each tab with
html2canvas and encodes with gifenc at 500 px, 12 px inset, five seconds a frame. The two libraries
live once in `assets/vendor/` and load lazily on first use, so pages cost nothing until the button is
pressed. Pre-cut GIFs and their embeds are gone: 5.1 MB removed, pages back from ~110 KB of markup to
~15 KB.

### v171 (2026-11-29) — full archive, `governance-suite-nov2026-v171.zip`

**A GIF for every ward.** `assets/ward-gifs/` holds 72 files, 500 x 359, three frames at five seconds
each, 70 to 76 KB apiece. Each page embeds its own, and the icon tab downloads it.

Also in this release: the four tabs span the card's width, with Profile narrower and Infra wider
(133 / 210 / 172 / 44 px), and the footer rule sits 18 px below the row to match the 18 px between
the header band and the map.

### v170 (2026-11-28) — full archive, `governance-suite-nov2026-v170.zip`

`karnataka/ulbs/bengaluru-south/climate.html` became **`resilience.html`**, the hub card was renamed
**Resilience** and repointed, and the page's content was replaced with the Resilience suite's cities
page merged into the City Latte shell: CL header and footer, and between them the corporation map,
the monsoon events card, the four trigger tabs with their actions and owners, and the seven-sector
Climate Action Plan. Re-runnable via `/scratch/work/merge_resilience.py`.

### v169 (2026-11-27) — full archive, `governance-suite-nov2026-v169.zip`

**Seventy-two ward pages**, generated rather than written. Each carries the ward map (the same map
as `map.html`, opened on that ward), a tabbed panel and a two-paragraph description. Every figure is
computed from the suite's own data: the ward row, medians and ranks across 72, parks/playgrounds/
toilets/lakes counted inside and within 1 km, bus stops from the asset page, elevation from the
map's `ELEV` grid, metro stations within a stated kilometre, and neighbours by shared boundary
vertices. Population stays "to gather"; the zone is left out rather than guessed.

**The constituency table** is the part that needed care: the South's wards span eight assembly
seats across four parliamentary seats, and the seat named Bangalore South belongs to Bangalore
Rural. Ward numbers do not follow seats — 31 is Mahadevapura, 32 Anekal, 52 Yeshwanthapura.

**Public officials** carries two rows — the Commissioner of the Municipal Corporation (K N Ramesh)
and the Commissioner of Police for South Bengaluru (C Vamsi Krishna, appointed 18 November 2026).

### v168 (2026-11-26) — full archive, `governance-suite-nov2026-v168.zip`

**Maps.** Twelve Meghalaya district pages carry a district map beside the Baseline card, three
region pages carry a doorway row with the region map and its districts and cities, all from SVGs
Ashwin supplied; basemaps compressed to 600px, boundaries left as vectors.

**Rules.** The standard is fixed and applied everywhere: **no rule above the first card row, one
centred rule between each pair.** Meghalaya had an extra rule-sep; 56 pages had the same line as a
`.grid{border-top}` and lost it; Bengaluru Urban and Pune were rebuilt with explicit grid rows so
their missing rules could be added.

**Fonts.** Seven pages had no Google Fonts link (Pune, Nagpur, Nashik, Patna, Lucknow,
Muzaffarnagar, Dehradun); the audit found 26 more, all fixed.

**Cleanup.** 31 pages had escaped `&gt;` between tags, rendering as `>>`. Eighteen broken links —
thirteen region-page city cards pointing at hubs that were never built, and four Gujarat district
pages carrying an Andhra "City Latte" card naming Visakhapatnam. Dead `href`s removed, the four
bogus cards deleted.

**Pune's Goals and Core Programs** were rebuilt to the house patterns after two wrong attempts:
short label in `goal__headline` with the sentence in `goal__desc`, and the NFHS block as the final
`.item` of Core Programs, as Trivandrum and Hassan carry it.

### v167 (2026-11-26) — delivered as `governance-suite-nov2026-v166-to-v167-diff.zip`

**The maps are now the supplied SVGs, not rasters** (26 November, second pass). Ashwin replaced
the twelve district PNGs and three region PNGs with **SVG files carrying the basemap as an
`<image>` plus the LGD boundary as vector paths** — 100–190 KB each, `viewBox="0 0 400 375"`.
They are inlined into the pages, so the boundaries are crisp at any size and each district page
carries its own geometry.

**The basemaps were then compressed, because the map is context, not detail** (Ashwin's words):
each embedded JPEG went from 800 × 750 to 600 wide, quality 62, progressive — 1.5 MB of
basemap across the fifteen files down to 0.5 MB, with the vector boundaries untouched. District
pages are now 76 KB on average (max 87), region pages 105 KB, and Meghalaya as a whole 1.6 MB
where it was 2.8 MB. The map reads the same at card size; only the street names soften.

The earlier note, kept for the record:

**Twelve Meghalaya district maps.** A `toprow3` row above the card grid on each district page:
the map card at one third, the Baseline card beside it at two thirds with its six figures set
three across. `.dmap` is 250px, `viewBox="0 0 400 375"`, and the `<image>` inside carries its
own `preserveAspectRatio="xMidYMid slice"` — without that an image is fitted rather than filling
its box, which is what left pale bands above and below the map on the first attempt.

The rasters were **supplied by Ashwin** (ESRI World Street Map with LGD boundaries, 1600 × 1200,
one per district), re-encoded here to 800 × 600 JPEG at quality 72, desaturated to 82% with a
10% white veil: 0.5 MB across twelve pages instead of 27 MB.

**Three region doorway rows.** Garo, Khasi and Jaintia pages now carry the region map at 1.15fr
with **The districts** and **The cities** panels beside it, 400px tall, rows linking to the
district pages and the city hubs, each row carrying `external-link.png` at 13px — the same
outbound icon as the Karnataka pages. City lists carry only actual ULBs, with a note naming the
district whose town has none.

**The MeghalAI mark is a cloud with `Ai` over it** — three stratus layers at 50% ink, the word in
solid ink, a rounded clearing cut in the layers around it, `viewBox="0 0 64 46"`, sitting 80px
tall in the page hero with `margin-right:-37.6px` and `top:2px` to optically align it to the text
column. Five variants are kept in `logos/`: this one in use, plus the knockout, lockup, outline
and circle marks.

**District rows on `meghalai.html`** carry a line on each district's opening instead of
population, literacy and region, with per-capita income kept as the one figure.

### v166 (2026-11-25) — delivered as `governance-suite-nov2026-v166.zip`

**Meghalaya gets its three regions.** `meghalaya/regions/garo-hills.html`, `khasi-hills.html`
and `jaintia-hills.html`, all `data-biofocus="yes"` in the Mahanadi style, with every Baseline
figure summed from the suite's own district pages — the twelve districts add to 29.7 L, 22,443
km², 132/km², 74.3% literacy and a sex ratio of 989, which are the published state totals.
The districts divide 5 / 5 / 2, and the Khasi page says plainly that Ri-Bhoi is sub-montane
rather than plateau. Their band is the tricolour, not the gold-over-red they inherited from the
Karavali stylesheet they were built from.

**`regen.html` offers Meghalaya.** Its SVG path was `off-state` with no `data-state`; it is now
`on-state` with `data-state="Meghalaya"`, and a `"Meghalaya"` key in `REGIONS` carries the three
regions and their districts.

**`meghalai.html` and `logos/meghalai-mark.svg`.** A programme sheet for a possible statewide
adoption — three prongs (economy, ecology, equity and human development), then regions,
districts on one line each, and the city — with a mark drawn for it: a circle, an M as two
ridges, a green dot. No footer; the page closes on the tricolour rule.

**The footer mark is 72px, not 108px**, in all seven files that carried the larger size — the
four shared footer scripts, the panchayat script, and the two Bangalore Urban pages that print
a footer inline. Ashwin's rule: the mark at the foot of a page must never be larger than the one
at its head, and the header runs at 104px for District Mocha and City Latte and 80px for Re Gen.

**Two delivery fixes.** The shared footer scripts opened with a usage comment containing a
literal `</script>`, which ended the element when `deliver.py` inlined them and printed the rest
of the script as page text above the footer; the comment now says `(closing tag omitted here)`,
and `deliver.py` escapes `</script` in any inlined body as well. Separately, `.bandrule` on the
MeghalAI page needs `box-sizing:content-box` — every other band in the suite is a `::after`,
which `*{box-sizing:border-box}` does not match, so a real element with the same rule loses its
middle stripe.

### v165 (2026-11-24) — delivered as `governance-suite-nov2026-v165.zip`

**The Flow tab**, and the page it landed on has a new name.

- **`assets/flow-south.js`** (249 KB, new) carries a 420 × 249 elevation raster at about
  60 m, its hillshade, the corporation boundary and the code that turns a click into a
  gradient and a bearing. Pages call `SouthFlow.mount('tab-flow')`. Detail under "The Flow
  tab, on the elevation and drainage pages" at the end of this file.
- **`elevation.html`** gains the tab and drops from 483 KB to 248 KB, because the terrain
  data now lives in the module rather than in the page.
- **`storm-drains.html` → `drainage.html`.** Title, H1, standfirst, the South index card
  and the two `map.html` links all follow; the register tabs do not change. The new tab
  sits after Map.
- **`tools/deliver.py`** now inlines every local `<script src>` in the delivered copy, not
  only the shared footer, so a page that depends on `flow-south.js` still works in the
  preview panel, which resolves no relative paths.

**Not carried over** from the Downhill tool: its 28 "water in February 2017, not February
2026" sites, which have no source in the suite.

### v164 (2026-11-22) — delivered as `governance-suite-nov2026-v164.zip`

No page was added or removed; 635 files, 583 pages. Three visual changes and two tool fixes.

**City pages are 1190px wide.** Every page under a `ulbs/` folder — 358 of them, not only the
167 whose eyebrow says City Latte — moved from the 1260px frame to the district family's
1190px: 358 `.page` rules and 136 `.footer` rules, padding untouched at `20px 24px 60px`, so
usable width is 1142px on both families. The junction tables were the risk and are fine: no
table declares a `min-width` near 1142px and the register carries `overflow-x` wrappers.

**Karnataka's band is three bands.** The two-tone gold-over-red rule became gold / translucent
/ red at the tricolour's own geometry — 265 pages, 446 rules (265 under the header, 93 at the
footer top, 88 on panchayat KPI cards). Total thickness is unchanged at 10px (6px at the
footer), so no padding or spacing moved. Detail under "The rule is Karnataka's gold-and-red
only in Karnataka" above.

**The City Latte mark was redrawn.** `city-latte-simple.png` from Ashwin, cropped to its
artwork and keyed out by border flood-fill, installed as `logos/city-latte.png` at 523×800 —
the old file's ratio, so nothing reflows. `city-latte-cup.png` (publicai's card) and
`citylatte.png` (the eleven `budget.html` and `review.html` footers, which had been showing an
older painted logo) were rebuilt from the same art. Detail under "The City Latte mark was
redrawn" at the end of this file.

**Two tool fixes.** `tools/deliver.py` is now in the tree: it refreshes a page's build stamp,
writes a self-contained copy to `/scratch/output`, inlines local images and the shared footer,
and picks the mark the footer script actually names. `tools/patch.py` now records
`[sha256, size]` instead of a bare hash, and reads either shape, closing the trap that made
v162 unusable as a base.

### v163 (2026-11-22) — delivered as `governance-suite-nov2026-v163.zip`

A memory release: no page, register or script was touched. The README was brought up to
v162, the gap from v126 to v160 was recorded rather than papered over, and the stale
page count was corrected. Its manifest is written in the `[hash, size]` shape, which
makes it the base to cut the next patch from — see the note on manifest shapes under
**Cutting an archive**.

### v162 (2026-11-20) — `governance-suite-patch-v161-to-v162.zip`

Sanitation and the toilets layer; the detail is under **Current version**. Cut as a
patch because three content files changed and nothing else in the tree moved: the
South index, the South map, and the new sanitation page. Verified with
`verify_changelog.py` — 51 of 62 changes still in the tree, and both v162 entries OK.

### v161 (2026-11-19) — delivered as `governance-suite-nov2026-v161.zip`

The District Mocha full archive, 863 entries, 16 MB, with no resilience paths in it
apart from the mark `publicai` uses for its card. Bannerghatta Road now carries the
merged works-and-bills row.

### v126 to v160 — not recorded

No per-release entry survives for these 35 releases. The manifests in
`tools/manifests/` begin at v147, so file-level diffs are possible from there onward,
and `changelog.json` covers every change from 10 November 2026. Do not invent entries
for the gap; if one of those releases needs describing, read the files it shipped.

### v117 (2026-10-31) — delivered as `governance-suite-oct2026-v117.zip`

See **"What v117 changed"** near the top: metro's seven checks and fill-colour
states, the lakes' fourth state and Around the Lake tab, all 50 lakes located,
read-only junction squares on road pages, Create JSON limited to editable tabs,
`map.html` with boundary and wards, and the index grids at four across.

### v116 (2026-10-31) — delivered as `governance-suite-sep2026-v116.zip`

Projects, and the last of the old road pages.

**Projects — a new object in the suite**
- **An eighth card, Projects**, sits **fifth** in the South index's top row
  (Budget · Wards · Works · Schemes · **Projects** · Standards · Climate Plan ·
  Campaigns). The row is a **4 x 2 grid** — four across, two deep — with the card
  type at full size; **The Assets and Data grid follows the same rule** — four across at every width
where it fits, stepping the card type down at 820px rather than dropping a column,
so the registers read as a 4-wide block (three rows of four, with Field Data on its
own line) in a narrow panel too.

**four across is the design at every width where it fits** — the type and padding
step down at 820px so it stays four across inside a narrow preview panel, and it
only falls to two columns below 520px. (The first cut broke to two columns at
900px, which is narrower than Ashwin's preview panel, so he saw two by four.)
  (It was briefly eight across at 17px, which Ashwin found too cramped.)
- **Elevated Corridors is now Elevated Roads**, and it is a container rather than a
  junction project: `elevated-roads.html` holds a card per elevated road, the first
  being **Ejipura Flyover** (`ejipura-flyover.html`) and the second **Electronic City
  Flyover** (`ejipura-flyover.html`) — and **only Ejipura**, because it is the only
  one still being built.
- **Completed elevated roads are records, not projects.** Electronic City Flyover
  and HSR – Ragigudda Double Decker (the latter with a small stretch pending) were
  moved out of Projects and into the **roads register**, which gained a fourth
  category tab, **Elevated Roads**, sitting first in the tab bar and marked
  "Elevated" in the Manage dropdown. Both have generated pages under
  `assets/roads/`. The distinction is Ashwin's: ongoing work is a project,
  finished work is a record of what exists. **Ejipura Flyover appears in that tab
  too**, with "Ongoing project" in the Note column, so the tab shows every elevated
  road in one place; its row opens the project page rather than a generated road
  page (`NO_PAGE` in `build_road.py` keeps a stray page from being written).
- **The Add road button offers Elevated** as a fourth choice beside Arterial, Link
  and Collector, and a road filed there lands in the Elevated Roads tab — the tab
  lookup had to learn the new panel or the row would have been filed nowhere.
- **Two more elevated roads, at proposal/tendering stage**, sit at the foot of that
  tab: the **Orange Line Double Decker** (Metro) and **Pipeline Road – Ragigudda**
  (BSMILE), both noted as proposed. So the tab carries the full life-cycle:
  ongoing project, completed, proposed. That page is a **deliberate
  placeholder** — an elevated road is not a junction project, so it cannot be a
  filtered view of the register; it awaits Ashwin's definition of what the flyover
  comprises. The old `elevated-corridors.html` was removed and `build_all.py` no
  longer generates it.
- **`projects.html`** carries a card per project, and three pages sit beneath it:
  **Suraksha 75** (11 junctions), **NCAP** (5) and **Elevated Corridors** (none
  yet).
- **A project is a set of works and/or schemes** (Ashwin's definition), so a
  project page keeps no facts of its own — it is the junctions register filtered
  to the junctions tagged to it, same squares, same ordering, same map.
- **Project pages are read-only**: no store, no JSON export, no clickable
  squares. They show the register's state as at the last build. Ashwin: a project
  "cannot record progress at a junction without marking that in the junctions
  register", so it should not pretend to. He then had the explanatory prose
  removed too — straight into the data.
- The register's Manage tab gained a **Projects column** with the same type-ahead
  picker as Roads, so a junction can be in more than one project.

**Junctions register — Manage tab clean-up**
- **Latitude above longitude** in the Location column, which halves it (300px ->
  150px); the UNVERIFIED chip and the *change* link stack beneath.
- **Road tags stack** one per line with the picker below them (240px -> 170px);
  Projects likewise (190px -> 150px).
- **Column order** is now Junction · Roads · Location · Projects · Delete, and the
  delete × has **its own labelled column behind a divider**, so it cannot read as
  deleting the neighbouring tag.
- **The add-row button now builds every field** — it had been creating only a
  name, a Roads picker and a delete, so a junction added in the browser could
  never be given a location or a project. Its name cell also starts empty with a
  placeholder rather than carrying the literal text "[new junction]", which was
  being concatenated with what Ashwin typed.

**Register changes**
- **Added:** Vasanthapura Rd Jn., RV Road Junction (now Rashtriya Vidyalaya Rd
  Jn.), Vajrahalli 100-ft Rd Jn, Raghuvanahalli A2B, Sarakki Market, Holiday
  Village Rd, Gubbalala 80ft Rd Jn.
- **Removed:** Chunchugutta Rd. Jn. (same junction as Yelachenahalli Metro jn,
  per Ashwin) and BSK-6 100-ft Rd Jn (a duplicate of Vajrahalli, 19 m apart).
- **Kanakapura Road is the first road fully placed** — all eleven of its junctions
  carry coordinates, so its page runs entirely by the north-to-south rule.

**Roads**
- **44 roads, 44 pages, all generated.** Bannerghatta and Sarjapur were migrated
  off the v54 generation with their segment names carried across (11 and 12), and
  the ORR row was **split into ORR East and ORR West** with pages of their own;
  `roads/orr.html` was removed after its three segment names moved into ORR East.
  `KEEP` in `build_road.py` is now empty.
- **Subtitle on every road page is "Record of Public Works"**, replacing "Draft
  road-quality record".
- **Unmapped junctions carry a map pin** after the name, linking to
  maps.google.com — a to-do list for missing coordinates.
- **"Create JSON" shows only on the editable tabs**, hidden on Map.
- **RV Road renamed Rashtriya Vidyalaya Rd** (slug unchanged); **ORR rows renamed
  ORR East / ORR West**.
- **Three roads added:** 9th Cross JP Nagar, 24th Main JP Nagar, 11th Main
  Jayanagar. The roads register's editing tab is now **Manage**.

**Across the ULB pages**
- **Hero spacing fixed**: the two-tone rule had no room beneath it on the
  corporation indexes and several hub pages. All 128 ULB pages with a `.hero` now
  have 6px more bottom padding and an 18px bottom margin, matching the district
  pages.
- **Every ULB index subtitle** now reads "A panoramic view of the governance of
  the city".

**Tooling**
- `build_all.py` rebuilds **every** page derived from the register — 44 road pages
  and 3 project pages — in one command. It exists because Sarakki's coordinates
  once landed on the road page and not on the project page.
- `add_junction.py`, `add_road.py`, `set_coords.py` do the repetitive register
  edits in one line each.

### v115 (2026-10-30) — delivered as `governance-suite-sep2026-v115.zip`
A long session across South's registers. The lakes page was rebuilt onto the
asset register pattern; junctions gained a Notes tab, a Manage tab, a road-tag
picker, seeded locations with a click-to-add flow, and a string of fixes found
by rendering rather than reading; every road in the register got its own page,
with a Map tab; and the corporation index gained a Campaigns card.

**Lakes**
- **Rebuilt** `karnataka/ulbs/bengaluru-south/assets/lakes.html` from the
  v114 checkbox version. The 50 lakes, their names and their areas are carried
  over unchanged; twelve of them still have no area.
- **Two attribute tabs, fourteen squares.** *Lake and Water* (8): FENC, WALK,
  SEW, DESILT, INLET, WEIR, TRT, QUAL. *Access and Amenities* (6): LIGHT, GUARD,
  SEAT, PARK, TOILET, SIGN. Ashwin approved both sets as proposed.
- **The pattern, applied in full** — three-state squares (needed / done through
  works / not needed), a tabbed legend popup with a Colours tab, three inert
  count pills for the active tab, delete-that-asks-then-offers-eight-seconds-of-
  undo, an add-lake button, editable name and area cells, and a JSON export.
  700 squares, all opening terracotta (400 on the water tab, 300 on access),
  per the default-state decision below. **No notes column and no hint line
  above the table** — both were in the first cut and Ashwin had them removed.
- **Toolbar buttons are pills**, matching junctions; the first cut had 6px
  corners and Ashwin caught it.
- **Square pitch down 10% on lakes, AREA widened to take it**: 67px -> 60px per
  square column, and the 56px freed went to *Area (acres)*, 100px -> 156px.
  Column total still 932px. *Access and Amenities* is unchanged — it has six
  squares and no AREA column, so there is nothing there to give the space to;
  its pitch is still 106px.
- **Square-column headings are 10px**, matching *Lake* / *Junction* /
  *Area (acres)*, up from 8px. Applied to both registers; the thirteen junctions
  columns still take their labels on one line at 36px wide.
- **Lakes column widths re-cut**: the name column was absorbing all the slack at
  about 576px; it is now a fixed 296px, and the squares fill the rest — 67px
  apart on *Lake and Water*, 106px on *Access and Amenities*. Widths still add
  up to the 932px page.
- **The undo toast no longer peeks.** It hid itself with
  `translate(-50%,140%)`, which left about eight pixels of black above the
  bottom edge on every page, deleted or not. Now 200%, and it is fully off-screen
  until it is needed. Fixed on both registers.
- **The Area (acres) heading is left-aligned** with its figures. It carried the
  `ty` class, which centres a header as well as a cell — the same class the
  square columns use, where centring is right. Verified by measuring the render:
  heading and values both begin at the same pixel.
- **Delete asks, then offers eight seconds of undo** — this was in the first cut
  and Ashwin reported it missing, so it was re-tested in a headless DOM: confirm
  fires once and names the lake, declining leaves the row, accepting hides it,
  the toast shows, and undo restores it.
- **New store key `lakes-v2`** — the old `lakes-v1` checkbox data is a different
  shape, so it is deliberately left behind rather than migrated.
- **One thing goes further than junctions**: a new lake is appended to *both*
  tabs, and name edits mirror into the second tab, which junctions does not do.
- Verified end to end in a headless DOM — 36 checks covering the cycle, the
  counts per tab, the store, the mirror, delete/undo, add-row, legend, export
  and the absence of the notes column.
- **The Corridor column is removed** from junctions — Ashwin's call, and the
  values were wrong anyway. All 39 cells, the header, its CSS and its width rule
  are gone; the table is now 17 columns (Junction, 13 squares, Status, Priority
  focus, delete) and the name column takes the space. Saved `::corridor` entries
  already in a browser's `junctions-v1` store are left alone; nothing reads them.
- **A Map tab on lakes too** (v115), the fifth tab: the same Leaflet map, pins for
  every lake with a location, hover names, and the coordinates listed below.
  **No lake has a location yet**, so it opens on an empty state — which is why the
  **+ / - tab gained a Location column** with the same *click to add* link as
  junctions: click it, a map opens in a new tab, paste `lat, lon`, Enter. Until
  locations are added the map has nothing to show. **Six lakes are now located**
  (v115): Agara 12.921396, 77.641487; Madiwala 12.907025, 77.616982; Sarakki
  12.899788, 77.579174; Puttenahalli 12.890375, 77.587456; Arekere 12.883263,
  77.598142; Hulimavu 12.871382, 77.604580. They plot as six pins and are listed
  under the map. `build_lakes.py` now **reads coordinates out of the page it
  rebuilds**, so they survive a rebuild — without that, the next regeneration
  would have silently dropped them. Note the lakes page is
  generated by `build_lakes.py`, so **rebuild it after adding locations** — and
  its row extraction had to be taught the mirror-name cell that the read-only
  names introduced, or it silently found zero lakes.
- **A Notes tab, on both registers** — a fourth tab, *Notes*, carrying one line
  per asset for everything said in words. Priority focus moved out of both
  register tabs into it, under the same `::focus` key so no text was lost; the
  register tabs are now squares only (name + 13 on tab 1, name + 5 on tab 2) and
  the squares were spread to fill the space the text column left. Notes are
  editable, the junction name mirrors into them, a new junction gets a blank
  line, and they travel in the JSON export. On lakes the notes start empty — the
  note column was removed there on 30 Oct, and this gives the same facility back
  without putting a text column back on the register tabs.
- **The count pills now hide on any tab without squares**, which covers both
  *Notes* and *+ / -*; before they only hid on the latter.
- **Names are editable only on the + / - tab**, on both registers. The Engg and
  Safety, Other Improvements and Notes tabs show the name as read-only text that
  follows whatever is typed on + / -, so a rename can only happen in one place
  and cannot be done by accident while marking squares. A row added from + / -
  gets its editable name there too, and the other tabs fill in from it.
- **Add and delete moved to their own tab** on both registers — a third tab,
  labelled **+ / -**, carrying one row per asset with a single × and the + Add
  button. The register tabs now have no delete column and no add button, so a
  stray click while marking squares cannot take an asset out of the record. The
  tab opens with a line saying what it is for; deleting there still asks first
  and still offers eight seconds of undo, and a row deleted there disappears
  from every tab. The three count pills hide on that tab, since they count
  squares and it has none. A new asset lands on all three tabs.
- **Fixed while in there (3)**: `tally()` was called but never defined, so every
  square click threw a ReferenceError after saving — the pills only updated when
  you changed tab. Squares are now handled by one delegated listener and
  `refresh()` runs after the tab switch rather than on a `setTimeout`.
- **Fixed while in there (4)**: `wire()` wrote a saved square's state back into
  the button as text, so a square marked *done* and then reloaded could display
  the word "done" inside a 15px box. It now skips buttons.
- **Fixed while in there (5)**: junctions' add-row created checkboxes rather than
  squares (so a new junction's attributes could not be cycled or counted) and
  appended only to the first tab; it now builds proper squares and appends to all
  three. Tab 2's names and priority-focus text are live mirrors rather than
  static copies.
- **The Status column is removed** from both junctions tabs — Ashwin's call, and
  a good one: the status was a written judgement ("Proposed", "Already in hand",
  "Taken up under Suraksha-75") sitting beside the squares that are supposed to
  carry the same fact. All 39 editable cells, the 39 read-only copies on the
  second tab, both headers and their CSS are gone. Tab 1 is now 16 columns
  (Junction, 13 squares, Priority focus, delete) and tab 2 is 8. The Priority
  focus text stays — it says what the work is, not how far along it is. Saved
  `::status` entries in a browser's store are left alone; nothing reads them.
- **The delete × was invisible on junctions, and is fixed.** Two separate
  causes, both found by rendering the page in headless Chromium rather than
  reading it. First, the seventeen columns summed to 1082px inside a 932px page,
  so with `table-layout:fixed` the table grew past its container and the last
  column sat outside the visible area; the widths now sum to exactly 932px, and
  the delete cell is pinned with `position:sticky;right:0` so it cannot slide out
  again at any window width. Second, the *Other Improvements* tab carried no
  delete column at all — it now has one on all 39 rows, matching the first tab.
  Checked at 1280px and 1024px, both tabs.
- **Fixed while in there (2)**: both tables carry class `roads`, so tab 1's
  `nth-child` width rules were overriding tab 2's and squeezing its Status and
  Priority focus columns to slivers. Each set is now scoped to its own panel.
- **Fixed while in there**: the add-junction button was creating twelve squares
  instead of thirteen — RSF, added in v113, was never added to that list, so a
  new row came out one column short and misaligned. It now matches.
- **Also edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — one
  CSS fix. Its delete column was `width:1%`, and with thirteen attribute columns
  in a fixed layout the × was being squeezed to about 24px and clipped into
  something that read as a minus. The column is now a fixed 40px with tighter
  button padding, so the × renders whole, as it already did on lakes. The same
  `width:1%` is still on South's metro, roads, signals and parks registers —
  unexamined, and a candidate for the same fix.

### v114 (2026-10-30)
Session close. The README gains a handoff section — *Where we are*, the asset register pattern, what is next,
the open questions and the durable handles — so the next session starts from the state rather than from a
replay.
- **Regenerated** `karnataka/ulbs/bengaluru-south/wards.html` — the schools and 40+ FT columns had been lost
  when the tree was rebuilt from the v93 zip mid-session. Back to Ward · Area · Road length · 40+ FT ·
  Schools (pvt / pub) · Population · Note, 72 rows.

### v113 (2026-10-30)
RSF becomes a square like every other attribute.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — RSF had been a Good/Fair/Poor rating, which
  was an invention of mine when the metric was added. It is now a **thirteenth attribute square** in the Engg
  and Safety tab, with the same three states: terracotta where the surface needs work, green when resurfaced,
  grey where it is already sound.
- The Good/Fair/Poor cycler and its styles are gone; RSF squares save under `<row>::rsf` in the same store, so
  they travel in the export like the rest.
- Counts rise from 468 to **507** cells across 39 junctions — 440 needed, 0 done, 67 not needed.
- The legend now describes RSF as an attribute rather than a rating.

### v112 (2026-10-30)
Deleting a junction asks first, and can be undone.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the × now names the junction in its
  confirm: *Delete "Central Silk Board" from the register? You can undo this for a few seconds afterwards.*
- On confirm the row is **hidden, not destroyed**, and a black toast appears at the foot of the page —
  *Deleted Central Silk Board* with an **Undo** button — for **eight seconds**. Undo restores the row in both
  tabs and removes it from the deleted list.
- The row's saved cells are no longer wiped at delete time, so undo brings back its squares as they were.
  After the window the row stays in `junctions-v1-deleted` and is removed on the next load, as before.
- **Bug caught**: the undo listener was attached with `getElementById` from a script that runs before the toast
  exists, so the button did nothing. Now delegated on `document`, and verified end to end — hide, store,
  restore.

### v111 (2026-10-30)
The merged junctions are split back apart, and every junction now carries its corridor.
- **Split** the two rows the briefing's naming had merged: **Hongasandra MS. Junction** and **Garebavipalya
  Temple** are separate again, as are **Arekere Gate** and **Hulimavu Gate**. The register holds **39**
  junctions — the 33, the four our own list had, and the two restored halves.
- Each restored row keeps its own not-needed marks from the pre-merge register (Garebavipalya: REF, HPC, MUZ,
  COM; Hulimavu Gate: REF, SH, M-REF, MUZ, BUS), so splitting did not flatten them into one pattern.
- **Added a Corridor column** — Hosur Rd / ORR (12), Koramangala / HSR / BTM (6), Bannerghatta Rd (6),
  Jayanagar / JP Nagar (2), Kanakapura Rd (9), blank for the four the briefing does not cover. This is what
  lets a road file be built from the register by filtering on corridor rather than by hand.
- Column widths re-mapped for the eighteen-column layout; the old rules had squeezed the priority-focus
  column to 32px, making each row 900px tall.

### v110 (2026-10-30)
The legend link now names both halves of what it holds.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the link reads *Legend — what the
  abbreviations and colours mean*, in place of *Legend — what the abbreviations mean*. Spelled "colours" to
  match the tab of that name inside the popup.

### v109 (2026-10-30)
A third legend tab for the square colours.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the legend popup now has three tabs:
  **Engg and Safety**, **Other Improvements** and **Colours**. The Colours tab carries four swatches with a
  line each — terracotta *Needed*, green *Done through works*, grey *Not needed*, and the empty RSF square,
  which is a rating rather than a state.
- The swatch key is no longer a block at the foot of the popup; it lives only in its own tab. The one-line
  click instruction stays beneath the tabs, where it applies to both check lists.
- **Bug caught on the way**: the new panel first landed nested inside the hidden Other Improvements panel, so
  it rendered blank while reporting `display:block`. It is now a sibling and shows correctly.

### v108 (2026-10-30)
All four toolbar pills carry a black border.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the three count badges take
  `border:1px solid #111` in place of their per-state border colours, and Create JSON's border is #111 as
  well, so the four read as one set. The state still shows through the fill: pale terracotta, pale green,
  pale grey.

### v107 (2026-10-30)
The count pills carry numbers only.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the words "needed", "done" and
  "not needed" are gone from the three badges. Each shows its colour swatch and its number alone, with the
  meaning moved to a hover title. Padding trims from 14px to 12px so the shorter pills stay compact.
- All four controls remain 32px tall and pill-shaped.

### v106 (2026-10-30)
The pills really are equal now — the difference was contrast, not height.
- **Diagnosed**: a DOM probe and a pixel measurement both put all four toolbar controls at exactly **32.0px**
  with identical top and bottom edges (196–228). The boxes were already equal. They only *looked* unequal
  because the badges carried a pale 1px border on a near-white page, so their outline vanished and only the
  text showed, while the black button's solid mass filled its full height.
- **Fixed** by giving each badge a tinted fill and a stronger border in its own state colour — pale terracotta
  for needed, pale green for done, pale grey for not needed — so the full 32px outline reads on all four.

### v105 (2026-10-30)
The toolbar's four controls are now one shape.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — Create JSON becomes a pill like the three
  count badges: `border-radius:999px`, and both share a fixed **32px** height with `box-sizing:border-box`, so
  the row lines up exactly rather than approximately. The toolbar row is centre-aligned.

### v104 (2026-10-30)
The tabs take Karnataka's two colours; the export button goes black.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the tabs are filled with the two colours of
  the header rule: **#E9B422** gold on the inactive tab with black text, **#B3212D** red on the active one with
  white text. Rounded at the top, sitting on no rule, so the colour alone marks the active panel.
- The legend popup's two tabs take the same pair at a smaller size.
- **Create JSON** is now white on black (#111), darkening to #000 on hover.

### v103 (2026-10-30)
The three counts move onto the toolbar line, as inert badges beside Create JSON.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the two counter strips are gone from the
  tab panels. The counts now sit right-aligned on the toolbar line as three button-shaped badges — terracotta
  386 needed · green 0 done · grey 58 not needed — immediately left of Create JSON. They are deliberately
  inert: `cursor:default`, no click handler, no hover state.
- The counts follow the **active tab**: Engg and Safety reads 386 · 0 · 58, Other Improvements 185 · 0 · 0.
  They refresh on a tab switch (deferred a tick, so the panel has swapped first) and on every square click.
- Page flow is now: legend link · rule · toolbar with counts and export · tabs · table.

### v102 (2026-10-30)
The colour key moves into the legend popup.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the two colour-key lines (one per tab)
  are gone from the page, and the page now runs tabs → counters → table with nothing in between.
- The key sits at the foot of the legend popup as three swatches — terracotta Needed, green Done through
  works, grey Not needed — above a one-line note: click a square to move it on; RSF is a condition rating
  and cycles Good, Fair, Poor.

### v101 (2026-10-30)
Removed the instruction line under the header rule.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the toolbar hint ("Click a square to move
  it on — terracotta is needed, green is done, grey is not needed…") is gone, and so is the same phrase
  appended to the colour key in both tabs. The key now reads only Needed · Done through works · Not needed,
  and the toolbar carries just the JSON export.

### v100 (2026-10-30)
The junction register splits into two tabs, with a tabbed legend.
- **Added** a second tab — **Other Improvements** — beside **Engg and Safety**. Engg and Safety holds the
  twelve improvement types, RSF and the status/focus columns; Other Improvements holds five wider works:
  **DRN** Drainage · **UTCL** Utilities and Clutter · **LSCP** Landscaping · **LGHT** Lighting ·
  **CLEAN** Cleanliness and maintenance. Each junction's status and priority focus appear there read-only,
  for context.
- The five use the same three-state squares as the twelve — terracotta needed, green done, grey not needed.
  All 185 start terracotta, with their own counters (185 · 0 · 0).
- **The legend is now tabbed** — Engg and Safety (thirteen entries) and Other Improvements (five) — and its
  note explains the three states instead of the old tick convention.
- Both tabs share the `junctions-v1` store; the new keys are `<row>::drn`, `::utcl`, `::lscp`, `::lght`,
  `::clean`.

### v99 (2026-10-30)
The junction register now tracks state in colour, not ticks.
- **Replaced** the twelve checkbox columns with **three-state squares**: terracotta = needed, green = done
  through works, grey = not needed. Every square defaults to terracotta except the 58 the corporation's own
  workbook marks as not needed, which start grey. Click a square to cycle needed → done → not needed.
- **Counters** above the table read 386 needed · 0 done · 58 not needed across 37 junctions, so the
  terracotta-to-green progress is legible at a glance.
- States save in the existing `junctions-v1` store (old boolean values migrate: true → needed, false →
  not needed) and travel in the JSON export.
- **Renamed** the Road surface column to **RSF** and added it to the legend as *Road Surface Quality — a
  condition rating, not an improvement*. The legend now carries all thirteen.

### v98 (2026-10-30)
The junction legend is complete, and a road-surface rating joins the register.
- **Corrected** the twelve expansions from the engineering wing: REF Refuge Island · SH Speed Humps ·
  RM Road Markings · M-REF Median Refuge · CURB Curb Extension · SIGN Signage · HPC High-Raised Pedestrian
  Crossing · MUZ Sidewalk with Multi-Utility Zone · PROP Property Entrance · COM Compact Intersection ·
  RUB Rumble Strips · BUS Bus Stops. Two of the provisional readings were wrong: RUB is rumble strips, not
  road under bridge, and CURB is a curb extension, not kerb correction.
- **Added** a **Road surface** column between BUS and Status — a condition rating rather than an improvement
  type. Click it to cycle Good / Fair / Poor / blank; it saves in the same `junctions-v1` store and travels
  in the JSON export.
- The legend popup now says Road surface is a condition rating, not an improvement. The page widens to
  1260px for seventeen columns.

### v97 (2026-10-30)
A legend for the junction abbreviations, behind a popup.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the hero subline is replaced by a
  **Legend** link that opens a modal listing all twelve improvement types. It closes on ×, on a click
  outside, or on Escape.
- **Seven are confirmed**: REF pedestrian refuge island · RM road marking · M-REF median refuge · CURB kerb
  correction and footpath level · SIGN signage · RUB road under bridge · BUS bus bay.
- **Five are defined nowhere in the suite** — **SH, HPC, MUZ, PROP, COM** — and are shown greyed as
  "not yet defined" rather than guessed. (v48 records that the twelve came from the Dakshina BLR workbook's
  Junctions tab, with no expansions given.) Awaiting confirmation from the engineering wing.
- The modal also explains the tick convention: an open box means needed and not yet done; a filled grey
  square means the corporation's workbook records it as not needed at that junction.

### v96 (2026-10-30)
The Commissioner's 33-junction priority programme is merged into South's Junctions register.
- **Edited** `karnataka/ulbs/bengaluru-south/assets/junctions.html` — the register now holds **37 junctions**:
  the 33 from `BSCC_Major_Junction_Improvements.pdf` in programme order, then the four our own list had that
  the briefing does not cover (S C Bose, Jedimara, Madhavan Park, Subramanyapura Road).
- **Two new columns**: **Status** (Already in hand / Taken up under Suraksha-75 / Proposed) and
  **Priority focus**, both taken from the briefing and editable in place.
- **Duplicates merged**: "Hongasandra MS. Junction" and "Garebavipalya Temple" are now one row, as are
  "Arekere Gate" and "Hulimavu Gate"; both names are kept in the merged row.
- The twelve work-type tick columns are untouched and every existing row id is preserved, so ticks already
  recorded still apply. The page widens to 1180px to hold sixteen columns.

### v95 (2026-10-30)
An empty **40+ FT** column in South's Wards register, right of "Road length (km)" — the total length of road
40 feet and wider per ward. All 72 cells held empty until the figures arrive.

### v94 (2026-10-30)
Ward-wise school counts in South's Wards register — a **Schools (pvt / pub)** column, e.g. "12 / 3". From
`bengaluru_south_boundary_72_wards_743_schools.geojson`: 743 schools, 558 private unaided and 185 public,
every ward holding at least one. Six wards have no public school at all (15, 23, 42, 54, 64, 65). The source
tags only one school as Local Body (BBMP PU College Uttarahalli) against the Commissioner's six — open.

### v93 (2026-10-30)
The corporation pages carry the District Mocha mark instead of City Latte.
- **Edited** 22 pages under `karnataka/ulbs/` — the header logo swaps from `logos/citylatte.png` to
  `logos/dmocha.jpg`, alt text to "District Mocha". (The 11 hubs, the six budget pages, the five reviews.)
- Logo height drops from 170px to **108px**: the District Mocha mark is near-square where City Latte was wide,
  so at 170px it towered over the title.
- **Not changed, flagged for a decision**: the hero eyebrow still reads "CITY LATTE", and the shared footer
  still describes the suite as a City Latte project. If the branding is now District Mocha throughout, both
  should follow.

### v92 (2026-10-30)
Card icons 50% larger (15px to **22px**) and darker — ink colour at full opacity instead of muted grey at 80%;
45% on the five unbuilt cards.
- `v89`–`v93` are applied by one idempotent script, `/scratch/work/apply_ui.py`, run from `rebuild_tree.sh`.
  The UI state is reproducible in one command rather than a hand-patched chain that kept getting lost.

### v91 (2026-10-30)
Tiny icons to the right of each card title — inline SVG, no image files: rupee (Budget), grid (Wards), hammer
(Works), bookmark (Schemes), book (Standards), leaf (Climate Plan), then road, drop, tree, junction cross,
traffic light, train, wind, bin, drain grate, lamp, graduation cap, medical cross and camera. "Budget 2026-27"
shortened to **"Budget 26-27"** to make room; card titles at 24px.

### v90 (2026-10-30)
Card notes restored at **5–8 words** across all eleven hubs, titles enlarged, arrows removed — the notes had
been stripped in v88 and the reversal stands.

### v89 (2026-10-30)
The twin-colour rule under the header restored on all 89 pages under `karnataka/ulbs/` — a 5px gold band over
a 5px red one, taken from `karnataka.html`, with `position:relative` added to the hero so the pseudo-element
has an anchor.

### v88 (2026-10-30)
Bengaluru South's cards were briefly reduced to headings only with 23px titles; reversed in v90.

### v87 (2026-10-30)
The other four Bengaluru corporations are brought up to Bengaluru South's standard.
- **Added** to central, east, north and west: `wards.html` — the GBA ward list (63, 50, 72 and 111 wards)
  with the **Area and Road length columns left blank**, since no road-network figures exist for them yet —
  and `climate.html`, the works and schemes judged climate-relevant.
- **Edited** their `index.html` — the top row is now the same six cards as south:
  Budget · **Wards** · Works · Schemes · Standards · **Climate Plan**, in a six-column grid.
- **Climate judgements**: central 16 of 45 (11 adaptation, 5 mitigation), east 23 of 64 (17/6),
  north 21 of 74 (15/6), west 16 of 64 (10/6). South's own is 17 of 50 (9/8).
- The "why" line on the four new pages is generated from the item's category rather than written per row,
  so it is coarser than south's; it is editable on the page and worth refining where a specific reason matters.
- Tree: 281 files, 263 HTML, zero broken links.

### v86 (2026-10-30)
The Standards page leads with a card for the road-works SOP.
- **Edited** `karnataka/ulbs/bengaluru-south/standards.html` — a document card sits above the register:
  kind, title, scope, date, and an "Open the document" link straight to
  `bangalore-urban/road-works-sop.html`. The grid is three columns, so further standards get their own cards.
- The register table below is unchanged and still records type, scope and updated date.
- The other corporations' standards pages keep the empty register; their cards come when they adopt documents.

### v85 (2026-10-30)
Ward area joins the Wards register.
- **Edited** `karnataka/ulbs/bengaluru-south/wards.html` — columns are now
  **Ward · Area (sq km) · Road length (km) · Population · Note**, with area second and road length moved
  to third.
- **Source**: the same workbook, column I (`area_sq_km`) — **152.1 sq km** across the 72 wards, from
  0.28 sq km (Kumaraswamy Layout) to 18.05 sq km (Talagattapura).
- The summary strip now reads 72 wards · 152.1 sq km · 3,917 km of road.

### v84 (2026-10-30)
The Wards register carries road length; the Kannada names and assembly constituencies are gone.
- **Edited** `karnataka/ulbs/bengaluru-south/wards.html` — columns are now
  **Ward · Road length (km) · Population · Note**.
- **Source for the road length**: `bengaluru_south_corporation_ward_road_km.xlsx`, column G (`road_km`).
  72 wards, **3,917 km** in total, ranging from 10.03 km (Kumaraswamy Layout) to 342.85 km (Talagattapura).
- Kannada names and assembly constituencies removed as asked.
- Rows stay keyed `w-<ward_no>`, so population and note entries already made against a ward keep working.
- The index card note now reads "All 72 wards, with the road length inside each".

### v83 (2026-10-29)
A **Wards** register, and the card moved to second place in the hub's top row.
- **Added** `karnataka/ulbs/bengaluru-south/wards.html` — all **72 wards**, numbered as the GBA numbers
them, each with its Kannada name and assembly constituency, plus blank Population and Note cells the
corporation can fill (saved under `wards-v1`, exported as JSON).
- **Source**: the GBA ward boundary file (`Vonter/blr-gba-data` → `data/wards.geojson`, 368 wards across
the five corporations: South 72, North 72, Central 63, East 50, West 111). South's 72 match its budget page.
- **Edited** the south index — the Wards card is now live and second in the row (Budget · **Wards** · Works
· Schemes · Standards · Climate Plan).

### v82 (2026-10-29)
A **Wards** card in the south hub's top row — shown as "not yet built", since no wards register exists.
The row is now six columns (`hub-grid--six`, with a 3-column step at 1024px). South has 72 wards, taken
from its own budget page.

### v81 (2026-10-29)
The Climate Plan page is built from judgement, not from a copy of the registers.
- **Rebuilt** `karnataka/ulbs/bengaluru-south/climate.html` — it holds only the works and schemes judged
  to be climate action: **17 of the 50** (9 adaptation, 8 mitigation), each with a one-line reason. Roles
  cycle on click, a x drops a row, both saved under `climate-v1`, and the set exports as JSON.
- **Method**: the 50 register rows were reviewed in batches of ten and each judged in or out against the
  register item itself. The judgement is the reviewer's, not the corporation's, and the page says so.
- **Excluded as neutral**: animal facilities, health and welfare schemes, school works, skywalks,
  beautification and road widening — the last noted as arguably maladaptive.
- **Included mitigation is thin and mostly incidental**: the memorial forest, bus/metro transit
  infrastructure, NMT corridors, waste centres, LED streetlights and the EV schemes — which sit alongside
  free fossil-fuel vehicles in the self-employment scheme.
- Working data: `/scratch/work/climate_rows.json` (all 50 rows), `climate_selection.json` (the calls).

### v80 (2026-10-29)
A **Climate Plan** page, and a fifth card in the hub's top row.
- **Added** `karnataka/ulbs/bengaluru-south/climate.html`, and a **Climate Plan** card in the south index's
  top row, now five columns (`hub-grid--five`), in a pale green tint.

### v79 (2026-10-29)
All eleven corporation hubs follow the Bengaluru South layout.
- **Edited** the ten other hubs' `index.html`: a four-card top row (Budget / Works / Schemes / **Standards**),
  the second section titled **Assets and Data**, the five new cards (Waste Management, Storm Drains,
  Streetlights, Schools, Clinics) as "not yet built", and the violations card renamed **Field Data** and
  moved to the end. All 17 cards in the same order as south.
- **Added** a `standards.html` register to each of the ten (empty, with + Add standard).
- **Renamed** `bengaluru-south/assets/violations-map.html` to `field-data.html`, retitled **Field Data**;
  the hub card and the review page's companion card were repointed.
- Tints applied to the live cards in each hub from the same seven-colour palette.

### v78 (2026-10-29)
The hub's second section is renamed **Assets and Data** (was "Assets"), and its standfirst now reads
"the registers of what the corporation owns and maintains, and the data collected on them" — which is
what the section actually holds now that Field Data sits in it.

### v77 (2026-10-29)
A fourth card in the hub's top row: **Standards**.
- **Added** `karnataka/ulbs/bengaluru-south/standards.html` — a register of standard operating procedures
  and design manuals, started with the road-works SOP (type, scope, date). Editable and exportable like
  the other registers; storage key `standards-v1`.
- **Edited** the south index — a Standards card joins Budget, Works and Schemes in the top row, which is
  now four columns (`hub-grid--four`, with the usual breakpoints).

### v76 (2026-10-29)
The Violations map card becomes **Field Data** and moves to the end of the Assets grid, with its note
broadened to "Camera and AI tickets, sensor readings and officer reports, mapped". The page it links to
(`assets/violations-map.html`) keeps its own name and title.

### v75 (2026-10-29)
Pastel-tinted cards on the Bengaluru South hub. Each live card carries a muted tint through a `--tint`
custom property (warm blush, sage, sand, dusty blue, teal, rose, lavender) and `.hub-card` reads
`background:var(--tint,var(--card))`, so an untinted card falls back to white — colour can therefore be
added page by page. The "not yet built" cards keep their dashed border and transparent fill. The hover
state now moves only the border, so a card's tint no longer vanishes under the cursor.

### v74 (2026-10-28)
Bengaluru South's asset list grows by five.
- **Edited** `karnataka/ulbs/bengaluru-south/index.html` — the Assets section gains five cards:
  **Waste Management, Storm Drains, Streetlights, Schools and Clinics**, alongside the existing eight
  (roads, lakes, parks, junctions, signals, metro, air quality, violations map). The grid now holds 13.
- All five show as "Not yet built" (dashed), since no register page exists for them yet. The other
  corporations' indexes are unchanged.

### v73 (2026-10-25)
The shareable letter joins the suite.
- **Added** `work-so-far-letter.docx` at the root — the five-paragraph letter about the work so far.
  It opens on the district void, gives districts and corporations a paragraph each, sets out the
  budget/assets/works/schemes frame and the works-quality principles, and closes on the twin goals.
  Five pages are linked, running from the all-India index down to Bannerghatta Road.
- **Note**: the links in the letter are suite-relative paths, so a recipient needs the folder (or a
  published URL) to follow them.

### v72 (2026-10-25)
The founding vision is recorded as the project's guiding frame.
- **Added** a "Guiding vision" section to this README, taken from the project proposal
  *Public AI — Harnessing Artificial Intelligence for Governance Dashboards + Officer Agents*: the
  twin goals of **public dashboards for citizens** and **officer AI agents for internal
  effectiveness**, with an honest note on where the suite stands against each — goal 1 largely
  served, goal 2 untouched.

### v71 (2026-10-25)
The five new city hubs are now reachable from their district pages.
- **Edited** `karnataka/kalaburagi.html`, `mysuru.html`, `belagavi.html`, `dharwad.html` and
  `dakshina-kannada.html` — each gains a "City Latte — Urban Local Body" card linking to its
  corporation's hub.
- A link sweep over the tree reports zero broken links.

### v70 (2026-10-24)
Five more city corporations get asset registers, each researched from public sources.
- **Added** `karnataka/ulbs/{mangaluru,mysuru,kalaburagi,belagavi,hubballi-dharwad}/`, each with an
  `index.html` hub and four seeded registers under `assets/` — roads, junctions, lakes and parks,
  one researched record each:
  - **Mangaluru** — Sri Mangaladevi Temple Road · Hampankatta Junction · Gujjarakere · Kadri Park
  - **Mysuru** — Sayyaji Rao Road · K.R. Circle · Kukkarahalli Lake · Kuppanna Park
  - **Kalaburagi** — Station Road · SVP Circle (Timmapuri Circle) · Sharnabasaveshwar Lake (Appan Kere) · Public Garden
  - **Belagavi** — Khanapur Road · Kittur Rani Chennamma Circle · Fort Lake (Kote Kere) · Chatrapati Shivaji Maharaj Public Park, Shahpur
  - **Hubballi-Dharwad** — PB Road (NH-4) · Kittur Chennamma Circle, Hubballi · Unkal Lake · Indira Gandhi Glass House Garden
- On each hub the **Budget, Works and Schemes cards read "not yet built"** — these corporations start
  from assets with no budget file, which is what the hub was designed to allow.
- Every register page names its own source. Research drew on public sources (The Hindu, Star of Mysore,
  Karnataka Tourism, Wikipedia, and municipal/academic documents).
- Storage keys namespaced per corporation (`mangaluru-roads-v1` etc.).
- **Fixed** a duplicated "+ Add road" button on the roads registers (Raichur's included).
- **Note**: these five hubs are not yet linked from any district or state page.

### v69 (2026-10-20)
Raichur gets its first asset records.
- **Added** `karnataka/ulbs/raichur/assets/` with four register pages, one record each:
  `roads.html` (NH-167), `junctions.html` (Dr. B.R. Ambedkar Circle), `lakes.html`
  (Aam Talab / Maavina Kere) and `parks.html` (Public Garden, Azad Nagar).
- Built from the Bengaluru South asset templates; storage keys namespaced (`raichur-roads-v1` etc.).
- **Updated** `raichur/index.html` — Roads, Lakes, Parks and Junctions cards now live.
- **Sources**: Karnataka Tourism / Wikipedia (NH-167); OpenStreetMap and local listings (Ambedkar
  Circle); the Aam Talab / Maavina Kere record with the ADB Raichur water-supply IEE; the AMRUT 2.0
  platform for Raichur ward 04 (the park improvement).

### v68 (2026-10-20)
The standardised ULB pattern now covers all six corporations.
- **Applied** to `bengaluru-central`, `-east`, `-north`, `-west` and `raichur`: each now has
  `index.html` (a hub with Budget / Assets / Works / Schemes), `budget.html` (the former
  `dashboard.html`), and seeded `works/works.html` and `schemes/schemes.html`.
- **Asset pages moved** into `assets/` (east, north and west have `assets/junctions.html`); the
  review files' companion links were repointed.
- **Seeded from each budget**, taking the cards from Public Works down and classifying every entry
  as a work (physical asset), a scheme (transfer to people) or neither — neither is dropped:
  central 34 works / 11 schemes · east 53 / 11 · north 56 / 18 · west 56 / 8 · south 35 / 15 ·
  raichur 25 / 3.
- **Raichur is the exception**: its budget is a function-wise expenditure statement, not a goals
  list, so its "works" are the capital-works and maintenance lines and its "schemes" are the three
  development funds (SC/ST, Backward Classes, slum improvement).
- **Entry links repointed**: `karnataka/bangalore-urban.html` (five corporations) and
  `karnataka/raichur.html` now point at `index.html`.
- A link sweep over all six folders reports **zero broken links**.

### v67 (2026-10-20)
The register pages lose their "Seeded from the budget" note block.
- **Edited** `karnataka/ulbs/bengaluru-south/works/works.html` and `schemes/schemes.html` — the note
  paragraph is removed; the standfirst now carries the fact ("Every work on the corporation's assets,
  seeded from the 2026-27 budget speech" / "Financial aid, grants and welfare expenditure, seeded from
  the 2026-27 budget speech"). The source line below the table stays.
- **Fixed** a real bug in both pages: the script block was never being emitted, so the cells were not
  wired and Create JSON did nothing. The script is now included, and the storage keys are
  `works-v1` / `schemes-v1` per the suite convention (exports as `works-edits.json` /
  `schemes-edits.json`).

### v66 (2026-10-20)
The Works and Schemes registers are narrowed to three columns each.
- **Edited** `karnataka/ulbs/bengaluru-south/works/works.html` — now **Work · Asset · Update Note**,
  sorted by asset (Animal facility > Drain > Greening > Health > Lake > Park > Public space > Road >
  Sanitation > School > Streetlight). 35 rows.
- **Edited** `karnataka/ulbs/bengaluru-south/schemes/schemes.html` — now **Scheme · Category ·
  Update Notes**, sorted by category (Education > Health > Sanitation > Welfare). 15 rows.
- The amount, goal, status and beneficiary columns are dropped from the display. Each row still
  keeps its budget goal number in its data keys (`goal-NN`), so a record can still be traced to
  the speech if the goal column is wanted back.
- Only the last column is meant for entry; the first two are the seeded record.

### v65 (2026-10-20)
The Works and Schemes registers are seeded from the budget, and the index links them.
- **Added** `karnataka/ulbs/bengaluru-south/works/works.html` — the **Works register**, seeded
  with the 35 public-works goals from the 2026-27 budget speech (roads 10, parks 5, lakes 4,
  animal facilities 4, schools 3, greening 3, sanitation facilities 2, drains 1, streetlights 1,
  health building 1, public space 1). Columns: work · asset · amount · goal · status · note.
  Storage key `works-v1`.
- **Added** `karnataka/ulbs/bengaluru-south/schemes/schemes.html` — the **Schemes register**,
  seeded with the 15 financial-aid and welfare goals (the whole Welfare card, plus free uniforms
  in Education, Indira Canteen in Health, and the Pourakarmika health check-ups in Sanitation).
  Columns: scheme · category · outlay · beneficiaries · goal · note. Storage key `schemes-v1`.
- Every record carries its **budget goal number**, so it traces back to the speech. Amounts appear
  only where the budget states one (5 of the 35 works; 12 of the 15 schemes). Beneficiary numbers
  and stage checks are deliberately blank — they come from the corporation's own records and the SOP.
- **Updated** `index.html` — the Works and Schemes cards are now live links, so the top row is
  all live.
- The ~28 budget entries that are neither works nor schemes stay in the budget file, to be revisited.

### v64 (2026-10-20)
The south index's top row is filled rather than half empty.
- **Edited** `karnataka/ulbs/bengaluru-south/index.html` — **Budget**, **Works** and **Schemes** now
  sit together in one three-card row at the top, with the **Assets** section below it, in place of
  four separate single-card sections. The three-card row fills its grid, so there is no empty
  column under the hero.
- The Assets section is unchanged: eight cards in a four-column grid.
- Only `index.html` changed; nothing else in the suite was touched.

### v63 (2026-10-20)
Bengaluru South's folder is regrouped under `assets/`, so the folder mirrors the index.
- **Moved** the eight register pages (`roads.html`, `lakes.html`, `parks.html`, `junctions.html`,
  `signals.html`, `metro.html`, `airqual.html`, `violations-map.html`) into `assets/`, and the
  per-road records (`roads/`) into `assets/roads/`. Roads are assets, so the road records sit
  inside `assets/` like every other register.
- **Updated** the links in `index.html` and `review.html` to `assets/…`.
- `index.html`, `budget.html`, `review.html` and `newsletter.html` stay at the corporation level.
- Nothing else needed changing: the road register's own links to its three records still resolve
  (they moved together), and no moved page referenced shared files by relative depth. A full
  link sweep over the folder reports zero broken links.
- The other five ULB folders are unchanged.

### v62 (2026-10-20)
A ULB's entry point becomes a hub, so a corporation can be started without its budget file.
Prototyped on Bengaluru South.
- **Added** `karnataka/ulbs/bengaluru-south/index.html` — the corporation's hub, with four
  blocks: **Budget · Assets · Works · Schemes**. Each block shows cards for the pages that
  exist; where a page doesn't exist the card is shown inert (dashed, *Not yet built*).
- **Renamed** `karnataka/ulbs/bengaluru-south/dashboard.html` -> `budget.html` (same content,
  with a back-link to the index).
- **Updated** the Bengaluru South link in `karnataka/bangalore-urban.html` to
  `ulbs/bengaluru-south/index.html`.
- Live for South today: Budget; under Assets — Roads, Lakes, Parks, Junctions, Signals,
  Metro, Air Quality, Violations map. Works and Schemes are marked not yet built.
- The other five ULB folders still use `dashboard.html`; to be converted once the pattern
  is agreed.

### v61 (2026-10-20)
Every ULB review file now carries the companion-register row.
- **Edited** the five ULB review files (`bengaluru-{central,east,north,south,west}/review.html`) —
  each has the same eight-card **Companion registers** row under its header: Roads, Parks, Lakes,
  Signals, Junctions, Air Quality, Violations map, Metro. Where a page doesn't exist the card is
  inert (dashed, *Not yet built*).
- Live per corporation: south all eight; east, north, west Junctions only; central none.
  `raichur` has no review file.

### v60 (2026-10-19)
State dashboards at the root get simpler names.
- **Renamed** at the root: `<state>-state-dashboard.html` -> `<state>.html` for goa, karnataka,
  kerala, meghalaya, odisha, punjab and tamilnadu, so each matches its state folder.
  `uttar-pradesh` has a folder but no dashboard.
- **Updated** the seven state links in `india.html`.

### v59 (2026-10-19)
The review's companion links become one set of eight cards.
- **Edited** `karnataka/ulbs/bengaluru-south/review.html` — the separate companion-map bar is
  gone; the violations map is now a card in the grid, and **Metro** has been added. The grid
  is eight cards in four columns: Roads · Parks · Lakes · Signals · Junctions · Air Quality ·
  Violations map · Metro.

### v58 (2026-10-19)
The corporation review links out to its asset registers.
- **Edited** `karnataka/ulbs/bengaluru-south/review.html` — added a Companion registers block
  (a card grid) beneath the existing companion-map bar, linking roads, parks, lakes, signals,
  junctions and airqual.

### v57 (2026-10-19)
An air-quality page for Bengaluru South, in the same shape as the other asset pages.
- **Added** `karnataka/ulbs/bengaluru-south/airqual.html` — the seven air-quality stations
  inside the corporation, with Mugilu's latest readings: AQI and band (colour-coded), PM2.5,
  PM10, NO2, SO2, CO, O3, NH3 and the AQLI years-of-life-lost, plus an editable Note column.
  Storage key `airqual-v1`.
- **Stations** (by point-in-polygon against the v56 South boundary): Jayanagar 5th Block, BTM
  Layout and Silk Board (CPCB); JP Nagar 2nd phase, JP Nagar 7th phase, AECS C Block Begur and
  Kaikondrahalli (Airnet/CSTEP). Silk Board is the worst at AQI 189 (moderate).
- **Source**: Mugilu (mugilu.live), mirroring CPCB and Airnet (CSTEP). Snapshot of 19 Oct 2026,
  21:45 IST; readings refresh hourly.

### v56 (2026-10-19)
The five Greater Bengaluru corporation boundaries, held as shapefiles in
`karnataka/bangalore-urban/shapefiles/`.
- **Added** `shapefiles/gba-corporations.geojson`, `gba-corporations.kml` and
  `gba-corporations-shp.zip` — all five GBA corporation polygons in one file, WGS84 / EPSG:4326,
  with name, Kannada name and area in km².
- **Added** one shapefile per corporation:
  `shapefiles/bengaluru-{central,east,north,south,west}-corporation-shp.zip`.
- **Source**: GBA corporation delimitation 2025 (notification of 2 September 2025), via the
  mod-foundation mirror, cross-checked against the independent ward-based mirror in
  `Vonter/blr-gba-data`. Licence ODbL-1.0; credit GBA and OpenCity / Oorvani Foundation. Three
  source rings repaired topologically, changing no area.
- Areas: Central 78.1 · South 156.2 · East 164.1 · West 164.3 · North 160.0 km².

### v55 (2026-10-19)
The quality-of-works SOP moves into the Bengaluru Urban folder, and now carries the
corporation's quality-inspection regime.
- **Moved** `road-works-sop.html` from the suite root to
  `karnataka/bangalore-urban/road-works-sop.html` — the SOP is a Bengaluru-wide (GBA)
  document, so it belongs with the district's pages rather than at the suite root. No
  page linked to it, so no references needed changing.
- **Augmented** the SOP with the quality-inspection regime taken from the GBA's *SOP and
  Best Practices for Quality of Works* (draft, October 2026, Technical Wing, Bengaluru
  South City Corporation): six new sections — quality proportionate to value (six value
  slabs), hold points, critical checks by work type, testing and sampling,
  non-conformance (the NCR and its consequences), and inspection records (the field
  checklist and the bill certificate). The SOP's later sections renumbered 9–13. It is
  now self-contained — the footer is inlined and it loads no external script, so it
  opens correctly on its own.
- **Added** a third tab, **Works**, to each road record (`roads/bannerghatta-road.html`,
  `roads/sarjapur-road.html`, `roads/orr.html`): one row per segment, carrying the SOP's
  eight hold points as tick columns plus Work, Slab, Tests, NCR and DLP. This is where
  the stage quality checks are recorded; the Segments tab continues to carry the asset
  checks.

### v54 (2026-10-17)
Bengaluru South's road records grow to three, and the Metro page becomes a working
station register.
- **Added** `karnataka/ulbs/bengaluru-south/roads/sarjapur-road.html` — the second
  road-quality record: 13 junctions (west to east) and 12 segments, in the same
  junctions/segments tab layout as Bannerghatta. Junctions located automatically from
  OpenStreetMap and geocoded via Nominatim, ordered by longitude; contract scope not
  yet supplied, so every improvement box starts open. Storage key `road-sarjapur-v1`.
- **Added** `karnataka/ulbs/bengaluru-south/roads/orr.html` — the Outer Ring Road
  record (the Iblur – Jayadeva stretch): 4 junctions and 3 segments. Seeded from the
  Iblur and Jayadeva coordinates already held on the Sarjapur Road and Bannerghatta
  Road records; Silk Board and HSR Layout geocoded. Storage key `road-orr-v1`.
- **Edited** `karnataka/ulbs/bengaluru-south/roads.html` — road names made read-only
  (only the Length, note and History cells stay editable), and the Bannerghatta Road,
  Sarjapur Road and ORR (Iblur - Jayadeva) rows now link to their record pages.
- **Edited** `karnataka/ulbs/bengaluru-south/metro.html` — the Metro page is now a
  station register. Five line tabs (Purple removed, Pink added) carrying 48 South
  Bengaluru stations: Orange 8, Green 13, Yellow 16, Blue 4, Pink 7. Multimodal
  Integration is five tick-boxes per station (AUTX autos & taxis, BUS, FOOT footpaths,
  CYC cycles, CARBK cars & bikes) with a legend above the tabs; the Area Improvement
  column was removed for now. The five interchange stations (RV Road, Jaya Prakash
  Nagar, JP Nagar 4th Phase, Central Silk Board, Jayadeva Hospital) appear on both
  their lines, flagged with an INTERCHANGE chip.

### v53 (2026-10-08)
Bengaluru South's lakes gain their corporation data and a development checklist, and
the road-works SOP is added at the suite root.
- **Edited** `karnataka/ulbs/bengaluru-south/lakes.html` — the 50-lake list is filled
  from the corporation's lake KML (`bangalorelakes-lakes.kml`) and carries three
  development tick-boxes:
  - The **Area** column is filled from the KML's `Area-1` field (acres), matched by
    name — 38 of the 50 lakes; the column is retitled "Area (acres)".
  - Three tick-box columns added — **Fencing**, **Walk path**, **Sewage-free** — in
    the junctions-page style (the same narrow centred columns, checkbox wiring, the
    `lakes-v1` storage key and the Create-JSON export).
  - The **Current note** and **History** columns were removed (the note had held the
    KML's `Status` values; History had no source).
  - 11 rows have no counterpart in the KML and stay blank: Chandrasekharapura,
    Chikka Begur 2, Dodda Kamanahalli, IDBI Lt (Subbarayana Kere), ISRO Layout, ITI
    Layout, K K Halli, Kudlu AECS Layout, Mestripalya, SS Palya, Yelenahalli.
- **Added** `road-works-sop.html` at the suite root — a Standard Operating Procedure
  for road works (new construction and maintenance), built on the three principles:
  unalterable digital proof, outcome-based financial incentives and distributed
  verification. Seven sections: the three principles; a six-stage works lifecycle
  (plan and design -> pre-work baseline -> execution -> completion and outcome
  measurement -> defects-liability period -> monitoring and renewal); the
  record-to-sheet-to-dashboard data map; payment milestones; verification sources and
  the reconciliation rule; roles; and the dashboard view. Loads the root
  `shared-footer.js`.

### v52 (2026-10-07)
The weekly newsletter becomes a live page, and the first road-quality record.
- **Added** `karnataka/ulbs/bengaluru-south/newsletter.html` — the newsletter as an HTML
  page in the suite style (previously a PDF): four theme cards, the ticket table, four
  ways to report.
- **Added** `karnataka/ulbs/bengaluru-south/roads/bannerghatta-road.html` — the first
  road-quality record. Every road is junctions + segments: the junctions tab (imported
  from the register by slug, with contract scope) and the segments tab (six checks).
- **Changed** `karnataka/ulbs/bengaluru-south/junctions.html` — three junctions
  standardised: Arekere Gate, Hulimavu Gate, Jedimara (names and slugs).

### v51 (2026-10-05)
Bengaluru South road-violations map, linked from the review:
- **Added** `karnataka/ulbs/bengaluru-south/violations-map.html` — an interactive Leaflet
  map built from `BSCC_Tickets.xlsx` (sheet "BSCC Main Roads"): 245 of the 4,893
  camera/AI-detected violations on the 75 km main-road network (every 20th point),
  coloured by domain (Encroachment, Solid Waste, Pothole, Broken Footpath, Unmaintained
  Manholes), with click-through popups that open each ticket. Basemap is Esri (satellite /
  street / none switcher) — OpenStreetMap and CARTO tiles were dropped as they block or
  key-gate locally-opened pages.
- **Linked** the map from `karnataka/ulbs/bengaluru-south/review.html` via a "Companion
  map" card under the header.

### v50 (2026-10-03)
Bengaluru junction pages carry the 12 improvement types as tick-boxes, for all four corporations:
- **Reworked** `karnataka/ulbs/bengaluru-south/junctions.html` to its settled form — the
  Junction column plus the 12 improvement types (REF, SH, RM, M-REF, CURB, SIGN, HPC, MUZ,
  PROP, COM, RUB, BUS) as tick-box columns; the Status of Improvement column removed. Using
  the Dakshina BLR workbook's Junctions tab, each junction's *not-needed* improvements show
  as grey filled squares and the *needed* ones are left open to be ticked during monitoring.
- **Added** the same junctions page (empty) to `bengaluru-north/`, `bengaluru-west/` and
  `bengaluru-east/` — no data yet, so every box is open there. Each file stores its state
  under its own key (`junctions-north-v1` etc.).
- **Fixed** the add-row button on `signals.html` and `metro.html`, which still emitted the
  old column keys.

### v49 (2026-10-03)
- **Corrected** the junction improvement-type list on
  `karnataka/ulbs/bengaluru-south/junctions.html`: the eleventh type is **RUB** (it had
  been labelled RUM). The column header, the cell keys and the add-row list were updated.

### v48 (2026-10-03)
Junctions page carries the 12 junction-improvement types as tick-boxes:
- **Reworked** `karnataka/ulbs/bengaluru-south/junctions.html`: added the 12 improvement
  types experts identified — REF, SH, RM, M-REF, CURB, SIGN, HPC, MUZ, PROP, COM, RUM,
  BUS — as checkbox columns, so each junction records which improvements are to be
  carried out. The 16 junctions and the Status of Improvement column are retained; the
  tick states persist in localStorage and travel in the Create JSON export.
- **Fixed** the add-row button in `signals.html` and `metro.html`, which still emitted
  the old column keys (a string-mismatch left by an earlier edit) — it now creates the
  correct fields for each page.

### v47 (2026-10-03)
- **Fixed** the stale `<title>` on `karnataka/ulbs/raichur/dashboard.html`: it read
  "Bengaluru South City Corporation Budget 2026-27" although the page is Raichur's
  dashboard (whose own heading already said "Raichur City Corporation"). Now reads
  "Raichur City Corporation Budget 2026-27".

### v46 (2026-10-03)
All corporation pages grouped into their own directories under `karnataka/ulbs/`:
- **Moved** each corporation's dashboard and review into a folder named for it, dropping
  the ULB prefix from the filenames — `bengaluru-central/`, `bengaluru-north/`,
  `bengaluru-east/`, `bengaluru-west/` (each with `dashboard.html` + `review.html`) and
  `raichur/dashboard.html` (Raichur has no review). Mirrors the `bengaluru-south/`
  layout set in v45, so all five corporations now follow one shape.
- **Updated references**: the four corporation links in `karnataka/bangalore-urban.html`
  and the corporation link in `karnataka/raichur.html` now point into the new folders;
  the moved pages' logo and `shared-footer.js` paths were corrected for the extra level.
- Internal storage keys / export filenames renamed to the new base names (`review-v1`,
  etc.).

### v45 (2026-10-03)
Bengaluru South grouped into its own directory, with the new road/lake asset pages:
- **Moved** `karnataka/ulbs/bscc-south.html` -> `karnataka/ulbs/bengaluru-south/dashboard.html`
  and `karnataka/ulbs/bscc-south-review.html` -> `karnataka/ulbs/bengaluru-south/review.html`.
  The ULB name is dropped from the filenames now that the directory carries it.
- **Added** six browser-editable asset pages to `karnataka/ulbs/bengaluru-south/`:
  `roads.html`, `lakes.html`, `junctions.html`, `signals.html`, `parks.html`, `metro.html`
  (metro carries one table per line — Purple, Orange, Green, Yellow, Blue). Each is
  self-contained: click-to-edit cells persisted in localStorage, a "Create JSON" export
  panel, per-row delete, and an add-row button. These supersede the earlier standalone
  pilot files (`bangalore-road-history.html`, `bengaluru-south-*`, `bangalore-south-*`).
- **Updated references**: `karnataka/bangalore-urban.html` now points to
  `ulbs/bengaluru-south/dashboard.html`; the moved pages' logo and `shared-footer.js`
  paths were corrected for the extra directory level, and `shared-footer.js` now derives
  its logo path from its own location so it works at any depth.
- Internal storage keys / export filenames renamed to the new base names
  (`review-v1`, `roads-v1`, `lakes-v1`, `junctions-v1`, `signals-v1`, `parks-v1`, `metro-v1`).

### v44 (2026-10-01)
Mangaluru KDEM card extended to Udupi:
- **Added** the Mangaluru KDEM cluster card to `karnataka/udupi.html` — the
  card markup, the KDEM card CSS block (Udupi's stylesheet did not carry it
  yet), and the KDEM source note in the page footer, all mirrored exactly
  from `karnataka/dakshina-kannada.html`. It links to
  `karnataka/missions/kdem-mangaluru.html`. Udupi is the second district of
  the Mangaluru cluster (the cluster page describes it as spanning Dakshina
  Kannada, Udupi and Manipal).
- **No change** for the HDB cluster card requested on Belagavi: it is already
  present on `karnataka/belagavi.html` (and `dharwad.html`).

### v43 (2026-10-01)
KDEM cluster cards on the district pages, and the state dashboard's KDEM card
tightened:
- **Added** a KDEM cluster card to `karnataka/uttara-kannada.html`: a card with
  the header bar "Karnataka Digital Economy Mission" and, below it, the
  Mangaluru cluster content exactly as the KDEM mission dashboard shows it
  (Established; Fintech, ESDM, data centres — the Silicon Beach of India;
  250+ companies, 28,000 jobs, ₹40,000 Cr exports by 2034, AI DC hub). The
  card links to `karnataka/missions/kdem-mangaluru.html`.
- **Replaced** the older, long "State Mission (KDEM)" card (intro + goal rows +
  roles + note) on the cluster district pages with that same tight card:
  `mysuru.html`, `tumkur.html`, `kalaburagi.html`, `shivamogga.html`,
  `dharwad.html` and `belagavi.html` (the last two both carry the one
  Hubballi-Dharwad-Belagavi cluster card). None of these link anywhere, since
  their clusters have no KDEM cluster page yet. `dakshina-kannada.html` was
  converted too; it links to `kdem-mangaluru.html` (its cluster has a page).
- **Edited** `karnataka-state-dashboard.html`, in the KDEM card: the seven
  cluster links to district dashboards removed (cluster names now plain text),
  the whole card now links to the KDEM master-board, the "Open the KDEM
  master-board" line removed, and the second description paragraph removed.
- House convention: a district page that anchors a KDEM cluster carries a KDEM
  cluster card, header "Karnataka Digital Economy Mission", content mirroring
  the mission dashboard's card for that cluster, linked only when a
  `kdem-<cluster>.html` page exists.

### v42 (2026-10-01)
First KDEM cluster page, first Meghalaya district review, and per-bullet notes
on the South corporation review:
- **Added** `karnataka/missions/kdem-mangaluru.html` — the first KDEM cluster
  page, in the suite's house structure (hero, Cluster Baseline KPIs, Talent &
  Technology, Momentum, Why Mangaluru, Recognition, Leading Companies), built
  from the Silicon Beach Program "Mangaluru Fact Sheet" (as on 1 July 2026).
  The region includes Udupi and Manipal, so the page spans Dakshina Kannada and
  Udupi. The fact sheet's promotional layout was reorganised into the house
  baseline/targets structure at Ashwin's instruction.
- **Added** `karnataka/missions/mangaluru-companies.png` — the company-logo
  strip from the fact sheet. The heading sits directly on the logos in the PDF,
  so the two logo rows were cropped cleanly between the heading and them
  (22 logos; the heading is excluded). The page references it as a sibling file.
- **Edited** `karnataka/missions/kdem.html`: the Mangaluru
  card now opens `kdem-mangaluru.html` (was `../dakshina-kannada.html`). The
  other five cluster cards — Mysuru, Kalaburagi, Shivamogga, Tumakuru and
  Hubballi-Dharwad-Belagavi — have had their district-dashboard links turned
  off: the anchor wrappers and external-link icons were removed, and the two
  "card ->" links in the Hubballi-Dharwad-Belagavi card were removed. Cluster
  pages for those five will be built as their fact sheets arrive, and their
  links switched on then (Ashwin's instruction). The cluster-card section intro
  was reworded to match.
- **Added** `meghalaya/ri-bhoi-review.html` — the first Meghalaya district
  review file, and the first district review built in the second-generation
  format outside Karnataka: 22 items in 7 topic groups (Byrnihat and clean air;
  roads, drainage and the corridor; the airport and logistics; water supply;
  Umiam lake and tourism; farms, mandarin and bamboo; the border and the
  district). Each item is a data question plus a dated monthly publication
  directive (1st/15th/20th/25th). Content from MSPCB and CPCB records, Tourism
  and Transport statements, NHIDCL and AAI updates, and ICAR/MBMA reports.
- **Edited** `meghalaya/ri-bhoi.html`: district review bar added under the hero
  (hidden until review state exists), linking to ri-bhoi-review.html, key
  `ri-bhoi-review-v1`, N=22 — same pattern as the Karnataka district reviews.
- **Edited** `karnataka/ulbs/bscc-south-review.html`: a note field was added
  under every bullet in the itemised questions (66 fields, ids `n<i>b<k>`),
  saved in localStorage and carried in the JSON export/import alongside the
  per-item notes. The other four corporation reviews still carry a single note
  per item.

### v41 (2026-09-24)
All five corporation review files restyled to the second-generation question
conventions (Ashwin approved the South restyle first, then "do this for the
other corporations in Bangalore too, and then zip the whole lot"):
- **Reworked** all five `karnataka/ulbs/*-review.html` files — bscc-south
  24→18 items; bccc-central, bncc-north, bwcc-west and becc-east 25→19 each.
  Kept: the four content groups (Core Budget, Citizen-Watchable Goals,
  Beneficiary-Verified Goals, Administration-Only Goals), the itemised
  sub-heads with their goal-numbered bullets, q-meta lines, localStorage keys
  and JSON export.
- **Applied the settled question style to every item**: a terse data question
  posed directly to the corporation, ending with a monthly publication
  directive on a fixed date — the 1st (collections, welfare payments, revenue
  instruments, citizen-interface usage), the 5th (works tendered/awarded/
  completed, internal systems), the 10th (SWM tonnage, health facilities,
  sanitation, animals, schools, worker package), the 15th (ward work
  updates — same as the district file), the 20th (roads, flood control,
  lakes, green cover), the 25th (pedestrian/skywalk works, markets, flyovers
  and transit, landmarks, public places, land/TDR register).
- **Removed** the Role-based Actions group (6 roles per file — their territory
  is covered by the topic questions) and the subtitle line under the title.
- Ward-money items mirror the district file's wording: "Put all NN ward lists
  of works online with their ward committees. Publish every ward's work
  updates on the 15th of each month."
- ULB review files remain deliberately unlinked from every other page (v39
  decision, unchanged). File set and entry count identical to v40.

### v40 (2026-09-21)
First **second-generation district review file** — the Bengaluru Urban one for
the district in-charge minister, built through many iterative rounds of
Ashwin's edits:
- **Added** `karnataka/bangalore-urban-review.html` (25 items, 8 topic groups:
Mobility, Water supply quality and sewerage, Roads drains and streetlights,
Waste management, Public education, Public health, Animal welfare, The five
corporations). Started as a Raichur/Udupi-style mirror of the dashboard cards;
then scoped strictly to the minister's purview — dropped BDA, ITIR, IT/BT,
BMRDA, focus industries, HDI/housing goals, and BMTC buses/depots (bus stops
and shelters stay; they are corporation assets).
- **Settled question style** (supersedes the older formats for future district
reviews): each item poses the data question directly to the agency, then a
short goal/action sentence, then a monthly publication directive with a fixed
date — the 1st (last-mile plans, tax collections), the 7th (bus stops — "Bus
Day as in the past"), the 15th (ward work updates), the 20th (arterial
improvement plan), the 25th (elevated corridors). Goals capped at 18 months
(horizon March 2028). No "ask for..." self-guidance; no subtitle line under
the title.
- **The five corporations** group is public information only: the Five
Corporations Scorecard (first next month, then monthly), the 369 ward works
lists online within 2 months, and tax collections-to-date against targets.
- Role-based Actions group removed (to be captured in the topic sections);
blackspot question dropped.
- **Edited** `karnataka/bangalore-urban.html`: district review bar under the
header (hidden until review state exists), linking to
bangalore-urban-review.html, key `bangalore-urban-review-v1`, N=25 — same
pattern as raichur.html/udupi-review.html.
- Known and left as-is: `karnataka/ulbs/rcc.html` still carries a stale
"Bengaluru South City Corporation" `<title>` from the page it was cloned
from (Ashwin: leave it).

### v39 (2026-09-21)
Corporation Review files for all five GBA corporations (Ashwin: "make these
for the other three corporations too — north, west and east", then "zip it
all up. But don't link to the ULB review files from any of the other
pages"):
- **Settled the review format** via Ashwin's edits on the BSCC South draft:
  5 groups, no Outside Views section — Core Budget (4 plain questions),
  Citizen-Watchable Goals (9 itemised sub-heads), Beneficiary-Verified Goals
  (3), Administration-Only Goals (3), Role-based Actions (6 roles × 3
  sub-actions each). One-line subtitle: items are from the Corporation Budget
  for 2026-27; typed notes persist in the browser until shared.
- **Reworked** `karnataka/ulbs/bscc-south-review.html` to the settled format:
  24 items, 5 groups (from the v38 draft's 28 items / 6 groups).
- **Added** `karnataka/ulbs/bccc-central-review.html` — Bengaluru Central,
  25 items.
- **Added** `karnataka/ulbs/bncc-north-review.html` — Bengaluru North, 25
  items (flood-control sub-head; wide individual-beneficiary welfare list;
  D.P.S. worker regularisation).
- **Added** `karnataka/ulbs/bwcc-west-review.html` — Bengaluru West, 25 items
  (constituency-landmarks sub-head for its many named local projects; ₹490
  Cr welfare programmes).
- **Added** `karnataka/ulbs/becc-east-review.html` — Bengaluru East, 25 items
  (flyovers-and-transit sub-head; flood control tracking the 20 remaining
  flood-hit areas; no education section exists in its budget page, so the
  ninth sub-head is Public Places instead of schools).
- Each review file uses its own localStorage key (`<corp>-review-v1`), JSON
  export named `<corp>-review-answers.json`, progress counter "N of N
  reviewed". Corporation-specific figures verified against each corporation's
  budget page (receipts/expenditure tables, ward counts, goal lists).
- **Removed** the corporation review bars that had been wired into the five
corporation budget pages (bscc-south.html, bccc-central.html, bncc-north.html,
bwcc-west.html, becc-east.html). The five ULB review files are deliberately
NOT linked from any other page in the suite — standalone, reached by direct
URL only (Ashwin's instruction). District review links (e.g.
raichur.html → raichur-review.html) are unchanged.
- Known quirk, kept as-is in all four new pages: each speech numbers more
goals than the dashboard transcribes (BSCC 111→107, BCCC 91→87, BNCC
147→143, BWCC 115→111, BECC 111→107).

### v38 (2026-09-21)
First **Corporation Review file** (Ashwin: review files inside `karnataka/ulbs/`
for the Commissioner and Mayor — distinct from the district in-charge
minister's district review sheets; later these may also be exposed to the
district minister):
- **Added** `karnataka/ulbs/bscc-south-review.html` — Bengaluru South City
  Corporation review, 28 items in 6 groups: Core Budget (5), Citizen-Watchable
  Goals (9), Beneficiary-Verified Goals (3), Administration-Only Goals (3),
  Role-based Actions (6, with 18 sub-actions), Outside Views (2). Items draw on
  the corporation budget dashboard (bscc-south.html), the Budget Speech 2026-27
  (goal numbers cited per item) and press coverage (TOI 28 Mar 2026; the
  corporation's 7-point action plan, May 2026).
- The citizen-watchable / beneficiary-verified / administration-only grouping
  is the dashboard's editorial assessment of how each goal can be verified.
- Same mechanics as the district review sheets: progress counter,
  browser-persisted notes (localStorage key `bscc-south-review-v1`), JSON
  import/export.
- **Edited** `karnataka/ulbs/bscc-south.html`: corporation review bar under the
  hero (hidden until review state exists) linking to the review file and
  sharing the same localStorage key.
- Known quirk kept as-is: the speech numbers 111 goals but points 10-13
  (Finance and Accounts) were never transcribed to the dashboard, so it lists
  107 (Ashwin: not critical, leave it).

### v37 (2026-09-21)
Built from v36 with these renames (Ashwin: Tamil Nadu is one word "tamilnadu",
and follow the suite naming convention):
- **Renamed** the state dashboard `tamilnadu.html` →
  **`tamilnadu-state-dashboard.html`** (now matches the
  <state>-state-dashboard.html convention).
- **Renamed** the district folder `tamil-nadu/` → **`tamilnadu/`**. All 38
  district links inside the state dashboard updated; district page contents
  unchanged (they reference only ../logos/ and ../shared-footer.js).
- Updated the india.html TN card link to `tamilnadu-state-dashboard.html`.
- Earlier version entries below still mention the old paths
  (`tamil-nadu/`, `tamil-nadu-state-dashboard.html`, `tamilnadu.html`);
  those were correct at the time — the names above are current.

### v36 (2026-09-21)
Built from v35 with this change:
- **Renamed** the TN state dashboard from `tamil-nadu-state-dashboard.html`
  to **`tamilnadu.html`** (Ashwin's preferred name; the suite-convention name
  was used in v33-v35). Updated the india.html TN card link accordingly.
  NOTE: this is a deliberate exception to the <state>-state-dashboard.html
  convention. The `tamil-nadu/` district folder keeps its hyphenated name.

### v35 (2026-09-21)
Built from v34 with this change:
- **Edited** `tamil-nadu/thoothukudi.html`: literacy baseline updated from
  77.1% to **86.2%** (Census 2011 value), aligning it with the other 37 TN
  pages (Ashwin: "Let's use the Census literacy figures for Thoothukudi").

### v34 (2026-09-20)
Built from v33 with these changes — **Tamil Nadu full build** (Ashwin: "make
all the district files for Tamilnadu... and also a tamilnadu.html page at the
top level"):
- **Added 37 district pages** in `tamil-nadu/` (all 38 TN districts now
  present; thoothukudi.html existed from v32). All follow the thoothukudi
  8-card template with identical CSS.
- **Added** `tamil-nadu-state-dashboard.html` at the root — named per suite
  convention (<state>-state-dashboard.html) rather than the literal
  "tamilnadu.html"; the india.html TN card already linked to this name.
  Ranks all 38 districts by PCI with links to each district page.
- **Data methodology (v34 pages):** GDDP figures are the official TN DES
district income estimates 2023-24 (current prices, provisional). District
  PCI is GDDP-based (GDDP &divide; district population estimate) — this
  reproduces thoothukudi's existing ₹2.63L exactly. Literacy: Census 2011.
  2026 population projections, literacy/urbanisation for post-2019 split
  districts (Chengalpattu, Kancheepuram, Vellore, Ranipet, Tirupathur,
  Villupuram, Kallakurichi, Tirunelveli, Tenkasi, Nagapattinam,
  Mayiladuthurai) are derived estimates, disclosed in page data-sources.
- **Known data note (resolved in v35):** thoothukudi.html originally showed
  literacy 77.1%; corrected to the Census 2011 value (86.2%) in v35.

### v33 (2026-09-20)
Built from v32 with these changes:
- **Edited** `india.html`: added a **Tamil Nadu state card** to the state
  grid (7th card). Tagline: "Land of temples — and India's manufacturing
  powerhouse"; 38 districts badge; links to `tamil-nadu-state-dashboard.html`.
- **Note:** the card's link target (`tamil-nadu-state-dashboard.html`) does
  NOT exist yet — it is a placeholder until the TN state dashboard is built.
- **Not done (deliberately):** no Tamil Nadu district files were built
  (Ashwin: "don't build any of the district files yet"). Only
  `tamil-nadu/thoothukudi.html` exists (from v32).

### v32 (2026-09-20)
Built from v31 with these changes:
- **Removed** the `fun/` directory entirely (contained
  `districts-pci-map-animated.html` and `all-districts-by-pci.html`). They can
  be restored from the v31 zip if ever needed.
- **Added** three new pages:
  - `kerala/ernakulam-review.html` — district development review page
  - `tamil-nadu/thoothukudi.html` — new state folder (first Tamil Nadu page)
  - `uttar-pradesh/hardoi.html` — new state folder (first Uttar Pradesh page)
- **Decision:** the three new pages remain standalone — NOT linked from
  `india.html` or any state dashboard. Reached by direct URL only. Ashwin
  confirmed this deliberately ("let them remain standalone for now").

### v31 (baseline, uploaded 2026-09-20)
- 150 entries. States covered: kerala (14 districts), punjab (23), odisha
  (30), karnataka (31 districts + ULB/panchayat/mission/regional pages),
  goa (2), meghalaya (11). (Tamil Nadu 38 and Uttar Pradesh 1 were added in
  v32+.)
- State-level dashboards at root: `karnataka-state-dashboard.html`,
  `kerala-state-dashboard.html`, `odisha-state-dashboard.html`,
  `punjab-state-dashboard.html`, `goa-state-dashboard.html`,
  `meghalaya-state-dashboard.html`. All-India index: `india.html`.
- Karnataka extras: `ulbs/` (Bengaluru zone pages + rcc), `missions/`
  (KDEM mission dashboard + review), `panchayats/` (raichur-zp), three
  regional dashboards (kalyana-karnataka, coastal, malnad), and review pages
  (`udupi-review.html`, `raichur-review.html`, `kdem-review.html`).

## Structure & conventions

- One folder per state, lowercase (e.g. `kerala/`, `tamilnadu/`,
  `uttar-pradesh/` — multi-word state names hyphenated, EXCEPT Tamil Nadu
  which uses the single word `tamilnadu/` and `tamilnadu-state-dashboard.html`
  per Ashwin's preference).
- District pages: `<district>.html` inside the state folder (e.g.
  `kerala/alappuzha.html`). Multi-word districts hyphenated
  (e.g. `shaheed-bhagat-singh-nagar.html`).
- Review pages: `<district>-review.html` in the state folder (same pattern
  as Karnataka's). The **second-generation district review format** is
  `karnataka/bangalore-urban-review.html` (v40): topic-grouped, purview-
  scoped, each item a data question + action + dated monthly publication.
  Raichur/Udupi reviews remain in the older first-generation format.
- KDEM cluster cards: district pages that anchor a KDEM cluster carry a card
  headed "Karnataka Digital Economy Mission", with the cluster content the
  mission dashboard shows (v43). Linked only where a kdem-<cluster>.html page
  exists (so far only Mangaluru).
- KDEM cluster pages: `karnataka/missions/kdem-<cluster>.html` (first is
  kdem-mangaluru.html, v42), built from the cluster's fact sheet in the house
  structure. The mission dashboard's cluster cards link to these where they
  exist; the rest are unlinked until their fact sheets arrive.
- Corporation review pages: `<corporation>-review.html` inside
  `karnataka/ulbs/` (bscc, bccc, bncc, bwcc, becc — for the
  Commissioner/Mayor, not the district minister). **Deliberately unlinked**
  from every other page since v39; reached by direct URL only. All five were
  restyled to the second-generation question format in v41 (data question +
  dated monthly publication, no role-actions group, no subtitle). From v45,
  Bengaluru South's pages live one level deeper in
  `karnataka/ulbs/bengaluru-south/` — `dashboard.html` and `review.html`, plus
  the asset pages `roads.html`, `lakes.html`, `junctions.html`, `signals.html`,
  `parks.html`, `metro.html`.
- Sub-sections that need their own footer keep a local `shared-footer.js`
  (root has one too; `karnataka/ulbs/` and `karnataka/panchayats/` have
  their own).
- District/review pages live one level below the root and reference
  `../logos/...` and `../shared-footer.js`.
- Dashboard pages track district development indicators including a PCI
  (performance) metric.

## Open items / possible next steps

- Future district review files should follow the Bengaluru Urban
  second-generation format (v40) — topic-scoped to the minister's purview,
  data question + action + dated monthly publication per item. Raichur and
  Udupi reviews still use the older format and have not been converted
  (Ashwin has not asked).

- Corporation review files exist for all five GBA corporations (bscc, bccc,
  bncc, bwcc, becc) but NOT yet for Raichur's rcc. They are deliberately
  unlinked from the rest of the suite (v39); later also expose corporation
  reviews to district in-charge ministers (e.g. linked from the district
  review sheets).
- Tamil Nadu is now complete (38 districts + state dashboard, linked from
  the india.html TN card).
- Uttar Pradesh: only `uttar-pradesh/hardoi.html` exists (v32, standalone);
  no state dashboard, no india.html card, no other district pages yet.
- The v32 pages (kerala/ernakulam-review.html, uttar-pradesh/hardoi.html)
  remain unlinked from the dashboards ("standalone for now").
- Mangaluru cluster district coverage is recorded inconsistently: the cluster
  page (`kdem-mangaluru.html`) spans Dakshina Kannada + Udupi, but the state
  dashboard, mission dashboard and review checklist all count Mangaluru as a
  single district (7 cluster districts in total), and the district card sits
  on Dakshina Kannada + Uttara Kannada. The card was added to Udupi in v44;
  the Uttara Kannada card is unresolved.

- `karnataka/ulbs/bengaluru-south/lakes.html` (v53): 11 rows have no counterpart in
  the corporation's lake KML (listed under v53) — to resolve when the corporation's
  names are reconciled. The three tick-boxes start empty for field monitoring; the
  KML's `Lake Boundary` and `Sewage` fields could pre-seed Fencing and Sewage-free if
  wanted. The KML itself is source data and is not bundled in the zip.
- `karnataka/bangalore-urban/road-works-sop.html` (v55) is not yet linked from any
  other page — a candidate to link from the roads pages and the corporation dashboards.
  The v54 zip carried the older, pre-augmentation SOP at the suite root; v55 carries
  the current one at its new path.

- `karnataka/ulbs/bengaluru-south/metro.html` (v54) lists 48 stations across the five
  southern lines; stations falling outside the corporation are to be pruned later. The
  northern ends of the Blue and Purple lines, and the Pink Line's non-southern
  stations, are not listed.
- The road records' junction coordinates (Bannerghatta, Sarjapur, ORR) are locality
  centroids from Nominatim, not surveyed points — to be firmed up.

## Working preferences

### A map page, and the boundary question (v116)

`bengaluru-south/map.html` — one page, one map, a layer panel: the **corporation
boundary** (one polygon), **ward boundaries** (72), and the located **lakes,
junctions, air-quality stations and metro stations** as toggles. Only the boundary
is on by default. The three register layers are **linked** to their pages, and a
**Quick links** sit below the layers as small rounded rectangles (6px corners,
28px tall — pills were tried first and looked too heavy), two to a row — **Roads** and
**Parks** live, **Schools** and **Clinics** as dashed placeholders with no link,
because those pages do not exist yet.

Metro: **42 of the 47 stations carry coordinates**; the layer draws **37 pins**
because five interchanges appear on two lines each. The five without coordinates are
all Orange line and **not yet built** — Dwarka Nagar, Hosakerahalli, Kamakya Bus
Depot, Kadirenahalli, JP Nagar 5th Phase. The map panel simply reads **"42 stations"** — Ashwin's
instruction: no ratios, since more will be added as they are built.

The seven air-quality stations were **geocoded for this page** (Nominatim, from the
station names in `airqual.html`), so their pins are neighbourhood-level, not the
instruments' surveyed positions. A **Map card** sits first in the Assets
grid, pointing at it.

Geometry comes from **OpenStreetMap via Nominatim**, not from the corporation:
- the boundary polygon resolves as "Bengaluru South City Corporation" (2,826
  points, simplified to ~1,400 in the page);
- **all 72 wards** have a polygon. The first pass got 67: the five misses (Ejipura,
  Beguru, Gottigere, Konanakunte, Hulimavu) were a quirk of the query, not missing
  data — qualifying them with ", Bengaluru South City Corporation, Karnataka" sent
  Nominatim to a shop or a bus stop, while the bare name ", Bengaluru, Karnataka"
  returns the administrative polygon. Lesson: try the unqualified name before
  concluding a boundary does not exist.
- **The wards nest inside the boundary — measured, not eyeballed.** A
  point-in-polygon test puts **all 73 ward polygons' centres inside** the boundary,
  and excludes Majestic, Cantonment, Varthur, Whitefield, Hebbal, Electronic City,
  Bommasandra, Kumbalagodu, Kengeri, Yeshwanthpur and Indiranagar. (An earlier note
  in this file claimed the opposite, from misreading a screenshot: the basemap
  labels of Varthur and Majestic were visible on the tiles, not inside the polygon.
  Ashwin corrected it. **Read the geometry, not the picture.**)
- Overpass is blocked in this sandbox; Nominatim answers, and ward names resolve
  reliably when qualified with ", Bengaluru South City Corporation, Karnataka".

**Both need checking against the official delimitation before they are shown as
fact** — OSM's ward lines are a community survey, not the corporation's own.

### Locating the lakes (v116)

Of the 38 lakes without coordinates, **19 were found in OpenStreetMap** by name
(three query variants each: "<name> Lake", "<name>", "<name> kere", all bounded to
the city). **15 were applied**, taking the register from 12 located to **27 of 50**.
Four were held back deliberately:
- **Mylasandra, Sompura and Subramanya** matched points that fall **outside the
  corporation boundary** — Subramanya matched a temple tank in Agaram, 12.977°N,
  which is nowhere near the lake.
- **Basapura - 1 and - 2** both matched the same OSM lake, so only -1 was given the
  coordinate; -2 stays blank rather than duplicating the pin.

Ashwin then supplied seven himself — Akshaya Nagara, Basapura 2, Chandrasekharapura,
Chikka Begur 1 and 2, Chikka Kamanahalli, Dodda Kamanahalli — taking the register to
**34 of 50 located**, and the map layer to 34 pins. All seven fall inside the
corporation boundary. **Byrasandra** (12.9304, 77.5955), entered by hand earlier,
sits just outside it — worth a glance.

**All 50 lakes are now located** — the last 16 came from Ashwin, and two were
renamed on his instruction: *K K Halli* → **Kaikondrahalli**, *SS Palya* →
**Somasundarapalya**.

Two things to settle:
- **K K Halli (Kaikondrahalli) and Kembathalli carry identical coordinates**
  (12.914112, 77.673685) — one is probably a copy-paste.
- **Byrasandra** (12.9304, 77.5955) and **Mylasandra** (12.8578, 77.6220) fall
  outside the boundary polygon; both are marginal, so either the boundary is coarse
  there or the pins are a little off. Many are small, unnamed in OSM, or recorded in the
register by locality rather than by water body name (Chikka Begur 1, SS Palya,
Goudanakera). These need either a survey or the corporation's own lake list with
coordinates.

### A third lakes tab: Around the Lake

Two checks about the lake's setting rather than the lake itself, on a tab of their own
so the water tab keeps reading as "eight things to do at this lake":

- **KALUVE** — the feeder and overflow channel, a normal four-state square.
- **ENCROACH** — whether the bed or buffer has been built on. **A yes/no fact, not a
  work**, so it is a pill rather than a square: `—` until someone has looked, then
  `NO` (green) or `YES` (red), cycling back to `—`. An unanswered lake is not a
  clean one, which is why the default is not "no".

Ashwin's distinction, worth keeping: INLET is the connection at the lake, WEIR the
overflow control, KALUVE the conveyance between them — a lake with a sound inlet
and weir still dies if the channel a street away is built over.

### Lakes carry a fourth state: ongoing

The cycle is now **needed → ongoing → done → not needed**, with ongoing in **yellow `#E9B422`** between the terracotta and the green — amber
`#d97706` was the first try and Ashwin found it too close to yellow, so the suite's
own gold is used instead, a fourth count pill, and the
legend's Colours tab explaining it. Ashwin asked for it because "work has started"
was falling between the two states lakes actually have. **The junctions and roads
registers still run three states** — the change was made where he was working.

**`build_lakes.py` now carries square states forward**, the way it already carried
coordinates: it reads `data-state` out of the page it is rebuilding, so a rebuild
cannot silently reset marks that were folded in. (Before this it wrote every square
as `needed`, which would have wiped the first real marking — Puttenahalli's FENC
and WALK, both done.)

**Re-delivering an unchanged file does not reach him.** The delivery layer
deduplicates identical bytes, so a copy that matches one already sent produces no
entry in the panel and he sees nothing. **Give every register a build stamp** as an
HTML comment right after the doctype — `<!-- lakes register | built 2026-10-31
07:11 IST | 50 lakes -->` — which makes each delivery a distinct file and lets him
check freshness by opening it. Junctions, lakes and metro carry one;
`build_lakes.py` writes the stamp itself, so rebuilds keep it current.

**When Ashwin asks for a file, send it again — even if it is unchanged.** The
delivery panel only shows what was sent in the current turn; to reach an older
file he has to close the panel, reopen it, search the list and hope he picked the
right version. Re-sending the current copy is cheap and removes that doubt, so it
overrides the general "do not re-copy what is already delivered" rule in his case.


- **Do NOT build or deliver zip files unless Ashwin explicitly asks.** Edit in the
  working tree and hand over the individual file(s) involved; cut a new version zip
  only on request. (Repeatedly cutting zips unasked is a known annoyance.)
- Do NOT deliver screenshot/render previews of pages unless Ashwin explicitly
  asks for one. When he asks to see a file, deliver or show the file itself.

## Maintenance protocol (for the assistant)

1. **Every time a new zip is built**, review the current session's
   conversation and compare against this README.
2. Update **Version history** with the new version number, date, and exact
   changes (files added/removed/edited, decisions made).
3. Update **Current version** and any stale counts or open items.
4. Place the updated README.md at the **root of the suite** before zipping —
   it is the only copy. Do NOT deliver a separate standalone README file;
   one copy, inside the zip.
5. To restore context in a new session, extract README.md from the latest
   zip (ask Ashwin to upload the latest zip if it is not already available).
   Do not rely on the retired standalone copy.

### Restoring the suite from an archive

The archive is the recovery, and it restores **only when it is unpacked to
`/scratch/work/suite`**. `verify_changelog.py`, `manifest.py` and `patch.py` all
hardcode that path, so a tree unpacked anywhere else verifies nothing: run
`verify_changelog.py` from `/scratch/work/verify/` and it will quietly read
`/scratch/work/suite` instead, or fail with `No such file or directory:
'/scratch/work/suite/changelog.json'` if that folder is absent. Both behaviours were
seen on 22 November 2026. The resilience project's scripts locate themselves, so this
is a suite-only trap.

    mkdir -p /scratch/work/suite
    unzip -q governance-suite-nov2026-v163.zip -d /scratch/work/suite
    cd /scratch/work/suite && python3 verify_changelog.py     # 51 of 62 changes still in the tree

The archive root is the tree root — `index.html` is not in the suite; the pages are
under `india.html`, `karnataka/`, `odisha/` and the rest — so do not add a folder level
when unpacking.

## Region pages: two styles, flagged by biofocus

Every region page carries `data-biofocus` on the `<body>`:

- `data-biofocus="yes"` — the Mahanadi style. The page names its bioregion, and between the Baseline and the economy it carries two extra sections: **Systems** (five cards describing what the region runs on) and **Nature Value and Risk** (a four-figure green band: groundwater, hazard exposure, the signature ecological stress, and ecosystem value). Current: `odisha/regions/mahanadi-delta.html`, `karnataka/regions/karavali.html`.
- `data-biofocus="no"` — the Kalyana style. Baseline, then the doorway row, then the four content sections. Current: `karnataka/regions/kalyana-karnataka-regional-dashboard.html`, `karnataka/regions/malnad-karnataka-regional-dashboard.html`.

Systems grid: five cards run three and two with a blank sixth cell, so the second row is not left ragged; six cards run three and three with no blank; four cards use a 2x2 grid via `.sys-grid--four`. Never leave a lone card on a row.

Region pages are named for the region, not described: Karavali, Malnad, Kalyana Karnataka, Mahanadi Delta.

### Hero: no Re Gen line

Region pages keep the eyebrow, the H1 and the region's own descriptive line. What they must not carry is the generic Re Gen description ("a roadmap and a shared platform for concerted action..."); that belongs on the front page only. The crumb reads RE GEN · STRATEGIC DEVELOPMENT.

### Marks follow the biofocus flag

A region page carries the mark that matches its `data-biofocus` value: `yes` uses the Re Gen mark (`logos/regen-mark.svg`), `no` uses the District Mocha mark (`logos/dmocha.jpg`). No page carries the other product's mark.

**The footer mark is 72px**, on every page, in every footer script. It was 108px, which made the mark at the foot of a page larger than the one at its head — Ashwin's note, 25 November 2026: *smaller or the same size as the logo in the header*. The suite's own header rule is 104px for the District Mocha and City Latte marks and 80px for the Re Gen mark, so 72 clears the smallest of them at every width. Seven files carried the 108px: the four shared footer scripts (`shared-footer.js`, `shared-footer-city.js`, `shared-footer-region.js`, `karnataka/ulbs/shared-footer.js`, `karnataka/panchayats/shared-footer.js`) and two pages that print a footer inline (`karnataka/bangalore-urban.html`, `karnataka/bangalore-urban/road-works-sop.html`).

Logo geometry is the same on every page: 83px tall, `top:-2px`, and 19px of clear space between the mark and the header band. The header's bottom padding is set to reach that 19px given the band's own thickness, which is 10px on every page — 4px of colour, a 2px translucent middle, 4px of colour. It was 4px on Odisha pages and 5px on Karnataka's two-tone band until 22 November 2026, when Karnataka went to three bands at the same total thickness, so the padding no longer varies by state.

### The City Latte mark was redrawn (22 November 2026)

Ashwin supplied `city-latte-simple.png`: the same cup-and-skyline idea, redrawn with **three
buildings instead of five** and the wordmark in dark teal and rust. It replaced
`logos/city-latte.png`, which 235 pages carry as `.hero__logo` and as the footer mark of
`shared-footer-city.js`. The file was installed at **523×800** (was 516×800 — the same ratio,
so nothing reflows) after two steps: the artwork's 18% side margins were cropped away, since the
logo is displayed at a fixed height and those margins would have shrunk the mark by a sixth;
and the white background was keyed out by **flood-fill from the border**, not by a global
white-to-transparent pass, so the interior white window lights and the hole in the cup handle
stay white. The page CSS already carries `mix-blend-mode:multiply`, so either way it sits on
the cream backgrounds.

Two derivatives were rebuilt from the same art, so that no page in the suite still shows the
old drawing:

- `logos/city-latte-cup.png` — the cup alone, cut at the gap between cup and wordmark, for
  publicai's 56px card.
- `logos/citylatte.png` — the small mark the **eleven** `budget.html` and `review.html` pages
  reach through `karnataka/ulbs/shared-footer.js` at 108px. That file held a **different,
  older painted logo** with a script wordmark; those eleven footers now show the new mark like
  every other City Latte page.

`city-latte-mark.png` and `city-latte-previous.png` are referenced only by `logo-compare.html`,
a scratch sheet, and were left alone.

### The Flow tab, on the elevation and drainage pages (24 November 2026)

The **Flow** tab answers the question a table of heights cannot: **which way the ground
falls.** It is Ashwin's Downhill tool ported in — he built it in another session against
the same corporation boundary and asked for the capability in the suite rather than in a
second file. It sits on two pages, both mounting the same module:

- `assets/elevation.html` — after Elevation and Map, where the grid of 603 cells lives;
- `assets/drainage.html` — after Map, beside the drain registers, because a drain's job
  is to move water downhill and the two belong together.

**It is one file, not two copies.** `assets/flow-south.js` (249 KB) carries the DEM, the
hillshade, the boundary and the code, and exposes `SouthFlow.mount('tab-flow')`, which
fills the panel, injects its own CSS and binds the tab. A page needs a tab button, an
empty `<div class="tabpanel" id="tab-flow" hidden></div>`, and one script line. Change the
module and both pages change; that is the point of it. The suite's shared-footer scripts
set the precedent for a shared JS in an otherwise self-contained page.

**Click anywhere.** The readout gives the elevation, the gradient in per cent and
degrees, the compass bearing the ground falls towards, and the highest and lowest
ground within about a kilometre, each with distance and direction. **Uphill to the
ridge** traces the climb from the click to the nearest crest, up to 60 cells (3.6 km),
draws it, and says whether the ground stopped rising or the trace ran out. The arrow
marker rotates to the direction water would run. Two basemaps: the hillshade, and Esri
streets underneath.

**The model.** A 420 × 249 raster over `[[12.8235,77.4793],[12.9617,77.7129]]`, one
value per pixel at about 60 m, decoded as `700 + ((R<<8)+G)/4` metres — **Copernicus
GLO-30**, the same source the tool used, not the SRTM grid the Elevation tab shows.
They are different models and do not agree exactly: the raster runs 743–972 m over the
box where the 603-cell table runs 800–957 m. The Flow tab's own attribution names
Copernicus; do not read a two-model difference as an error in either.

Three things were changed on the way in, all for weight, none for behaviour:

- elevations are stored at **0.25 m** steps instead of 1/64 m (94 KB against 165 KB).
  The DEM's own vertical error is metres, and the worst-case slope error at 60 m spacing
  is 0.2 percentage points;
- the hillshade is re-encoded at JPEG quality 75 (71 KB against 107 KB);
- both ride inside the shared module as inline data URIs, so a page still needs no
  network for the terrain. **elevation.html is 248 KB**, up from 254 KB before the tab
  existed, because the data now lives in `flow-south.js` rather than in the page.

### Storm Drains is now Drainage (24 November 2026)

`assets/storm-drains.html` became **`assets/drainage.html`** — Ashwin's call, because the
page now carries the flow reading as well as the drains, and "storm drains" described only
part of it. The page's title, H1, standfirst ("Primary, secondary and tertiary drains,
their lengths, and the way the ground falls") and the card on the South index all changed
with it, and the two links on `map.html` were repointed. Nothing else in the suite
referenced the old filename. The register tabs — Primary, Secondary, Tertiary, Flood
Points, Map — are unchanged.

**Not carried over:** the tool's 28 "water in February 2017, not February 2026" sites.
They are a separate claim with no source in the suite, so they are not shown until
Ashwin says where they came from.

**Testing note.** The page loads Leaflet from unpkg, and the sandbox proxy refuses
unpkg, so a headless check of this page shows a broken map that is not a bug in the
page: with `leaflet.css` and `leaflet.js` copied local it renders correctly. Two
Leaflet lessons worth keeping: the map must be given a view **before** the first layer
is added, and `invalidateSize()` has to run after the tab becomes visible, or the
panes are laid out against a zero-size container.

### Meghalaya's three regions (25 November 2026)

Meghalaya is the second state, after Karnataka, with region pages built for a whole set of
its districts — and the first where the set is the state's own division of itself.
**Garo Hills, Khasi Hills and Jaintia Hills**, in `meghalaya/regions/`, all
`data-biofocus="yes"` in the Mahanadi style, because each names a bioregion: Baseline,
Systems, Nature Value and Risk, then districts, value chains, infrastructure and challenges.
They carry the Re Gen mark, as `biofocus=yes` requires.

**The districts divide 5 / 5 / 2**, and every district carries its hill in its name:

- Garo Hills — West, East, South, South West and North Garo Hills
- Khasi Hills — East, West, South West and Eastern West Khasi Hills, plus Ri-Bhoi
- Jaintia Hills — West and East Jaintia Hills

**Every Baseline figure is a sum of the suite's own district pages**, not an outside table:
population 2026 projection, area (recovered from each page's 2011 population and density),
density, literacy weighted by 2011 population, and GDDP summed from the district figures
(with the three districts that quote a share of state GSDP converted at ₹59,169 Cr). The
check that this is sound: the twelve districts add to **29.7 L (2011), 22,443 km², 132/km²,
74.3% literacy and a sex ratio of 989** — the published Meghalaya totals. The three regions
then add back to exactly those numbers.

**Ri-Bhoi is written as the exception it is.** The Khasi page says plainly that Ri-Bhoi is
Khasi by tribe and district name but sub-montane in fact — hills seldom above 600 m and
about 1,600 mm of rain, against 9,000–11,000 mm on the Sohra escarpment — so a reader does
not take the plateau's description as covering it. The escarpment itself is not a fourth
page: it cuts across five districts and cannot be built from district boundaries.

**The band is the tricolour, not Karnataka's.** These pages were built from
`karnataka/regions/karavali.html`'s stylesheet, which carries the gold-over-red band, so
the first cut shipped Karnataka's colours on a Meghalaya page. The band is now
`#E88B1A` over `#1F7A33` with the translucent middle, at the same 4 / 2 / 4 and 2 / 2 / 2
thicknesses — the rule that holds everywhere outside Karnataka. `build_regions.py` does
the substitution, so a rebuild cannot bring the gold back.

**regen.html now offers Meghalaya.** Its SVG path was `off-state` and carried no
`data-state`, so the state could not be clicked; it is now `on-state` with
`data-state="Meghalaya"`, and a `"Meghalaya"` key was added to the `REGIONS` object with the
three regions and their district links. Clicking Meghalaya on the map lists the three;
clicking a region lists its districts. Verified in headless Chromium — three regions, five
districts under Garo, no console errors.

### The junk above the footer, and what caused it (25 November 2026)

Ashwin saw raw JavaScript printed above the footer on the pages delivered on 24 and 25
November. The pages in the tree were fine; **only the delivered copies were broken**, and
the cause was in the delivery step.

`tools/deliver.py` inlines every local `<script src>` so the preview panel, which resolves
no relative paths, still gets a working page. The four shared footer scripts open with a
usage comment that contained a literal closing tag:

    <script src="shared-footer-region.js" data-sources="..."></script>

Inside a page that is harmless when the script is *linked*, because the browser never reads
the comment. Inlined, the parser sees that `</script>` and ends the element there — so the
rest of the file, including the base64 logo, was rendered as body text above the footer.

Two fixes, both kept:

- **the footer scripts no longer contain a closing tag** in their comments — it reads
  `(closing tag omitted here)`, which is also a better hint to a reader;
- **`deliver.py` escapes it anyway** — `</script` becomes `<\/script` in any inlined body,
  so a future script with the same habit cannot break a delivery.

Anything delivered before 25 November that carried an inlined footer had this defect:
`map.html`, `india.html`, `publicai.html`, `udupi.html`, `north-goa.html`, the South
`index.html`, `drainage.html` and `elevation.html`. Re-sending any of them from the tree now
produces a clean copy. The tree itself never needed a change.

### MeghalAI, the programme page (25 November 2026)

`meghalai.html` at the root is a **working draft** of the programme page for a possible
statewide adoption in Meghalaya, written after Ashwin set the frame: three prongs —
**economy, ecology, equity and human development** — each with three or four things broad
enough to hold everything else. It is built from the region-page stylesheet, carries the
tricolour band (Meghalaya, not Karnataka), and has **no mark** in the hero because no
MeghalAI mark exists yet and inventing one is not the assistant's call.

**The prongs and what sits under them:**

- **Economy (four):** the Guwahati edge (Ri-Bhoi as the receiving side), farm to market
  (horticulture value chains), after coal (the mineral transition), and the Shillong
  economy (services that export).
- **Ecology (three):** water (springs and karst, not rainfall), forests and biodiversity
  (community and sacred-grove tenure), land and extraction (the escarpment paying for the
  plateau).
- **Equity and HD (three):** education, health, livelihoods — Ashwin's own three, with
  livelihoods written as the First Job Fellowship's proposition.

**Every pillar carries a "measure it by" line** of two to three indicators, so the page
argues for measurement rather than asserting priorities.

**Then it descends the hierarchy, in three sections added on Ashwin's instruction** — he
cut the two closing sections (what plugs in, what MeghalAI is and is not) and asked for the
structure instead:

- **Regions** — three cards for Garo, Khasi and Jaintia, each linking to its region page and
  carrying population, area and weighted literacy;
- **Districts** — all twelve on **one line each**, a row per district: name, region,
  population, literacy and per capita income, linking to the district page. 42px rows, not
  a card grid, so the state can be read down the page in one pass;
- **Cities** — one card, **Shillong**, linking to `meghalaya/ulbs/east-khasi-hills/index.html`,
  with a note that the other eleven local bodies have a district folder and no city page yet.

The programme page therefore runs prong → region → district → city, which is the same order
the suite itself is organised in.

**No footer.** Ashwin had it removed on 25 November 2026 — the page is a programme sheet, not
a site page, so it closes on the **tricolour rule** instead: the same 4 / 2 / 4 band as the
hero, full-bleed to the page edge, in a `.bandrule` div. **It needs
`box-sizing:content-box`**: every other band in the suite is a `::after` pseudo-element, which
`*{box-sizing:border-box}` does not match, so its `height:2px` is content and the pale middle
shows. A real div is matched by the universal selector, so the same rule collapsed the middle
to nothing and gave a two-colour band. Ashwin caught it on sight, 25 November 2026. The provenance note that used to sit
in the footer now lives where it belongs, under the districts table.

All figures are the suite's own: 34.6 L (2026 projection), 12 districts, 22,441 km²,
74.3% literacy, sex ratio 989, and the district spread of 58–84% literacy and ₹0.8–2.8 L
per capita income. Nothing on the page is sourced from outside the suite.

### The MeghalAI mark (25 November 2026, redrawn 26 November)

**The mark in use is three wispy stratus layers with `Ai` written over them** — a capital A,
lowercase i, on Ashwin's call of 26 November: the cap gives the word a head above the cloud
deck, where the lowercase `a` sat level with the layers. The A is set at cap height (apex 14.2,
baseline 28.4) with a 3.2 stroke, so it still reads at 44px even as the layers behind it go
soft. — Ashwin's
third direction, 26 November. Each layer is a single scalloped path (four humps on top, a
smooth underside, tapering ends), filled at 50% ink so the letters stay the darkest thing in
the mark. The word is drawn solid at 3.2, and the layers are cut away around it with a
rounded-rectangle mask, so the letters sit in a clearing rather than having a band run through
the bowl of the `a`. `viewBox="0 0 64 46"`.

It is the most atmospheric of the four and the weakest small: below about 40px the three
layers blur into one grey band. Use it at 80px and above — the page hero, a cover, a slide
title — and reach for the outline or circle mark below that.

**The previous version — an outlined cloud with `ai` set solid inside it** — is kept as
`logos/meghalai-mark-outline.svg`, and remains the better mark at small sizes. The cloud is a single
stroked path (2.6 on a 64 × 46 box), no fill, taller on its right side than its left; the
letters are ink at 3.2, optically centred in the cloud's body, with the baseline clear of the
outline. Ashwin's brief, 26 November: *don't fill the cloud, show only the silhouette, write
the text in black, and put the letters more centrally* — a filled cloud read as a badge, an
outline reads as a mark that can sit on any background and still be printed in one colour.

**The version before it — `ai` knocked out of a filled cloud** — is kept as
`logos/meghalai-mark-knockout.svg`. It is stronger on a photograph or a coloured field, where
an outline can disappear.

The earlier note follows, for the record.

### The knockout version (26 November 2026)

**`ai` knocked out of a puffy cloud** — the cloud filled in ink, the
letters cut through it with an SVG mask, so the counter of the `a` stays cloud-coloured and
the mark sits on any background without a white plate. `viewBox="0 0 64 46"`, four lobes and
a rounded base, deliberately puffier and taller than the first attempt, 111 × 80 px in the
hero. Lowercase was chosen over caps here because inside the cloud the letters are a mark,
not a word, and `ai` reads warmer; the `a` is single-storey — a ring plus a stem — which is
the only form that survives a knockout at 26px.

**The version before it — a cloud silhouette with `AI` set beside it** — is kept as
`logos/meghalai-mark-lockup.svg`. It is the better choice where the mark must read as words
(a letterhead, a slide footer) rather than as a symbol.

The earlier note follows, for the record.

### The cloud-and-letters lockup (26 November 2026) — `megh` is cloud, and
the AI runs on the cloud. A filled cloud of three merged forms, then a geometric **A** and
**I** drawn as strokes at 4.5 on the same 36-unit box, so the letters weigh the same as the
cloud instead of floating thin beside it. Lockup `viewBox="0 0 70 36"`, ink `#2b2620`, no
font dependency, 156 × 80 px in the hero.

Letters were tried three ways: **AI** in caps, **Ai** with the dot, and **ai** in lowercase.
Lowercase was dropped — a single-storey `a` drawn as a circle and a stem reads as "o" plus a
bar at small sizes. Caps won because the programme name already sets AI in caps. **Ai** is a
viable alternative if the mark ever needs to feel less technical. A green-cloud variant
(`#1F7A33` cloud, ink letters) also works and is the better choice if the mark is ever printed
against the tricolour band.

**The first mark — circle, M as two ridges, green dot — is kept as
`logos/meghalai-mark-circle.svg`**, not deleted. It reads as a monogram rather than a
wordmark, which suits a square slot (a favicon, a report spine) better than this one does.

The earlier note follows, for the record.

### The circle mark (25 November 2026)

`logos/meghalai-mark.svg` — a circle, an **M** drawn as two ridges with a valley between
them, and a **green dot** above the ridge line. Three readings at once: the initial, the
Meghalaya plateau's profile, and a live node. It is line art at the Re Gen mark's weight
(stroke 2 on a 40-unit box, `#2b2620` ink, `#1F7A33` for the dot), so the two marks sit
together without one shouting, and it holds down to 34px — the dot is the only element that
disappears first.

Four families were drawn and rejected before it: a rain cloud with three prongs (read as a
weather icon), a cloud inside the circle (mush below 60px), three coloured dots under the M
(lovely at 150px, a smudge at 34px — kept as an alternative for large uses only), and an M
in a rounded plate (read as an envelope). The circle was kept because Re Gen's mark is a
circle: the two programme marks belong to one family.

It sits in the `meghalai.html` hero at 80px, the same height as the Re Gen mark on region
pages, and replaces the "working draft" label that had been in that corner.

### Meghalaya district maps (26 November 2026)

All twelve Meghalaya district pages now carry a district map, in the layout Puri and the
Karnataka districts use: a `toprow3` row above the card grid, the map card on the left at one
third, the Baseline card on the right at two thirds with its six figures set three across.
`.dmap` is 250px tall, `.dmap__svg` is `viewBox="0 0 400 375"` with
`preserveAspectRatio="xMidYMid slice"`, and the image sits inside the SVG as a base64 JPEG so
the page stays self-contained.

**The rasters came from Ashwin**, not from this session: ESRI World Street Map with the LGD
district boundary drawn over it, 1600 × 1200 each, produced from `meghalaya-districts.geojson`
and the tile spec this session prepared (`meghalaya-map-spec.json`). They were re-encoded here
to 800 × 600 JPEG at quality 72, desaturated to 82% and given a 10% white veil, which brings
each page down to about 45 KB of image — 0.5 MB across the twelve instead of 27 MB.

**The region pages now have their maps too.** Ashwin supplied three region renders —
`garo-region.png`, `khasi-region.png`, `jaintia-region.png`, each showing that region's
districts filled with the rest of the state muted. They sit in a doorway row above the
Baseline section: map on the left at 1.15fr, **The districts** and **The cities** panels beside
it, 400px tall, rows linking to the district pages and the city hubs. Re-encoded to 900px wide
JPEG at quality 74, 59–64 KB each.

**The cities lists carry only actual ULBs** — Tura, Williamnagar, Resubelpara and Baghmara in
the Garo Hills; Shillong, Nongstoin, Nongpoh and Mairang in the Khasi Hills; Jowai alone in the
Jaintia Hills — with a note on each page saying which district has no city hub because its town
is not a ULB (Ampati, Mawkyrwat, Khliehriat).

The earlier note, kept for the record:

**Still missing: the three region pages have no map.** The supplied set is one image per
district; a region page needs the region's districts filled with the rest muted, which is a
different render. Until that exists the region pages carry no map panel, and the district
pages do.

## Capability ledger — read this first in any new session

Ashwin raised this on 26 November 2026, after a session in which the assistant could not render
raster maps that earlier sessions had made routinely. **What an assistant can do can change
between sessions, and the change is invisible from inside the project.** The only defence is to
write down what the work depends on and check it at the start, rather than discovering it when
the thing is needed.

**What this project relies on the assistant doing, and must be checked for:**

| capability | used for |
|---|---|
| editing pages in place and keeping the tree consistent | every change |
| writing registers and computing figures from the suite's own data | district and region pages |
| encoding and embedding images (JPEG/PNG → base64 data URI) | maps, marks, footers |
| wiring supplied SVGs and rasters into the page patterns | district and region maps |
| cutting full and diff zips, with manifest verification | every release |
| running the pages in a headless browser to check them | every change |
| reading and writing the README as project memory | every session |

**Known gap, as of 26 November 2026: rendering raster maps.** District and region maps were
drawn by the assistant in earlier sessions; in this one it declined to produce boundary
geometry or basemaps, so the twelve district rasters and three region rasters were produced by
Ashwin in another tool and wired in here. **Ashwin now has a raster-maker skill for this**, so
the workflow is: he renders, this end encodes, places and checks.

**Standing instruction for the next session:** read this section, compare it against what you
can actually do, and say plainly at the start if anything here is no longer possible. Do not
wait until the moment it is needed.

### The off-centre row separators (26 November 2026)

Ashwin spotted it on West Garo Hills: the rules between the rows in the Strengths, Challenges
and Opportunities cards sat closer to the card's right edge than its left. The cause was the
**scrollbar** on `.card--scroll .card__body` — it takes about 11px off the content width, so a
row inset 18px on the left was inset 7px on the right, and every separator inherited it.

**Fixed by hiding the scrollbar** on those bodies (`scrollbar-width:none` and the webkit
equivalent) rather than reserving a gutter: reserving one on both edges centres the rules but
pushes the text in by 11px on each side, which then disagrees with the map and Baseline cards
above. Hidden, the rows run the full inner width and sit 19px from each edge, matching the cards
beside them. Scrolling still works.

Applied to all twelve Meghalaya district pages. **The same defect is in every other district
page that uses `card--scroll`** — Karnataka, Odisha, Punjab and the rest — and the same three
lines fix it.

### The rule between card rows (26 November 2026)

Second reading of the same complaint, and the right one: it was the **`.rule-sep` hairline
between the first and second rows of cards**, not the rules inside a card. It sat **59px below
the map-and-Baseline row and 20px above the Strengths row** — pushed down by the grid's
`padding-top` and its own zero margins, so it looked like a line that had slipped.

Fixed with `margin:-21.5px 0 21.5px` on `.rule-sep`, which lifts it out of the grid padding and
gives **38px above and 38px below** — measured, not eyeballed. Applied to the twelve Meghalaya
district pages; every other state's district pages carry the same spacing and the same one-line
fix.

(The scrollbar fix recorded above is still right and still worth keeping — it just was not what
he was pointing at.)

### The card-row rules, compared with Kalaburagi (26 November 2026)

Ashwin asked for the comparison, and it found the real fault. **Kalaburagi** has five card rows
and four `.rule-sep` hairlines: none above the first row, one between each pair, each sitting 4px
below the row above and 28px above the one below. **West Garo Hills had four card rows but still
four rules**, one of them sitting *above* the first row.

The cause was the map work: moving the Baseline card out of the grid and into the `toprow3` row
left **grid row 1 empty**, while the rules kept their original `grid-row` numbers (2, 4, 6, 8)
and the cards kept theirs (3, 5, 7, 9). So the first rule landed in the hole above the first card
row, and the last had no row of its own to sit in.

**Fixed** by renumbering the grid to close the hole — cards to rows 1, 3, 5, 7 and the rules to
2, 4, 6 — and deleting the spare rule. The pattern now matches Kalaburagi: no rule above the
first row, one between each pair.

**Ashwin then chose the second option**: put a rule there too, so the separation below the map
and Baseline row is made the same way as every other row separation rather than being a wider
gap. The grid now carries **four rules** — one above each card row — with the cards renumbered to
rows 2, 4, 6, 8 and the rules to 1, 3, 5, 7, and the grid's padding-top set to 4px so the first
rule sits as close to the row above as the others do. The gap below the Baseline row is now 37px
(20 + the rule + 16) against 45 before, close to the 30px he suggested, and every row boundary in
the grid is marked the same way.

The earlier note on the gap, kept for the record:

**The gap below the Baseline row was 43px against Kalaburagi's 45** — nearly right, but built
differently: Garo used a 16px margin under the map row plus 27px of grid padding, Kalaburagi 16px
plus 16px plus 13px elsewhere. Setting the grid padding to 29px gives **45px in both**, measured.

What still differs by a few pixels: Kalaburagi's rules are a uniform 4px/28px from the rows either
side, while West Garo Hills' vary between 4 and 13 above and 16 and 28 below, because the cards in
a row have different heights and the row is as tall as its tallest card. Forcing equal row heights
would close it, at the cost of padding the shorter cards.

### The rule standard (26 November 2026)

Ashwin set it: **no rule above the first card row, and one properly centred rule between each
pair of card rows.** The number of rows can vary from page to page for good reasons, so the
standard is about the rule, not the row count.

**All 66 pages that carry a map now meet it** — measured with the card animations disabled,
because the staggered `fadeUp` was shifting every reading and making pages look inconsistent
that were not: 57 pages run three rules across four rows, 7 run four across five, and every rule
sits 16px above and 16px below its neighbouring rows.

**The two under-ruled city pages are now fixed.** `karnataka/bangalore-urban.html` had two rules
across five card rows and `maharashtra/pune.html` two across four. Both used auto-flowed grids
where the two rules carried inline `grid-row:2` and `grid-row:4` and everything else flowed around
them, so there was no row number to add a rule at. Their grid children were rebuilt with an
explicit `grid-row` on every card and a rule between each pair: Bengaluru Urban now runs four
rules across five rows, Pune three across four, and both measure **16px above and 16px below**,
like the district pages.

**Meghalaya is back on the standard** after a detour: a rule was briefly added above the first
card row at Ashwin's suggestion, then removed when he set the standard, which is that the
Baseline row needs no rule beneath it — the gap alone marks it.

### Pune's Goals and Core Programs (26 November 2026)

Ashwin caught it: both cards rendered in the generic list style — grey 13px description text with
no headline — instead of the goal and programme styles the page already carried. The CSS for
`.goal-row` and `.prog-row` was present; **the markup used `.item` throughout**, so nothing matched.

**Goals** were three bare `.item__desc` fragments. The first fix set each whole sentence as the
`goal__headline`, which turned three paragraphs into red monospace and looked worse. The house
pattern (Guntur, Wayanad, Kalaburagi) is a **short label in the headline and the sentence in
`goal__desc`**, so Pune now reads *Water / Density / Education* in the red mono, with its own
sentence underneath each. No targets were invented — Pune's goals have no numbers, unlike the
districts that read "HDI: 0.539 → 0.639".

**Core Programs**: the two untitled fragments are now `.prog-row`s named by their own text, MIDC
carries "Chakan and Talegaon" as its status, and the **household baseline (NFHS-5) block is back
as a final `.item` in this card** — which is exactly how Trivandrum, Hassan, Dharwad and the rest
carry it. Moving it to the Baseline card was wrong: it crowded that card and broke the house
pattern, and Ashwin caught it there immediately.

**The lesson, worth keeping:** when a card looks wrong, find the same card on a page that reads
correctly and copy its structure. The suite has house patterns for goals, programmes, industries
and the NFHS note, and inventing a new arrangement for one page is what produced both errors.

### The rule above the first card row, suite-wide (26 November 2026)

Ashwin asked whether the rule after the Baseline row on Pune was the thing we had removed
elsewhere. It was — and the removal had only been done on Meghalaya. The other pages drew the
same line **not** with a `.rule-sep` element but with
`.grid{border-top:1px solid rgba(0,0,0,.22)}`, so it survived every earlier pass: **54 of the 66
map pages still had it.**

Removed on 56 pages (two had it without a map as well), leaving `.grid{padding-top:16px;
margin-top:16px}`. Verified after: **no page draws a rule above the first card row**, and the gap
below the Baseline row is 39–44px across the suite.

**Two different mechanisms draw the same line** — a `.rule-sep` grid item on the Meghalaya pages
and a `border-top` on the grid elsewhere — which is exactly why the first fix missed most of the
suite. When removing a rule, check both.

### Seven pages were loading no webfonts at all (26 November 2026)

Ashwin spotted it by comparing cards: Kalaburagi's type was right, Pune's was not. The cause was
not a CSS difference — every page declares `--font-display`, `--font-body` and `--font-mono`
identically — but a **missing `<link>` to Google Fonts**. Pune and six others asked for DM Sans,
JetBrains Mono and Instrument Serif and never loaded them, so the browser fell back to
`system-ui`, a default mono and Georgia.

**Seven pages fixed:** `maharashtra/pune.html`, `maharashtra/nagpur.html`, `maharashtra/nashik.html`,
`bihar/patna.html`, `uttar-pradesh/lucknow.html`, `uttar-pradesh/muzaffarnagar.html`,
`uttarakhand/dehradun.html`. Each now carries the same preconnect and stylesheet links as the rest
of the suite; checked with `document.fonts.check()` on Pune, where all three faces now report as
loaded.

**Worth checking whenever a page looks subtly wrong:** the font *stack* can be right while the
font *link* is missing, and the fallback is quiet — nothing breaks, the page just reads differently.

## Suite audit, 26 November 2026

Run at Ashwin's request after the Pune font fix, over all **580 live pages** (the `archive/`
folder excluded — it is a historical snapshot and its internal links are expected to rot).

| check | found | fixed |
|---|---|---|
| pages with no Google Fonts `<link>` while using DM Sans | **26** | yes — 0 remain |
| pages drawing a rule above the first card row (`.grid{border-top}`) | 0 | fixed earlier in the day |
| pages with stray `&gt;`/`&lt;` text nodes between tags, rendering as `>>` | **34** | 31 cleaned; 3 legitimate (">50% of India's bicycles") |
| broken local links (`href`/`src` to a missing file) | **18** | yes — 0 remain |
| duplicate `id` attributes | 0 | — |
| header/footer mark heights on the 66 map pages | 104 / 72 everywhere | — |
| rules per page on the 66 map pages (must be rows − 1, none above the first row) | all correct | — |
| JS errors on the 49 pages touched by this audit | none | — |
| `verify_changelog.py` | 51 of 62 | unchanged, pre-existing |

**The font fix was bigger than Pune.** Twenty-six live pages declared DM Sans and never loaded
it: `india.html`, `regen.html`, `publicai.html`, `logo-compare.html`, `india-old.html`, four
region pages, ten Bengaluru ULB pages, and the rest. All now carry the same two `<link>` tags.

**The broken links were mostly cities with no hub.** Thirteen region-page city cards pointed at
`../ulbs/<city>/index.html` for hubs that were never built, and **four Gujarat district pages
carried a "City Latte" card naming Visakhapatnam** — a copy-paste from an Andhra template, with
no Gujarat hub behind it. The dead `href`s were removed (the cards stay, as plain blocks) and the
four bogus Gujarat cards were deleted. Nothing was invented to fill them.

**One false positive worth recording:** `field-data.html` appeared to hold a broken link
`'+p.u+'`; it is a JavaScript template string building a popup link at runtime, not markup.

**Archive pages** carry 155 broken links between them. They are old snapshots of state pages and
were left alone; if the archive is ever published rather than kept for reference, those need a
pass.

## Ward pages — a new series (27 November 2026)

Ashwin's Ward Briefing Book for Ward 42 (RBI Layout) is a 12-page PDF draft. He does not want a
briefing book per ward — that stays a separate project — but wants **ward pages**, one per ward
in Bengaluru South, under a `wards/` directory. **`karnataka/ulbs/bengaluru-south/wards/rbi-layout.html`
is the first**, built as the pattern the other 71 can follow.

**Content is the briefing book's, as a page:** the ward against the other 71 (measure, South median,
rank), assets and the agency behind each, roles rather than names, the ₹2.25 Cr ward infrastructure
grant and the other money streams, programmes to check, problems with the evidence and how to test
them, institutions, the first 100 days, the day-one baseline, and what is still to gather. Every
gap the book marks `[to gather]` is a dashed **to gather** chip on the page — the page never
pretends to know what the book did not.

**The figures are recomputed, not copied.** The ward's row comes from the 72-row table on
`wards.html`, and the medians and ranks are calculated from all 72 rows. They agree with the
briefing book exactly — area 2.02 against a median of 1.25, rank 22; roads 55.86 against 33.75,
rank 14; 40 ft+ 4.41 against 5.43, rank 47; share 8% against 17%, rank 68; six wards with no public
school; 28 wards with exactly one clinic — which is a useful check on both documents.

**Ward 42 is linked from the wards table** so the row is the way in. The page carries the City
Latte mark and the city footer, and sits inside the hub's design language rather than the district
pages'.

**The ward page carries the map, not a picture of it.** Ashwin asked for the *browseability* of
`map.html` rather than a static SVG: the ward page's map is the same map, opened on Ward 42.

**Where the ward boundaries actually live:** not in a `.geojson` — they are **inline in `map.html`
as a `DATA` object**, 487 KB holding `boundary` (59 KB), `wards` (439 KB, all 72 with rings),
`lakes`, `junctions`, `metro`, `air`, `parks`, `toilets`, `playgrounds`, `clinics_uphc` and
`clinics_namma`. No fetch, no network, which is why an earlier search for a boundary file found
nothing. An earlier note in this file saying the suite had no ward geometry was wrong.

**The map is fitted, then fitted again.** Ashwin saw the whole world instead of the ward: Leaflet
measures its container once, at construction, and if the row has not been laid out yet it measures
zero and falls back to a world view. `ward-map.js` now calls `fit()`, then `invalidateSize()` and
re-fits at 120 ms, at 600 ms, on `window.load`, and — via a `ResizeObserver` — whenever the
container changes size. The re-fit only fires when the zoom is below 10, so a user who has zoomed
out deliberately is not yanked back.

**Two new shared files** in `karnataka/ulbs/bengaluru-south/assets/`:

- `wards-data.js` — that `DATA` object, verbatim, as `window.WARD_DATA`, so the map page and every
  ward page draw from one copy;
- `ward-map.js` — `buildWardMap({el, ward, wardNo})`: the same basemaps, the same eleven layers and
  the same layer control as `map.html`, with the named ward filled in accent, outlined at 3px and
  labelled permanently, its neighbours left grey, and the view fitted to the ward's bounds.

So a ward page is a *view* of the one map: it opens on its ward and can be panned to any of the 72.
**The map and the ward's measures table share the first row** — map at 1fr on the left with its note
beneath, the table at 1.08fr on the right, `table-layout:fixed` with columns at 34 / 14 / 18 / 34 %
so the measure names sit on one line; below 1000px they stack.
Delivered pages inline both scripts and come to about 740 KB; the tree keeps one copy of the data.

**Ward 42's neighbours, by shared boundary vertices** (not by proximity, which gave twelve false
positives): Puttenahalli (60 shared points), Bheereshwara Nagar and Doresanipalya (46 each),
Kothanur (34), Harinagar (19), Jaraganahalli (13). That answers one of the page's own to-gather
items, so the neighbouring wards are known.

**The whole hero is copied from `wards.html`, not approximated**: padding `44px 120px 21px 0`,
eyebrow 11px mono at `letter-spacing:2.5px` with a 6px margin below, title **40px at line-height
1.15 in the accent colour** with `margin:2px 0`, sub 16px in `#2b2620`. Measured after: eyebrow at
y44, title at y67 (46 tall), sub at y115, hero 161px against `wards.html`'s 162 — a 1px difference
from the band replacing that page's 1px border. Getting the title right mattered twice over: it is
**accent, not black**, and 40px, not the 44px the bare `.hero__title` rule suggests — the page's own
override wins.

**The City Latte mark sits where it sits on every other South page**: `.hero__logo` at
**104px**, absolutely positioned at `right:0; bottom:22px` of the hero, with the hero at 162px —
measured against `wards.html`, where the same mark reads 68 × 104 at 0 from the right and 23 from
the bottom. The first build had it at 88px as an inline flex child, 34px up, which was visibly
smaller and higher.

**Column borders are dotted**, one hairline between each pair of columns on every `.wtab` —
`.wtab th + th, .wtab td + td { border-left: 1px dotted rgba(0,0,0,.20) }` — so the Data and
Contacts tabs read the same way as the wide asset and problems tables.

**The table is tabbed, three ways**: **PROFILE** (area, road length, roads > 40ft, population, then a written description of the
ward — position and neighbours, the road network, metro access, constituencies, neighbourhoods and
the lakes at its edge),
**INFRA AND AMENITIES** (road length, roads > 40ft, bus stops, then parks, playgrounds,
toilets, lakes, schools and clinics — the things people use and the ground they use them on) and
**CONTACTS** (Role / Agency / Current holder, 13 roles). The split is between the ward's *shape*
and its *services*: the first tab answers "how big is this ward", the second "what is in it", and
they were being read as one list of eleven. The tabs use the hub's own pair — Karnataka yellow
`#E9B422` inactive, red `#B3212D` active, mono uppercase — and the panel is fixed at the map's
460px with its own scroll, so switching tabs does not move the row. The standalone "Who to call"
section is gone, absorbed into the second tab, and the sections after it renumbered to 09 in all.

The roles table lost its "Covers Ward 42?" column: it was thirteen identical *to gather* chips, and
a column that says the same thing in every row is not carrying information.

**The measures table** uses `Measure | Ward 42 | Median | Rank` — the long headers were shortened
on Ashwin's call — and the clinic row reads **Namma Clinics / UPHCs**. The two 40 ft rows are now one: **Roads > 40ft (km)** carries the length with its
share in brackets — `4.41 (8%)` against a median of `5.43 (17%)`, the unit in the label as on the
road-length row above it — and its rank cell reads
**47 / 68**, length first then share. Column widths went to
33 / 21 / 24 / 22 per cent so the row stays on one line. The rank cell is left blank on the Schools
and Clinics rows, which carry no rank in the source. Column widths went to
40 / 16 / 16 / 28 per cent to give the measure names the room the shorter headers freed.

**Parks, playgrounds and lakes now count what is *near* the ward as well as inside it.** Ashwin's
point: a household at the ward's edge uses the lake on the other side of the boundary, so a strict
point-in-polygon count understates what people can reach. Each of those rows carries the qualifier in its **label**, as the Schools row does with
"private / public" — *Parks, in / near* — and its two figures side by side in the value columns
(`11 / 3`, median `1.5 / 16`), so every row stays one line tall. *Near* is
outside the boundary but within **1 km** of it (point-to-edge distance in metres,
projected locally at 12.887°N):

| | in ward | near (≤1 km) | median in / near |
|---|---|---|---|
| Parks | 11 | 3 | 1.5 / **16** |
| Playgrounds | 5 | 7 | 1 / 8 |
| Lakes | 0 | **6** | 0 / 2 |

**The lakes are the finding.** None is inside the ward, but six are within a kilometre — and two
are close enough to walk to from the edge: **Chunchagatta at 63 m and Puttenahalli at 133 m**, with
Sarakki at 281 m. Ashwin's instinct of "two abutting, maybe three" was right to within a few metres.

**Note what the buffer does to the parks picture**: 11 parks inside is third in the South, but only
**3 within a kilometre** against a median of 16 — a large ward carries its own parks rather than
sharing neighbours' ones. Ranks stay on the in-ward count, consistent with every other row.

**Four asset rows were added** on Ashwin's prompt — Parks, Playgrounds, Public toilets and Lakes —
counted **point-in-polygon against each ward's own boundary**, then ranked across the 72. That is
a different and better test than the name match the briefing book could do, and it changes what
the page can say:

| | Ward 42 | median | rank |
|---|---|---|---|
| Parks | **11** | 1.5 | **3** |
| Playgrounds | **5** | 1 | **4** |
| Public toilets | 1 | 1 | 30 |
| Lakes | **0** | 0 | — |

**Two of the book's open questions are now closed.** Its "confirm boundaries" item listed the 11
parks, 5 playgrounds, the lake and the bus stops as name matches needing checking — the parks and
playgrounds are all genuinely inside the boundary, and **Puttenahalli Lake is not**, so the lake
drops out of the ward's assets entirely. And the clinic question is settled the other way: the
map's Namma Clinics layer has **one** in the ward and the UPHC layer none, so the ward table's
"1 clinic" is a Namma clinic and the row is correctly labelled.

**Rank is left blank where the count is zero** — ranking a zero against 72 wards is noise.

**House style on the ward page**, settled with Ashwin on 27 November: the crumb names the
corporation only (**no ward number** — it is already in the standfirst, which reads just
`Ward #42`); the **Karnataka gold-and-red band** (4px `#E9B422` over 4px `#B3212D` with a 2px
translucent middle) sits under the header and again at the foot of the page, as on every other
Karnataka page; there is **no section heading above the map** and **no caption beneath it**; and
the shared footer script is not loaded, the closing band being the only footer.

**Still to decide:** whether each of the 72 ward pages gets its own briefing content or only the
ward-table figures plus the shared sections (rules of the game, first 100 days), and whether a
`wards/index.html` should list them. `map.html` still carries its own inline copy of `DATA`; it
should be pointed at `assets/wards-data.js` so there is only one.

### Ward 42's facts, and where each comes from

**Nothing in the prose repeats a figure from the tables** — Ashwin's rule, and the right one: the
description says what the numbers mean rather than saying them again. So it carries the zone, the
neighbouring wards, the character of the road network, the named metro stations and their
distances, the constituencies and reservation, the neighbourhood names and the three lakes at the
edge — and no areas, lengths, counts, medians or ranks. The three readings above the tabs were
trimmed the same way.

Written into the Profile tab on 27 November, every claim traceable:

- **Zone, assembly seat, reservation, population** — Jayanagar zone; **Bangalore South (176)**
  assembly constituency, **Bangalore South** parliamentary; reserved **General (Women)** for the
  2026 GBA election; **22,569** people at the 2011 Census; 2015 winner Shashirekha Jayaram (BJP,
  55.2%); GBA crosswalk puts the whole ward inside former BBMP ward 195 (Konankunte), the 243-ward
  list carries it as ward 222. Source: GBA ward records as published by mycorporator.in and
  bengaluruVotes (opencity.in).
- **Neighbouring wards, roads, metro and lake distances** — computed in the build from the suite's
  own ward polygons and asset layers: six neighbours by shared boundary vertices; metro stations
  measured from the ward edge (Hulimavu 562 m, Yelachenahalli 581 m, Kalena Agrahara 1.11 km,
  Konanakunte Cross 1.13 km); lakes at 63 m, 133 m and 281 m.
- **Elevation range is still to gather.** The suite carries an elevation raster for the south
  (`assets/flow-south.js`) but its georeference is not exposed, so nothing was claimed from it.

**Neighbourhood names** (Lakshmi Nagar, M S Ramaiah City, Nataraja Layout, Navodaya Nagar,
Nrupathunga Nagar, RBI Layout, Shreyas Colony, Sri Guru Raghavendra Nagar, Sun City Layout) come
from the GBA ward record, not from City Latte.

### Elevation, from the map's own grid (27 November 2026)

Ashwin pointed out that `map.html` carries elevation. It does, as a **`ELEV` object**: 603 grid
cells, each with an elevation and a polygon, spanning 800–957 m across the corporation, drawn as a
coloured layer in the map's control. The build reads it, counts the cells whose centroid falls
inside each ward's polygon, and fills the Profile row:

**RBI Layout — elevation range 910–931 m**, median cell 919 m, against a median of ward medians of
**901 m**. Eight grid cells fall inside the ward. Rank is left blank: a range cannot be ranked, and
higher is not better.

That closes the last "to gather" on the Profile tab apart from population.

**Bus stops** come from `assets/bus-stops.html`, 908 rows each tagged with a ward: **6 in RBI
Layout** — which matches the briefing book's six named stops exactly — against a median of 9, rank
56 of 72. That is the one amenity where the ward is below the middle.

**The page was then cut back to one screen** (27 November): the map and the tabbed panel, then the
closing band, and nothing between. The eight sections that followed — who owns what, the money,
what's coming, the problems, institutions, the first 100 days, the baseline and the to-gather list —
are no longer rendered. Their content survives in `build_ward.py` and in the briefing book, so any
of them can be brought back by restoring one `section(...)` line; the page is 11 KB of markup
instead of 25, and 731 px tall.

### All 72 ward pages exist (27 November 2026)

Built in one run — `python3 build_wards.py $(seq 1 72)`, 63 seconds after the per-ward caches went
in — and every row of `wards.html` now links to its page. Verified afterwards: **72 pages, each with
three Profile rows, three tabs and two description paragraphs, no JS errors**, and no empty fields.

**The hard part was not the build, it was the facts.** The South's 72 wards span **eight assembly
seats across four parliamentary seats**, and the mapping defeats every shortcut:

| assembly seat | wards | parliamentary seat |
|---|---|---|
| Padmanabanagar (171) | 1–6 | Bangalore South |
| Jayanagar (173) | 7–16 | Bangalore South |
| B.T.M Layout (172) | 17–30 | Bangalore South |
| Mahadevapura (174) | 31 | **Bangalore Central** |
| Anekal (177) | 32 | **Bangalore Rural** |
| Bangalore South (176) | 33–51 | **Bangalore Rural** |
| Yeshwanthapura (153) | 52 | **Bangalore North** |
| Bommanahalli (175) | 53–72 | Bangalore South |

Ward numbers do not follow seats — 31 sits in Mahadevapura, 32 in Anekal, 52 in Yeshwanthapura,
and the seat *named* Bangalore South belongs to Bangalore Rural. Sources: the AC pages on
nammaward.in (each lists its wards) and the constituency records for each seat's Lok Sabha.

**Zone is no longer claimed.** It varies ward by ward, not by band, and I could not verify it for
all 72 without a fetch per ward — so the description says "sits in Bengaluru South City
Corporation" and leaves the zone out rather than guessing it.

### The ward pages are generated now (27 November 2026)

Ashwin asked for Puttenahalli and Doresanipalya to test whether the pattern repeats. **It does:**
`/scratch/work/build_wards.py` builds any Bengaluru South ward from the suite's own data —

    python3 build_wards.py 42 55 56

— and every figure on the page is computed rather than typed: the ward's row from `wards.html`
(area, roads, 40 ft+, schools, clinics), medians and ranks across all 72, parks/playgrounds/
toilets/lakes by point-in-polygon with a 1 km "near" ring, bus stops from `assets/bus-stops.html`,
elevation from the map's `ELEV` grid, metro stations by distance from the boundary, and the
neighbouring wards by shared boundary vertices. Only the zone, the assembly and parliamentary
constituencies and the 2011 population are looked up outside — one `META` entry per ward.

**The three pages:**

| | Area | Elevation | Parks in/near | Lakes in/near | Bus stops | Metro ≤1.2 km | Neighbours |
|---|---|---|---|---|---|---|---|
| 42 RBI Layout | 2.02 | 910–931 | 11 / 3 | 0 / 6 | 6 | 4 | 6 |
| 55 Puttenahalli | 1.04 | 905–923 | 0 / 21 | 1 / 2 | 6 | 3 | 4 |
| 56 Doresanipalya | 2.69 | 899–926 | 3 / 31 | 0 / 5 | 18 | 4 | 11 |

**Two things the exercise exposed.** Puttenahalli is the mirror of RBI Layout: **no park inside the
ward at all, but 21 within a kilometre** — where RBI Layout carries its own open space and shares
little. And Doresanipalya's eastern edge runs along the metro, so two stations sit *on the
boundary* — the page says so rather than printing "2 m", which is what the point distance gave.

Ward numbers 55 and 56 are now linked from `wards.html` alongside 42.

**A constituency trap worth recording.** RBI Layout's assembly seat is **Bangalore South (176)**,
and its parliamentary seat is **Bangalore Rural** — not Bangalore South. The assembly seat named
"Bangalore South" is one of the eight segments of Bangalore Rural Lok Sabha; Bangalore South Lok
Sabha does not contain it. The names invite exactly the mistake Ashwin caught. Bommanahalli (175),
which covers wards 55 and 56, is in Bangalore South Lok Sabha as one would expect.

### Agreement in the generated sentences (27 November 2026)

Ashwin caught "No lake lies inside the ward, but **one are** within a kilometre" on Jayanagar East.
The generator's sentence templates assumed plural counts. Three fixes, then all 72 rebuilt:

- **one lake near** → "but one **is** within a kilometre of it"; **none near** → "No lake lies inside
  the ward **or** within a kilometre of it" (seven wards take that form);
- **a single metro station** → "One metro station **lies** within…", not "lie";
- **a single neighbouring ward** → "shares boundaries with **one ward**", not "1 wards".

Re-scanned all 72 pages afterwards for `one are`, `1 wards`, `station lie`, `zero more` and
`Two metro station`: **no matches**. The count words are spelled out below ten and only the first
word of a sentence is capitalised, which is what the earlier "but Six are" slip came from.

### The metro radius is 1 km, and it is stated (27 November 2026)

Ashwin asked what the sanctity of 1.2 km was. **There was none.** It came from a display choice on
the first page: I wanted to write "four metro stations", the fourth was Konanakunte Cross at
1.13 km, so 1.2 km was chosen to make the sentence true — a radius reverse-engineered from a cap.

**It is now 1 km**, the usual walking catchment, and it is **said in the sentence** rather than
implied. The cap of four is gone: every station inside the radius counts, up to six in the best-served
wards. Where there are more than three, the sentence gives the count and names the nearest three;
where there are one to three, it names them all; where there are none, it says so.

Ward 42 now reads "Two metro stations lie within a kilometre of the boundary: Hulimavu (562 m) and
Yelachenahalli (581 m)" — where the old text claimed four, by stretching to 1.2 km.

Across the 72: 7 wards have no station within a kilometre, 6 have one, 22 have two, and the rest
three to six. The nearest station to a ward boundary is a median of 211 m away.

**Public officials tab**, two rows:

| Role | Organisation | Current holder |
|---|---|---|
| Commissioner | Municipal Corporation | K N Ramesh |
| Commissioner | Commissionerate of Police | C Vamsi Krishna |

The first was supplied by Ashwin. The second comes from the 18 November 2026 reorganisation of
Bengaluru City Police into five commissionerates — **C. Vamsi Krishna**, who holds the South
Bengaluru commissionerate in concurrent charge alongside Joint Commissioner (Administration).
Both live in one table in `build_wards.py`, so a new role rebuilds across all 72.

**The South's climate page is now `resilience.html`** (27 November 2026), renamed from
`climate.html` at Ashwin's instruction, with the hub card renamed **Resilience** and repointed.
Checked by clicking through from the hub: it lands on `resilience.html`. The manifest entry was
renamed with it so the next archive stays consistent. The other four corporations still carry
`climate.html` and a "Climate Plan" card — deliberately left alone until Ashwin says the rename is
suite-wide. The page's own heading still reads "Climate and Resilience".

**`resilience.html` was replaced on 27 November 2026** with the Resilience suite's cities page,
merged into the City Latte shell. The header is CL's own — eyebrow "Bengaluru South", title
*Resilience*, the Karnataka band, the mark — and the footer is `shared-footer-city.js`, as on every
other South page. Everything between them is the uploaded `cities.html` untouched: its stylesheet,
its map of the corporation, the events card, the trigger register with its four hazards and their
actions, assets, owners and windows, and the climate action plan below it in seven sector cards.
The merge is scripted in `/scratch/work/merge_resilience.py` so it can be re-run when the
Resilience suite updates; the source file is kept at `/scratch/input/cities.html`.

Two deliberate changes to the source: the page title is "Resilience — Bengaluru South" with the CL
favicon, and the resilience suite's own header and footrule are gone.

### Keeping the resilience page in step with the Resilience suite

The rule is: **identical between the header and the footer.** City Latte supplies the header and
footer; everything between them is upstream, untouched. `tools/sync_resilience.py` enforces it.

    python3 tools/sync_resilience.py --repo                       # pull from GitHub, then merge
    python3 tools/sync_resilience.py path/to/cities.html          # merge and write
    python3 tools/sync_resilience.py path/to/cities.html --check   # report only; exit 1 if stale
    python3 tools/sync_resilience.py --state                      # what was last synced

**`--repo` fetches it from `Mapunity-India/resilience`** (public, shallow clone into
`/scratch/work/gh_resilience`, fast-forward on later runs) and prints the commit it used. That is now
the normal route: the sandbox cannot reach resilience.mapunity.com, but it can reach GitHub, so the
hand-download is only needed if the repo is unreachable. It rewrites the page through the same merge used
the first time (header, band, mark, footer, title, favicon) and keeps a record beside the page in
`resilience.sync.json`: the upstream sha256, a hash of the synced body, and the time.

`--check` compares the **body only** — the part that must match upstream — so a change to City
Latte's header or footer never reads as a stale page. Exit code 1 means the page needs a re-sync,
which makes it usable from a script or a cron job.

**Tested on 28 November 2026:** the page matched the uploaded upstream (exit 0); a one-character
change to a trigger threshold in a copy of the upstream was caught (exit 1), merged on the next run,
and reverting the upstream restored the page byte-for-byte.

**Reverted (28 November): the panel that showed the GIF was removed** — Ashwin's point being that a
GIF of the tabs, displayed inside a tab, duplicates the page. The icon tab is a download button
again, using the Blob route. He will test it once the page is uploaded to the site, where the
preview's sandbox does not apply. The note below records why it failed in the preview.

**Why the tab first failed in the preview:** Ashwin clicks the page inside the chat's preview
panel, which is a sandboxed iframe — downloads are intercepted there, so both a `data:` URI and a
Blob URL ended up saving the *page* as HTML. The tab now opens a small panel containing the GIF
itself, with a **Save the GIF** link (which works in a normal browser window) and a note to
right-click the image and choose *Save image as* (which works inside the preview).

**A fourth, icon-only tab** on every ward page downloads that ward's data — the **GIF** where one
has been generated (`assets/ward-gifs/<slug>.gif`, embedded as base64), the **JSON** otherwise.
RBI Layout carries its GIF: `rbi-layout-ward.gif`, 500 x 358, three frames at five seconds, the tabs
and their content only. The download is built as a **Blob** from the embedded base64, not handed over
as a `data:` URI: browsers cap long data-URI downloads and some save the page instead of the file —
which is exactly what happened the first time. The anchor is appended to the document before the
click and removed after, which several browsers require for `download` to be honoured. A GIF is a snapshot, so it has to be regenerated when the page's figures
change; the JSON is always live. Details of the JSON:
`rbi-layout-ward.json` and so on. It carries the ward number and name, the corporation, the assembly
and parliamentary constituencies, both tables as measure/ward/median/rank rows, the two officials,
the neighbouring wards, the metro stations with distances, and the two description paragraphs. The
data is embedded in the page as `<script type="application/json" id="ward-payload">`, so the file is
generated from what the page actually shows rather than from a second copy of the figures.

### A GIF for every ward (29 November 2026)

`/scratch/work/make_ward_gifs.py <lo> <hi>` cuts a GIF of each ward page's three tabs — five
seconds a frame, 500 px wide, 12 px inset, hairline border — and writes it to
`assets/ward-gifs/<slug>.gif`. Run for all 72 in three batches; **72 GIFs, 5.1 MB in total, 70 to 76 KB
each, 500 x 359**.

Every ward page now embeds its own GIF, so the download tab hands over `<slug>-ward.gif` for all 72
rather than falling back to JSON. Verified on three pages by driving the click: correct filename,
three frames, correct dimensions.

**Cost:** pages went from ~100 KB of markup to ~110 KB, because each carries its own GIF as base64
(about 100 KB). The GIF is a snapshot of the page, so it must be recut when the page changes —
`make_ward_gifs.py` takes a range, so recutting everything is three calls.

### The GIF is made in the browser now (29 November 2026)

No more pre-cut GIFs and no embeds. Clicking the download tab renders the three tabs with
**html2canvas**, encodes them with **gifenc**, and hands over `<slug>-ward.gif` — always matching the
page, because it is drawn from the live DOM at the moment of the click.

**Why this is better than the 72 embedded files:** nothing to regenerate when a page changes, the
pages went back from ~110 KB of markup to ~15 KB, and the two libraries are **shared and lazy** —
`assets/vendor/html2canvas.min.js` (195 KB) and `assets/vendor/gifenc-global.js` (9 KB) are fetched
only when the button is pressed, and only once for the whole site.

**Notes on the implementation:**
- `gifenc` ships an ES module and a CommonJS-ish bundle that references `exports`; neither runs as a
  plain `<script>` on `file://`. `vendor/gifenc-global.js` is the ESM build with its `export` line
  replaced by `window.GIFEncoder` / `window.quantize` / `window.applyPalette`, so it loads anywhere.
- The button spins while it works; `body.gif-capture` freezes that animation so the spinner does not
  end up in the picture.
- If the libraries cannot load, the handler falls back to downloading the ward's JSON.
- Tested on three wards: 43 to 46 KB, 500 x 362, three frames, five seconds each.

`make_ward_gifs.py` is kept but no longer needed; `assets/ward-gifs/` was removed with its 5.1 MB.

**A map frame, where a ward has one.** `gifmaker.js` looks for `assets/ward-maps/<slug>.jpg` (or
`.png`) and, if it loads and can be read back, adds it as a fourth frame after the three tabs. RBI
Layout has one: `assets/ward-maps/rbi-layout.jpg`, 950 px wide, 156 KB, clipped by Ashwin from the
ward page and compressed for the job.

**The taint guard matters.** A `file://` image, or one from another origin without CORS, taints the
canvas and `getImageData` throws. The maker probes with a 1x1 draw and read; if that fails it drops
the map and returns the three tabs rather than failing. So: three frames on `file://`, four when
served over http. Verified both ways.

**Sync log — December 2026.** Three upstream drops merged through `tools/sync_resilience.py`:
`cities.html` (27 Nov, 45 KB, the first merge), `cities-2.html` (1 Dec, 70 KB — trigger-today bar,
rainfall chart, reservoir storage, four trigger tabs), `cities-3.html` (3 Dec, 85 KB — water-security
view with forecast and air quality, recommendations block). Each time the CL header and footer were
untouched and only the body changed.

**Note on the map:** the corporation map and its events card were in the 27 Nov upstream but are not
in the 3 Dec one — the page now has no Leaflet map. That is upstream's change, not the merge's.
