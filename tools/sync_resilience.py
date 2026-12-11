#!/usr/bin/env python3
"""Keep the South's resilience page in step with the Resilience suite's cities page.

The rule between the two files is: **identical between the header and the footer**. City Latte
supplies the header (eyebrow, title, band, mark) and the footer (shared-footer-city.js); everything
else comes from upstream, untouched.

    python3 tools/sync_resilience.py --repo                     # pull upstream from GitHub, then merge
    python3 tools/sync_resilience.py path/to/cities.html        # merge and write
    python3 tools/sync_resilience.py path/to/cities.html --check # report only, exit 1 if stale
    python3 tools/sync_resilience.py --state                    # what was last synced

The upstream file is downloaded by hand — the sandbox cannot reach resilience.mapunity.com — so the
tool takes a path and never fetches. A sha256 of the upstream is kept beside the page in
`resilience.sync.json`, which is what makes "is this stale?" a question with an answer.
"""
import hashlib
import json
import shutil
import subprocess
import os
import re
import sys
import time

SUITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(SUITE, 'karnataka/ulbs/bengaluru-south/resilience.html')
STATE = os.path.join(SUITE, 'karnataka/ulbs/bengaluru-south/resilience.sync.json')

CL_SHELL_CSS = """
/* ---- City Latte shell: header and page frame, carried from the South hub ---- */
:root{
  --font-display:'Instrument Serif',Georgia,serif;
  --font-body:'DM Sans',system-ui,sans-serif;
  --font-mono:'JetBrains Mono','SF Mono',Consolas,monospace;
  --cl-accent:#b05529; --cl-text:#1c1917; --cl-dim:#78716c; --cl-bright:#0c0a09;
  --border-bright:rgba(0,0,0,0.18);
}
.page{max-width:1190px;margin:0 auto;padding:0 24px 96px}
.page .wrap{max-width:none;padding:0}
.hero{padding:44px 120px 21px 0;border-bottom:1px solid var(--border-bright);position:relative;margin:0 0 18px}
.hero::after{content:'';position:absolute;left:-24px;right:-24px;bottom:0;height:2px;
  border-top:4px solid #E9B422;border-bottom:4px solid #B3212D;background:rgba(0,0,0,0.12)}
.hero__text{min-width:0}
.hero__eyebrow{font-family:var(--font-mono);font-size:11px;font-weight:700;text-transform:uppercase;
  letter-spacing:2.5px;color:var(--cl-accent);margin-bottom:6px}
.hero h1{font-family:var(--font-display);font-size:clamp(28px,4vw,40px);font-weight:400;line-height:1.15;
  color:var(--cl-accent);margin:2px 0}
.hero__sub{font-family:var(--font-body);font-size:16px;color:#2b2620;margin:6px 0 0}
.hero__logo{height:104px;width:auto;flex-shrink:0;position:absolute;right:0;bottom:22px}
@media (max-width:900px){
  .hero{padding-right:0}
  .hero__logo{position:static;height:64px;margin-top:12px;display:block}
}
"""

CL_HEADER = """<div class="page">
  <div class="hero">
    <div class="hero__text">
      <div class="hero__eyebrow">Bengaluru South</div>
      <h1>Resilience</h1>
      <p class="hero__sub">What starts a response, who acts, and where.</p>
    </div>
    <img class="hero__logo" src="../../../logos/city-latte.png" alt="City Latte">
  </div>
  <div class="wrap">
"""


def merge(src):
    """Take upstream's cities.html and return it inside the City Latte shell."""
    # 1. the resilience suite's own header gives way to CL's
    start = src.index('<div class="wrap">')
    hdr_start = src.index('<header class="header">', start)
    hdr_end = src.index('</header>', hdr_start) + len('</header>')
    src = src[:start] + CL_HEADER + src[hdr_end:]

    # 2. close the frame, drop the rule that sat above the footer
    src = src.replace('  <div class="footrule" aria-hidden="true"></div>\n\n</div>',
                      '  </div>\n</div>')
    src = src.replace('<div class="footrule" aria-hidden="true"></div>', '')

    # 3. CL's footer
    src = src.replace('</body>', '<script src="../../../shared-footer-city.js"></script>\n</body>')

    # 4. the shell's styles last, so they win where the two sheets overlap
    src = src.replace('</style>', CL_SHELL_CSS + '\n</style>', 1)

    # 5. title and favicon follow City Latte
    src = re.sub(r'<title>.*?</title>', '<title>Resilience &mdash; Bengaluru South</title>', src, count=1, flags=re.S)
    src = re.sub(r'<link rel="icon"[^>]*>',
                 '<link rel="icon" type="image/png" href="../../../logos/city-latte.png">', src, count=1)
    return src


def body_hash(html):
    """A hash of what must match upstream: everything between the shell's header and footer."""
    i = html.find('<div class="wrap">')
    j = html.rfind('<script src="../../../shared-footer-city.js"></script>')
    return hashlib.sha256(html[i:j].encode('utf-8')).hexdigest()[:16]


REPO = 'Mapunity-India/resilience'
REPO_FILE = 'cities.html'
REPO_DIR = '/scratch/work/gh_resilience'


def pull_repo():
    """Shallow clone or fast-forward the upstream repo; return the path to its cities.html."""
    if os.path.isdir(os.path.join(REPO_DIR, '.git')):
        subprocess.run(['git', '-C', REPO_DIR, 'pull', '--ff-only', '--depth', '1', '--quiet'],
                       check=False)
    else:
        shutil.rmtree(REPO_DIR, ignore_errors=True)
        r = subprocess.run(['git', 'clone', '--depth', '1', '--quiet',
                            f'https://github.com/{REPO}.git', REPO_DIR], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f'could not clone {REPO}: {r.stderr.strip()[:200]}')
    path = os.path.join(REPO_DIR, REPO_FILE)
    if not os.path.exists(path):
        raise SystemExit(f'{REPO} has no {REPO_FILE}')
    commit = subprocess.run(['git', '-C', REPO_DIR, 'log', '-1', '--format=%h %ad %s', '--date=short'],
                            capture_output=True, text=True).stdout.strip()
    print(f'upstream {REPO} @ {commit}')
    return path


def main(argv):
    if '--state' in argv:
        if not os.path.exists(STATE):
            print('never synced')
            return 0
        print(json.dumps(json.load(open(STATE)), indent=2))
        return 0

    if not argv or (argv[0].startswith('-') and argv[0] != '--repo'):
        print(__doc__)
        return 2

    if argv[0] == '--repo':
        upstream_path = pull_repo()
        rest = argv[1:]
    else:
        upstream_path = argv[0]
        rest = argv[1:]
    check = '--check' in rest
    raw = open(upstream_path, encoding='utf-8').read()
    up_hash = hashlib.sha256(raw.encode('utf-8')).hexdigest()

    merged = merge(raw)
    current = open(PAGE, encoding='utf-8').read() if os.path.exists(PAGE) else ''

    if check:
        state = json.load(open(STATE)) if os.path.exists(STATE) else {}
        same_content = current and body_hash(current) == body_hash(merged)
        print(f'upstream  {upstream_path}')
        print(f'  sha256  {up_hash[:16]}  (last synced: {state.get("upstream_sha256", "never")[:16]})')
        print(f'  content {"matches" if same_content else "DIFFERS from"} the page')
        if not same_content:
            print('  run without --check to bring the page into sync')
        return 0 if same_content else 1

    if merged == current:
        print('page already in sync — nothing written')
    else:
        open(PAGE, 'w', encoding='utf-8').write(merged)
        print(f'page updated: {len(current)} -> {len(merged)} bytes')

    json.dump({'upstream_path': os.path.basename(upstream_path),
               'upstream_sha256': up_hash,
               'body_sha256': body_hash(merged),
               'synced_at': time.strftime('%Y-%m-%d %H:%M IST')},
              open(STATE, 'w'), indent=2)
    print(f'state written to {os.path.relpath(STATE, SUITE)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
