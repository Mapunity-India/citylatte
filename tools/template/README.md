# A City Latte city

A blank set of files for one city: a hub page, a page per ward, an asset page to
copy, and the standards card. It is published as a commons — take it, put your
own city in it, and change whatever you need. You do not have to ask us, and you
do not need anything of ours to run it.

It is extracted from the Bengaluru South pages that City Latte runs today, so it
is the same structure and the same stylesheet, with the data taken out.

## What you get

```
index.html          the hub: the mark, the city's name, a boundary card, the cards
wards.html          the wards: a table, notes, and a Map tab of every boundary
wards/_ward.html    the shell for one ward page — do not edit this one
assets/_asset.html  the shell for one asset page (lakes, junctions, whatever you keep)
standards.html      the standards card, a placeholder until a city adopts one
assets/wards-data.js   your geometry: boundary, wards, and located assets
assets/ward-map.js     draws a ward's map from the data file
assets/gifmaker.js     exports a ward's map as a GIF
shared-footer-city.js  the footer, one file for every page
logos/              the two marks: the hero mark and the footer mark
favicon.png         the browser tab icon (with favicon.ico, favicon-32.png)
build_wards.py      makes one page per ward (optional)
pages.md            every page in the set, what it is, and what is not here
docs/data-schema.md what goes in the data file, and the one trap in it
```

## Making it yours, without any tooling

1. **Put your city in.** Open `index.html` and replace every `{{CITY}}` with your
   city's name, and the standfirst under the title with one line on what the page
   is for. The same in `wards.html` and `standards.html`.
2. **Draw your boundary.** In `index.html`, the card under the hero has an SVG in
   a 300 by 170 box with the words "Your boundary goes here". Replace that with
   your outline as a `<path>`, and if you have a satellite frame, put it behind as
   an `<image>`.
3. **Add your wards** to `assets/wards-data.js`, in ward order, with each ward's
   rings. Read `docs/data-schema.md` first: rings are `[lon, lat]` and points are
   `[lat, lon]`, which is the one thing that catches everyone.
4. **Make the ward pages.** Either copy `wards/_ward.html` once per ward and
   replace `{{WARD_NAME}}`, `{{WARD_NUMBER}}` and `{{CITY}}` by hand, or run:

       python3 build_wards.py --city "Your City"

   which writes `wards/<slug>.html` for each ward and fills the list in
   `wards.html`. It will not overwrite a page you have already written unless you
   pass `--force`, so it is safe to re-run as you add wards.
5. **Put it online.** Any static host will do — upload the folder, or point GitHub
   Pages, Netlify or Cloudflare Pages at the repository. There is no build step
   and no server: open `index.html` from your own disk and it works.

Nothing here needs Python except `build_wards.py`, which is optional. Without it,
the pages are still a working site.

## The conventions worth keeping

These are what make the pages readable and cheap to extend.

- **Say "to gather" when you do not know.** A value you do not have is
  `<span class="tbd">to gather</span>`, never a zero and never a guess. A reader
  can then tell an empty cell from a fact.
- **A rank needs a median beside it.** A ward page shows the measure, the ward's
  value, the median across wards, and the rank — because a number with no
  comparison says nothing.
- **One footer.** `shared-footer-city.js` writes it on every page; edit that file
  once. Pass your sources in the script tag's `data-sources` attribute.
- **Every asset page is the same shape.** A table of records, one row each, with
  a stable `data-row` key and editable cells keyed `row::field`. Someone can add
  a record without touching the markup, and export what they typed.
- **The stylesheet lives in each page.** There is no shared CSS file, so a page
  can be sent to someone on its own. If you change the palette, change it in
  every page you keep, or replace the block with a link to one file.

## What is not here

- **The map page.** Bengaluru South's `map.html` carries every layer, a satellite
  frame and its own controls in one file; it is not extracted yet. The ward pages
  here draw a real map from your data, so you have the working half.
- **The resilience page.** It is rendered from a live API and belongs to the
  Mapunity work rather than to this template.
- **The asset pages themselves.** `assets/_asset.html` is the pattern, one page;
  Bengaluru South has eighteen of them, one per kind of asset.

## Licence

The code — `build_wards.py`, `ward-map.js`, `gifmaker.js`, `shared-footer-city.js`
— is MIT. The page templates and the stylesheet are CC0: no attribution needed,
change them freely.

The marks in `logos/` and the favicon are City Latte's own. If you are not
publishing as City Latte, replace them with your own.
