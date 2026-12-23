#!/usr/bin/env python3
"""City Latte's resilience page: Mapunity's arrangement, City Latte's chrome, the API's data.

The stylesheet, the markup and the renderers come from the resilience page's own source
(build_city.py / cities.html, 22 Dec 2026). What changes: their <header> is replaced by City
Latte's, the inlined dataset is replaced by a fetch from /api/city/<slug>.json, and the palette
is set to City Latte's three variables.
"""
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # the repo root
SRC = os.environ.get('RESILIENCE_SRC', '/scratch/work/res_src/cities.html')  # their source, when re-taking the arrangement
OUT = os.path.join(HERE, 'karnataka/ulbs/bengaluru-south/resilience.html')
API = 'https://resilience.mapunity.com/api/city/bengaluru-south.json'

src = open(SRC, encoding='utf-8').read()

# 1. their stylesheet, whole
style = re.search(r'<style>(.*?)</style>', src, re.S).group(1)

# 2. their script, with the inlined dataset emptied
script = re.search(r'<script>(.*?)</script>', src, re.S).group(1)
script, n = re.subn(r'var CITIES = \[.*?\];', 'var CITIES = [];', script, count=1, flags=re.S)
assert n == 1, 'dataset not found'

# 3. fetch the payload, then render — the only change to their logic
loader = """
/* City Latte: the data arrives from the API, not from the page. */
var API = '%s';
var q = new URLSearchParams(location.search).get('data');
if (q) API = q;
fetch(API, {cache: 'no-store'})
  .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
  .then(function (d) {
    /* The payload now carries the advisories block their renderer expects. One guard: a hazard
       with no current level makes the renderer fall back to its first level, which is the wrong
       set of sentences if a higher one is in force. Take the level from the trigger instead. */
    /* Their renderer reads c.advisories as the per-trigger map; the payload nests it one level
       down, under advisories.triggers. Hand the renderer the map it expects. */
    if (d.advisories && d.advisories.triggers) d.advisories = d.advisories.triggers;

    var lvl = {};
    (d.status.triggers || []).forEach(function (t) { lvl[t.id] = t.level; });
    (d.hazards || []).forEach(function (h) { if (!h.level && lvl[h.id]) h.level = lvl[h.id]; });
    CITIES = [d]; render(); markScroll();
  })
  .catch(function () {
    document.getElementById('view').innerHTML =
      '<div class="card"><p>The platform&rsquo;s data could not be fetched just now.</p>' +
      '<p style="margin-top:8px"><a href="resilience-live.html" style="color:var(--accent);font-weight:600">' +
      'Open the resilience platform &rarr;</a></p></div>';
    var s = document.getElementById('stamp'); if (s) s.remove();
  });
""" % API
script = script.replace('render();\nmarkScroll();', loader, 1)
assert 'City Latte: the data arrives' in script, 'loader not injected'

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Resilience &mdash; Bengaluru South</title>
<link rel="icon" type="image/png" href="../../../logos/city-latte.png">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600;9..40,700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
__STYLE__
/* City Latte's palette on their arrangement: three variables, nothing else. */
:root{--warm:#faf9f7;--ink:#1c1917;--accent:#b05529;--muted:#2b2721}
/* ---- City Latte header, carried from the South hub ---- */
.clhero{padding:20px 0 23px;border-bottom:1px solid rgba(0,0,0,.18);position:relative;margin:0 0 34px}
.clhero::after{content:'';position:absolute;left:-24px;right:-24px;bottom:0;height:2px;
  border-top:4px solid #E9B422;border-bottom:4px solid #B3212D;background:rgba(0,0,0,.12)}
.clhero__row{display:flex;align-items:flex-end;justify-content:space-between;gap:24px}
.clhero .eyebrow{font-size:11px;letter-spacing:2.5px;text-transform:uppercase;color:#2b2620;
  font-family:var(--mono);margin-bottom:6px;font-weight:700}
.clhero h1{font-family:var(--display);font-weight:400;font-size:40px;line-height:1.15;
  color:var(--accent);margin:2px 0}
.clhero__sub{font-size:16px;color:#2b2620;margin:0;max-width:70ch}
.clhero__logo{height:104px;width:auto;mix-blend-mode:multiply}
/* the shared footer, carried from the hub — their stylesheet has no rule for it */
.footer{position:relative;margin-top:56px;padding:32px 0 40px;font-size:12px;
  color:var(--muted);font-family:var(--body)}
.footer p{margin:0 0 6px;max-width:820px;line-height:1.5}
.footer::before{content:'';position:absolute;top:0;left:-24px;right:-24px;height:2px;
  border-top:2px solid #E9B422;border-bottom:2px solid #B3212D;background:rgba(0,0,0,.12)}
</style>
</head>
<body>
<div class="wrap">
  <header class="clhero">
    <div class="clhero__row">
      <div>
        <div class="eyebrow">Bengaluru South</div>
        <h1>Resilience check</h1>
        <p class="clhero__sub">Today&rsquo;s triggers, the readings behind them and the recommended actions.</p>
      </div>
      <img class="clhero__logo" src="../../../logos/city-latte.png" alt="City Latte">
    </div>
  </header>

  <div id="view"></div>
  <script src="../../../shared-footer-city.js"></script>
</div>
<script>
__SCRIPT__
</script>
</body>
</html>
"""

html = HTML.replace('__STYLE__', style).replace('__SCRIPT__', script)
open(OUT, 'w', encoding='utf-8').write(html)
print('wrote', OUT, len(html) // 1024, 'KB')
