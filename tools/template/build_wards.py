#!/usr/bin/env python3
"""Build one page per ward from assets/wards-data.js.

    python3 build_wards.py --city "Your City"

Reads the wards in assets/wards-data.js, writes wards/<slug>.html from the shell
in wards/_ward.html, and rebuilds both tables in wards.html — the list of wards,
and the one-line notes beside them.

A ward page built here carries the map and the tables with "to gather" where a
value is not known yet. Fill those in the page itself: this script will not
overwrite a ward page that already exists unless you pass --force, so it is safe
to re-run every time you add a ward.
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'assets', 'wards-data.js')
SHELL = os.path.join(ROOT, 'wards', '_ward.html')
LIST = os.path.join(ROOT, 'wards.html')

def load():
    src = open(DATA, encoding='utf-8').read()
    i = src.index('window.WARD_DATA')
    return json.loads(src[src.index('{', i):].rstrip().rstrip(';'))

def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-') or 'ward'

def row(no, name, href):
    return ('<tr data-row="w-%d"><td class="wnum">%d</td>'
            '<td class="wname"><a href="%s">%s</a></td>'
            '<td class="km"><span class="tbd">to gather</span></td>'
            '<td class="km"><span class="tbd">to gather</span></td>'
            '<td class="km"><span class="tbd">to gather</span></td>'
            '<td class="sch"><span class="tbd">to gather</span></td>'
            '<td class="blank">&mdash;</td></tr>' % (no, no, href, name))

def note(no, name):
    return ('<tr><td class="wnum">%d</td><td class="wname">%s</td>'
            '<td class="note" contenteditable="true" data-key="w-%d::note" '
            'data-ph="[add a note]"></td></tr>' % (no, name, no))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--city', default='Your City')
    ap.add_argument('--force', action='store_true',
                    help='rewrite ward pages that already exist')
    a = ap.parse_args()

    wards = load().get('wards') or []
    if not wards:
        print('No wards in assets/wards-data.js yet. Add them there first.')
        return 1

    shell = open(SHELL, encoding='utf-8').read()
    made = kept = 0
    for i, w in enumerate(wards, 1):
        name = w['name']
        out = os.path.join(ROOT, 'wards', slug(name) + '.html')
        if os.path.exists(out) and not a.force:
            kept += 1
            continue
        page = (shell.replace('{{WARD_NAME}}', name.replace('"', '&quot;'))
                     .replace('{{WARD_NUMBER}}', str(i))
                     .replace('{{CITY}}', a.city))
        open(out, 'w', encoding='utf-8').write(page)
        made += 1

    html = open(LIST, encoding='utf-8').read()
    tables = iter([
        '<tbody>\n' + '\n'.join(row(i, w['name'], 'wards/' + slug(w['name']) + '.html')
                               for i, w in enumerate(wards, 1)) + '\n</tbody>',
        '<tbody>\n' + '\n'.join(note(i, w['name']) for i, w in enumerate(wards, 1)) + '\n</tbody>',
    ])
    html, n = re.subn(r'<tbody>.*?</tbody>', lambda m: next(tables, m.group(0)),
                      html, flags=re.S)
    if n < 2:
        print('wards.html does not have both tables to fill (%d found).' % n)
        return 1
    open(LIST, 'w', encoding='utf-8').write(html.replace('{{CITY}}', a.city))

    print('%d ward pages written, %d left alone, %d rows in wards.html'
          % (made, kept, len(wards)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
