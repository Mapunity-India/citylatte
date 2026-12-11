#!/usr/bin/env python3
"""Cut a patch zip: everything that changed since a named base release.

    python3 patch.py --from v151 --to v152
    python3 patch.py --from v151 --to v152 --dry-run

The base is a manifest in tools/manifests. The patch carries the changed and new
files at repo-root paths, a DELETED.txt naming what must be removed, and an
APPLY.txt stating the base. Intermediate releases do not matter: this diffs the
base against the tree as it stands.
"""
import argparse, hashlib, json, os, sys, zipfile

ROOT = '/scratch/work/suite'
STORE = os.path.join(ROOT, 'tools', 'manifests')
SKIP_DIRS = {'.git', '__pycache__', 'vault'}

def scan():
    out = {}
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if f in ('.DS_Store',) or f.endswith('.tmp'):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, ROOT)
            data = open(p, 'rb').read()
            out[rel] = [hashlib.sha256(data).hexdigest(), len(data)]
    return out

def h(v):
    """manifests come in two shapes: [sha256, size] from manifest.py and a bare
    sha256 from older patch.py runs. Accept both."""
    return v[0] if isinstance(v, list) else v

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='base', required=True)
    ap.add_argument('--to', dest='tag', required=True)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    base_path = os.path.join(STORE, a.base + '.json')
    if not os.path.exists(base_path):
        sys.exit('no manifest for base %s' % a.base)
    base = json.load(open(base_path))
    now = scan()

    changed = sorted(k for k in now if k in base and h(base[k]) != now[k][0])
    added = sorted(k for k in now if k not in base)
    removed = sorted(k for k in base if k not in now)

    print('base %s -> %s' % (a.base, a.tag))
    print('  changed %d, added %d, removed %d' % (len(changed), len(added), len(removed)))
    for k in changed: print('   M', k)
    for k in added:   print('   A', k)
    for k in removed: print('   D', k)
    if a.dry_run:
        return

    # record the new state so the next patch can be cut from it
    json.dump(now, open(os.path.join(STORE, a.tag + '.json'), 'w'), indent=0, sort_keys=True)
    json.dump(now, open(os.path.join(ROOT, 'MANIFEST.json'), 'w'), indent=0, sort_keys=True)

    out = '/scratch/work/%s-patch-from-%s.zip' % (a.tag, a.base)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for rel in changed + added:
            z.write(os.path.join(ROOT, rel), rel)
        z.writestr('APPLY.txt',
            'Patch for the governance suite.\n\n'
            'Base: %s  (this patch must be applied on top of %s)\n'
            'Result: %s\n\n'
            'Unpack at the repository root. The paths inside are relative to the root,\n'
            'so resilience/events/akvan.html lands in resilience/events/akvan.html.\n\n'
            'Then delete the paths listed in DELETED.txt, if any, and commit.\n'
            % (a.base, a.base, a.tag))
        if removed:
            z.writestr('DELETED.txt', '\n'.join(removed) + '\n')
    print('\nwrote %s (%d KB, %d files)' % (out, os.path.getsize(out)//1024, len(changed)+len(added)))

if __name__ == '__main__':
    main()
