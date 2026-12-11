#!/usr/bin/env python3
"""Check that every change in suite/changelog.json is still present in the tree.

Run from /scratch/work:  python3 verify_changelog.py

Each entry carries a fingerprint that can be tested mechanically. A change that
is missing means the working tree has rolled back to a snapshot older than that
change, and the entry says what to re-apply.
"""
import glob, json, re, sys

ROOT = '/scratch/work/suite'
entries = json.load(open(ROOT + '/changelog.json', encoding='utf-8'))
files = [f for f in glob.glob(ROOT + '/**/*.html', recursive=True)]

def read(f):
    return open(f, encoding='utf-8', errors='ignore').read()

def band_total(t):
    """total thickness of the hero colour band, in px, or None"""
    m = re.search(r'\.(?:hero|header)::after\s*\{([^}]*)\}', t)
    if not m:
        return None
    body = m.group(1)
    def num(key):
        mm = re.search(key + r':\s*([0-9.]+)px', body)
        return float(mm.group(1)) if mm else 0.0
    return num('height') + num('border-top') + num('border-bottom')

def check(e):
    c = e['check']
    kind = c['type']
    if kind in ('contains', 'absent'):
        scope = c.get('paths')
        targets = [ROOT + '/' + p for p in scope] if scope else files
        hits = [f for f in targets if c['pattern'] in read(f)]
        if kind == 'contains':
            return len(hits) >= c.get('min', 1), '%d of %d files' % (len(hits), len(targets))
        return len(hits) == 0, '%d file(s) still carry it' % len(hits)
    if kind == 'regex':
        scope = c.get('paths')
        targets = [ROOT + '/' + p for p in scope] if scope else files
        hits = [f for f in targets if re.search(c['pattern'], read(f))]
        return len(hits) >= c.get('min', 1), '%d of %d files' % (len(hits), len(targets))
    if kind == 'band10':
        bad = [f for f in files if (band_total(read(f)) or 0) not in (0.0, 10.0)]
        return len(bad) <= 10, '%d file(s) off 10px' % len(bad)
    if kind == 'footers':
        city = sum(1 for f in files if 'shared-footer-city.js' in read(f))
        region = sum(1 for f in files if 'shared-footer-region.js' in read(f))
        district = sum(1 for f in files if re.search(r'src="[^"]*shared-footer\.js"', read(f)))
        ok = city >= c['minCity'] and region >= c['minRegion'] and district >= c['minDistrict']
        return ok, 'city %d, region %d, district %d' % (city, region, district)
    if kind == 'count_files':
        n = len(glob.glob(ROOT + '/' + c['glob']))
        return n >= c['min'], '%d found' % n
    return False, 'unknown check type'

ok_n = 0
rows = []
for e in entries:
    try:
        ok, detail = check(e)
    except Exception as ex:
        ok, detail = False, 'error: %s' % ex
    ok_n += ok
    rows.append((ok, e['id'], e['change'], detail))

for ok, eid, change, detail in rows:
    print('%-4s %-20s %-70s %s' % ('OK' if ok else 'GONE', eid, change[:70], detail))
print()
print('%d of %d changes still in the tree' % (ok_n, len(rows)))
sys.exit(0 if ok_n == len(rows) else 1)
