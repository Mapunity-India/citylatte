#!/usr/bin/env python3
"""Check that every change in changelog.json is still present in the tree.

Run from anywhere:  python3 verify_changelog.py

Each entry carries a fingerprint that can be tested mechanically. Four outcomes:

  OK          the fingerprint is in the tree
  SUPERSEDED  a later entry deliberately replaced it (entry carries superseded_by)
  MOVED       the file it describes is not in this repo; it lives in District Mocha
              (entry carries moved_to), so that repo's own record is the one to check
  GONE        the fingerprint is missing from the tree, so the tree has rolled
              back past this change. The entry says what to re-apply.

Exit code is 1 only when something is GONE.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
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
    if kind in ('contains', 'absent', 'regex'):
        scope = c.get('paths')
        targets = [ROOT + '/' + p for p in scope] if scope else files
        if kind == 'contains':
            hits = [f for f in targets if c['pattern'] in read(f)]
            return len(hits) >= c.get('min', 1), '%d of %d files' % (len(hits), len(targets))
        if kind == 'absent':
            hits = [f for f in targets if c['pattern'] in read(f)]
            return len(hits) == 0, '%d file(s) still carry it' % len(hits)
        hits = [f for f in targets if re.search(c['pattern'], read(f))]
        return len(hits) >= c.get('min', 1), '%d of %d files' % (len(hits), len(targets))
    if kind == 'band10':
        bad = [f for f in files if (band_total(read(f)) or 0) not in (0.0, 10.0)]
        return len(bad) <= 10, '%d file(s) off 10px' % len(bad)
    if kind == 'footers':
        # City Latte keeps one footer. The region and district footers moved to
        # District Mocha with the pages that use them, so only city is required.
        city = sum(1 for f in files if 'shared-footer-city.js' in read(f))
        return city >= c.get('minCity', 1), 'city %d' % city
    if kind == 'count_files':
        n = len(glob.glob(ROOT + '/' + c['glob']))
        return n >= c['min'], '%d found' % n
    return False, 'unknown check type'

ok_n = superseded_n = moved_n = 0
rows, failures = [], []

for e in entries:
    if e.get('superseded_by'):
        superseded_n += 1
        rows.append(('SUPERSEDED', e['id'], e['change'], 'by %s' % e['superseded_by']))
        continue
    if e.get('moved_to'):
        moved_n += 1
        rows.append(('MOVED', e['id'], e['change'], 'to %s' % e['moved_to']))
        continue
    paths = (e.get('check') or {}).get('paths') or []
    absent = [p for p in paths if not os.path.exists(ROOT + '/' + p)]
    try:
        ok, detail = check(e)
    except Exception as ex:
        ok, detail = False, 'error: %s' % ex
    if absent:
        ok, detail = False, 'missing file: %s' % ', '.join(absent)
    if ok:
        ok_n += 1
    else:
        failures.append(e['id'])
    rows.append(('OK' if ok else 'GONE', e['id'], e['change'], detail))

for status, eid, change, detail in rows:
    print('%-11s %-30s %-60s %s' % (status, eid, change[:60], detail))

print()
print('%d OK, %d superseded, %d moved to District Mocha, %d GONE, of %d entries'
      % (ok_n, superseded_n, moved_n, len(failures), len(rows)))
if failures:
    print('GONE: ' + ', '.join(failures))
sys.exit(0 if not failures else 1)
