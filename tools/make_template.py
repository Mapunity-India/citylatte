#!/usr/bin/env python3
"""Extract the city template from the real Bengaluru South pages.

    python3 tools/make_template.py /path/to/citylatte-template

Nothing here is written clean: each shell is the real page with its data removed,
so the template cannot drift from what the city actually uses. The words a city
reads — the README, the schema note, build_wards.py — are kept in tools/template
and copied in, so a regeneration is complete.

The output folder is never wiped: anything you have edited there stays.
"""
import os, re, shutil, sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITY = SRC + '/bscc'   # Bengaluru South lives under bscc/ since 30 December 2026
OUT = sys.argv[1] if len(sys.argv) > 1 else SRC + '/../citylatte-template'
OUT = os.path.abspath(OUT)

def style_of(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'<style[^>]*>.*?</style>', s, re.S)
    assert m, 'no style block in ' + path
    return m.group(0)

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600;9..40,700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">')

def head(title, style, extra='', icon='favicon.png'):
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n{FONTS}\n'
            f'<link rel="icon" type="image/png" href="{icon}">\n'
            f'{extra}{style}\n</head>\n')

def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(text)

os.makedirs(OUT, exist_ok=True)   # never wipe: README, docs and build_wards.py live here too

# ---------------------------------------------------------------- shared assets
for rel in ['assets/ward-map.js', 'assets/gifmaker.js',
            'assets/vendor/html2canvas.min.js', 'assets/vendor/gifenc-global.js']:
    s = CITY + '/' + rel
    d = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy(s, d)

for rel in ['shared-footer-city.js', 'logos/city-latte-2026-muted.png',
            'logos/city-latte-mark-2026.png', 'favicon.png', 'favicon-32.png', 'favicon.ico']:
    d = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(d) or OUT, exist_ok=True)
    shutil.copy(SRC + '/' + rel, d)

# the two marks are drawn at about 125px wide; keep them at 480px so the zip stays small
try:
    from PIL import Image
    for rel in ['logos/city-latte-2026-muted.png', 'logos/city-latte-mark-2026.png']:
        p = os.path.join(OUT, rel)
        im = Image.open(p)
        if im.width > 480:
            im = im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS)
            im.save(p, optimize=True)
except Exception as e:
    print('marks left at full size:', e)

# ---------------------------------------------------------------- the data file
layers = ['lakes', 'junctions', 'metro', 'air', 'parks', 'toilets',
          'playgrounds', 'clinics_uphc', 'clinics_namma']
data = (
"/* Your city's data. This one file feeds the map page and every ward page.\n"
"   Edit it by hand, or generate it from your own records.\n"
"\n"
"   boundary: one or more rings of [longitude, latitude] pairs.\n"
"   wards:    one object per ward: {\"name\": \"...\", \"rings\": [ ring, ... ]}\n"
"             where each ring is [longitude, latitude] pairs.\n"
"   layers:   one array per kind of asset, each entry [name, latitude, longitude].\n"
"\n"
"   Note the order: rings are [lon, lat] to match GeoJSON, points are [lat, lon]\n"
"   as they are written in the field. Keep that as it is or every dot moves.\n"
"*/\n"
"window.WARD_DATA = {\n"
"  \"boundary\": [],\n"
"  \"wards\": [],\n"
+ ''.join('  "%s": [],\n' % l for l in layers) +
"  \"_comment\": \"Delete this line when you add your first layer.\"\n"
"};\n")
write('assets/wards-data.js', data)

# ---------------------------------------------------------------- the hub
hub_style = style_of(CITY + '/index.html')
hub = head('{{CITY}} | City Latte', hub_style) + """<body>
<div class="page">

  <div class="hero">
    <div class="hero__text">
      <div class="eyebrow">City Latte</div>
      <h1>{{CITY}}</h1>
      <p class="hero__sub">One line on what this city page is for.</p>
    </div>
    <img class="hero__logo" src="logos/city-latte-2026-muted.png" alt="City Latte">
  </div>

  <div class="toprow">
    <!-- Your boundary, drawn as an SVG path in a 300 by 170 box, with a satellite
         frame behind it if you have one. Until then the card says so plainly. -->
    <a class="tmap" href="wards.html" aria-label="Open the wards">
      <svg class="tmap__svg" viewBox="0 0 300 170" preserveAspectRatio="xMidYMid slice" role="img" aria-label="The boundary is not drawn yet">
        <rect width="300" height="170" fill="#eef0f4"/>
        <text x="150" y="86" text-anchor="middle" font-family="DM Sans, sans-serif" font-size="11" fill="#8a8378">Your boundary goes here</text>
      </svg>
    </a>
  </div>

  <section class="section">
    <h2 class="section-title">What is in this city</h2>
    <div class="hub-grid">
      <a class="hub-card" style="--tint:#eef0f4" href="wards.html"><span class="hub-card__head"><span class="hub-card__name">Wards</span></span><span class="hub-card__note">Every ward, with its own page</span></a>
      <a class="hub-card" style="--tint:#eef0f4" href="assets/_asset.html"><span class="hub-card__head"><span class="hub-card__name">An asset</span></span><span class="hub-card__note">Copy this page once per asset kind you keep</span></a>
      <a class="hub-card" style="--tint:#eef0f4" href="standards.html"><span class="hub-card__head"><span class="hub-card__name">Standards</span></span><span class="hub-card__note">Add a standard when this city adopts one</span></a>
    </div>
  </section>

<script src="shared-footer-city.js" data-sources="<strong>Data sources:</strong> list them here."></script>
</div>
</body>
</html>
"""
write('index.html', hub)

# ---------------------------------------------------------------- the ward list
wards_style = style_of(CITY + '/wards.html')
w = open(CITY + '/wards.html', encoding='utf-8').read()
body = w[w.index('<body'):]
n_tbody = len(re.findall(r'<tbody>.*?</tbody>', body, re.S))
assert n_tbody >= 1, 'no table body in wards.html'
blanks = ['<tbody>\n<tr><td colspan="7" class="tbd">No wards yet. Add them to '
          'assets/wards-data.js and run build_wards.py.</td></tr>\n</tbody>',
          '<tbody>\n<tr><td colspan="3" class="tbd">One note per ward, filled in '
          'when build_wards.py runs.</td></tr>\n</tbody>']
_it = iter(blanks)
body = re.sub(r'<tbody>.*?</tbody>', lambda m: next(_it, m.group(0)), body, flags=re.S)
body = re.sub(r'(src|href)="[./]*(logos|assets|shared-footer-city\.js)',
              r'\1="\2', body)
body = body.replace('Bengaluru South', '{{CITY}}')
write('wards.html', head('Wards | {{CITY}}', wards_style) + body)

# ---------------------------------------------------------------- one ward page
ward_style = style_of(CITY + '/wards/a-adugodi.html')
ward = head('Ward {{WARD_NUMBER}} &middot; {{WARD_NAME}} | {{CITY}}', ward_style,
            '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">\n',
            icon='../favicon.png') + """<body>
<div class="ward">
<header class="hero">
  <div class="hero__eyebrow">{{CITY}}</div>
  <h1 class="hero__title">{{WARD_NAME}}</h1>
  <p class="hero__sub">Ward #{{WARD_NUMBER}}</p>
  <img class="hero__logo" src="../logos/city-latte-2026-muted.png" alt="City Latte">
</header>

<section class="wsec wsec--flush"><div class="row2">
  <div class="row2__map"><div class="wmap" id="wardmap"></div></div>
  <div class="row2__table"><div class="tabbar"><button class="tab on" data-tab="profile">Profile</button><button class="tab" data-tab="amenities">Infra and amenities</button><button class="tab" data-tab="contacts">Public officials</button></div><div class="tabpanel" id="tab-profile"><div class="tablewrap"><table class="wtab wtab--glance"><thead><tr><th>Measure</th><th>Ward {{WARD_NUMBER}}</th><th>Median</th><th>Rank</th></tr></thead><tbody><tr><td>Area (sq km)</td><td><span class="tbd">to gather</span></td><td>&mdash;</td><td>&mdash;</td></tr><tr><td>Population</td><td><span class="tbd">to gather</span></td><td>&mdash;</td><td>&mdash;</td></tr></tbody></table></div><div class="warddesc"><p>Write what this ward is and what it shares a boundary with.</p></div></div><div class="tabpanel" id="tab-amenities"><div class="tablewrap"><table class="wtab"><thead><tr><th>Amenity</th><th>Count</th><th>Note</th></tr></thead><tbody><tr><td><span class="tbd">to gather</span></td><td>&mdash;</td><td>&mdash;</td></tr></tbody></table></div></div><div class="tabpanel" id="tab-contacts"><div class="tablewrap"><table class="wtab"><thead><tr><th>Role</th><th>Organisation</th></tr></thead><tbody><tr><td><span class="tbd">to gather</span></td><td>&mdash;</td></tr></tbody></table></div></div>
  </div>
</div></section>
</div>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script src="../assets/wards-data.js"></script>
<script src="../assets/ward-map.js"></script>
<script>
  if (typeof L === 'undefined') {
    document.getElementById('wardmap').innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;font-family:var(--font-mono);font-size:12px;color:#78716c;text-align:center;padding:24px">The map could not load \u2014 it needs a connection to unpkg.com and to map tiles.</div>';
  } else {
    buildWardMap({ el: '#wardmap', ward: "{{WARD_NAME}}", wardNo: {{WARD_NUMBER}}, city: "{{CITY}}" });
  }
</script>
</body>
</html>
"""
write('wards/_ward.html', ward)

# ---------------------------------------------------------------- one asset page
asset_style = style_of(CITY + '/assets/signals.html')
asset = head('{{ASSET}} | {{CITY}}', asset_style, icon='../favicon.png') + """<body>
<div class="page">
  <header class="hero">
    <div class="hero__eyebrow">{{CITY}}</div>
    <h1 class="hero__title">{{ASSET}}</h1>
    <p class="hero__sub">What this page holds, in one line.</p>
    <img class="hero__logo" src="../logos/city-latte-2026-muted.png" alt="City Latte">
  </header>

  <!-- One row per record. data-row is the stable key: the editable cells hang off
       it as data-key="row::field", and what someone types is kept in the browser
       and comes back out through Create JSON. -->
  <div class="exportbar"><span class="tb-status" id="tb-status"></span><button class="tb" id="tb-export">Create JSON</button></div>
  <div class="tablewrap"><table class="roads">
    <thead><tr><th>Name</th><th class="wd-h">Ward</th><th class="loc-h">Location</th><th>Date</th><th>Observations</th></tr></thead>
    <tbody>
      <tr data-row="example-row"><th scope="row">An example record</th><td class="wd">&mdash;</td><td class="coord">0.000000, 0.000000</td><td contenteditable="true" data-key="example-row::testdate" data-ph="[to fill]"></td><td contenteditable="true" data-key="example-row::observations" data-ph="[to fill]"></td></tr>
    </tbody>
  </table></div>
<script src="../shared-footer-city.js" data-sources="<strong>Data sources:</strong> list them here."></script>
</div>
</body>
</html>
"""
write('assets/_asset.html', asset)

# ---------------------------------------------------------------- standards
std_style = style_of(CITY + '/standards.html')
st = open(CITY + '/standards.html', encoding='utf-8').read()
sbody = st[st.index('<body'):]
sbody = re.sub(r'(src|href)="(?:\.\./)+', r'\1="', sbody)
sbody = sbody.replace('Bengaluru South', '{{CITY}}')
write('standards.html', head('Standards | {{CITY}}', std_style) + sbody)
# ------------------------------------------------- hand-written parts, kept in tools/template
for rel, dest in [('README.md', 'README.md'), ('pages.md', 'pages.md'),
                  ('data-schema.md', 'docs/data-schema.md'),
                  ('build_wards.py', 'build_wards.py')]:
    d = os.path.join(OUT, dest)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy(os.path.join(SRC, 'tools', 'template', rel), d)

print('template written to ' + OUT)
