#!/usr/bin/env python3
"""Deliver one page to /scratch/output as a self-contained copy.

    python3 tools/deliver.py karnataka/ulbs/bengaluru-south/map.html

- refreshes the build stamp right after the doctype to the current IST time
- inlines every local <img src> and CSS url() as a data URI (delivered copy only,
  the tree keeps its ordinary paths)
- writes /scratch/output/<name as in tree>
"""
import base64, datetime, mimetypes, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/scratch/output'

def ist_now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))

def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or 'application/octet-stream'
    with open(path, 'rb') as fh:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(fh.read()).decode())

def main(rel):
    src = os.path.join(ROOT, rel)
    s = open(src, encoding='utf-8').read()
    base = os.path.dirname(src)
    stamp = '<!-- %s | built %s IST -->' % (os.path.basename(rel)[:-5],
                                            ist_now().strftime('%Y-%m-%d %H:%M'))

    # refresh the newest stamp, or add one after the doctype
    m = re.search(r'<!DOCTYPE html>\s*\n(?:<!-- [^\n]*built[^\n]*-->\s*\n)*', s)
    if m:
        head = m.group(0)
        lines = [l for l in head.splitlines() if l.strip() and not l.startswith('<!DOCTYPE')]
        s = s.replace(head, '<!DOCTYPE html>\n' + stamp + '\n', 1)
    else:
        s = stamp + '\n' + s

    inlined = []
    def img(mm):
        ref = mm.group(2)
        if re.match(r'^(https?:|data:|//)', ref):
            return mm.group(0)
        p = os.path.normpath(os.path.join(base, ref))
        if not os.path.isfile(p):
            return mm.group(0)
        inlined.append(ref)
        return '%s%s%s' % (mm.group(1), data_uri(p), mm.group(3))

    s = re.sub(r'(<img\b[^>]*?\bsrc=")([^"]+)(")', img, s)

    def css(mm):
        ref = mm.group(2)
        if re.match(r'^(https?:|data:|//|#)', ref):
            return mm.group(0)
        p = os.path.normpath(os.path.join(base, ref))
        if not os.path.isfile(p):
            return mm.group(0)
        inlined.append(ref)
        return '%s%s%s' % (mm.group(1), data_uri(p), mm.group(3))

    s = re.sub(r'(url\(["\']?)([^"\')]+)(["\']?\))', css, s)

    # the shared footer is a script that derives its own logo path from its src;
    # inline it and hand it a data URI instead
    def footer(m):
        attrs, ref = m.group(1) + m.group(3), m.group(2)
        p = os.path.normpath(os.path.join(base, ref))
        if not os.path.isfile(p):
            return m.group(0)
        body = open(p, encoding='utf-8').read()
        here = os.path.dirname(p)
        # the script names its own mark: return b+'logos/dmocha.jpg'; etc.
        lm = re.search(r"return b\+'logos/([^']+)'", body)
        logo = os.path.join(here, 'logos', lm.group(1)) if lm else ''
        if logo and os.path.isfile(logo):
            body = re.sub(r'var logo = \(function\(\)\{.*?\}\)\(\);',
                          'var logo = "%s";' % data_uri(logo), body, count=1, flags=re.S)
            inlined.append(os.path.relpath(logo, ROOT))
        inlined.append(ref)
        # a script inlined into the page must not contain a literal </script>:
        # the shared footers print one in their usage comment, and the browser
        # would end the element there and render the rest as text
        body = body.replace('</script', '<\\/script')
        return '<script%s>%s</script>' % (attrs, body)

    # any local script: the preview panel resolves no relative paths
    # attribute values may contain '>' — every data-sources line carries <strong> —
    # so the tag is matched attribute by attribute rather than with [^>]*
    tag = r'(?:"[^"]*"|\'[^\']*\'|[^>"\'])'
    s = re.sub(r'<script\b(%s*?)\bsrc="([^"]*\.js)"(%s*)></script>' % (tag, tag),
               footer, s)

    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, os.path.basename(rel))
    tmp = dst + '.part'
    open(tmp, 'w', encoding='utf-8').write(s)
    os.replace(tmp, dst)
    print('delivered %s -> %s (%d bytes), inlined %d asset(s): %s'
          % (rel, dst, os.path.getsize(dst), len(inlined), ', '.join(sorted(set(inlined))) or 'none'))
    print('stamp:', stamp)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'karnataka/ulbs/bengaluru-south/map.html')
