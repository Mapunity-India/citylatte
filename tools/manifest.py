#!/usr/bin/env python3
"""Version manifests and marginal (delta) zips for the suite.

    python3 manifest.py write v122              record the current tree as v122
    python3 manifest.py diff  v122              list changed / added / deleted since v122
    python3 manifest.py zip   v122 v123         zip only what changed since v122
    python3 manifest.py full  v123              zip the whole tree
    python3 manifest.py vault v123              zip the vault on its own

Add --with-vault to include the vault's source documents.

A manifest is one JSON file: {path: [sha256, size]} for every file in the tree.
It is written to the tree root as MANIFEST.json (so it travels inside each
archive and anyone can diff two versions) and copied to /scratch/work/manifests/.
"""
import hashlib, json, os, subprocess, sys, shutil, datetime

ROOT = '/scratch/work/suite'
STORE = os.path.join(ROOT, 'tools', 'manifests')   # kept in the tree, so every zip carries its own history
SKIP = {'.DS_Store', 'MANIFEST.json'}
# The vault holds source documents — 19 MB in South alone. Archives leave the
# payload out and keep only the vault READMEs, so the archive says what exists
# without carrying every scan. Pass --with-vault to include the documents.
WITH_VAULT = '--with-vault' in sys.argv

def in_vault(rel):
    parts = rel.split(os.sep)
    return 'vault' in parts          # the archive excludes vault entirely, so the manifest does too

def scan(root=ROOT):
    out = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.git', '__pycache__')]
        for fn in filenames:
            if fn in SKIP:
                continue
            rel = os.path.relpath(os.path.join(dirpath, fn), root)
            if not WITH_VAULT and in_vault(rel):
                continue
            full = os.path.join(dirpath, fn)
            with open(full, 'rb') as f:
                h = hashlib.sha256(f.read()).hexdigest()
            out[rel] = [h, os.path.getsize(full)]
    return out

def load(tag):
    for p in (os.path.join(STORE, tag + '.json'), os.path.join(ROOT, 'MANIFEST.json')):
        if os.path.exists(p):
            m = json.load(open(p))
            if not WITH_VAULT:
                m = {k: v for k, v in m.items() if not in_vault(k)}
            return m
    sys.exit('no manifest for %s' % tag)

def write(tag):
    os.makedirs(STORE, exist_ok=True)
    m = scan()
    json.dump(m, open(os.path.join(STORE, tag + '.json'), 'w'), indent=0, sort_keys=True)
    json.dump(m, open(os.path.join(ROOT, 'MANIFEST.json'), 'w'), indent=0, sort_keys=True)
    print('%s: %d files recorded' % (tag, len(m)))

def diff(tag):
    old, new = load(tag), scan()
    added = sorted(set(new) - set(old))
    deleted = sorted(set(old) - set(new))
    changed = sorted(p for p in set(old) & set(new) if old[p][0] != new[p][0])
    return changed, added, deleted

def show(tag):
    c, a, d = diff(tag)
    print('since %s: %d changed, %d added, %d deleted' % (tag, len(c), len(a), len(d)))
    for p in c: print('  M %s' % p)
    for p in a: print('  A %s' % p)
    for p in d: print('  D %s' % p)

def zip_delta(tag, newtag):
    c, a, d = diff(tag)
    files = c + a
    if not files:
        print('nothing changed since %s' % tag); return
    # record the new version first, so the manifest inside the zip is current
    write(newtag)
    out = '/scratch/output/governance-suite-%s.zip' % newtag
    if os.path.exists(out): os.remove(out)
    tmp = '/tmp/delta-list.txt'
    with open(tmp, 'w') as f:
        for p in files: f.write(p + '\n')
        f.write('MANIFEST.json\n')
    subprocess.check_call(['zip', '-q', out, '-@'], cwd=ROOT, stdin=open(tmp))
    print('%s: %d files (%d changed, %d added), %d deleted' % (newtag, len(files) + 1, len(c), len(a), len(d)))
    print('written: %s (%.1f KB)' % (out, os.path.getsize(out) / 1024))


def zip_full(tag):
    """A complete archive of the tree, cut from inside it, vault payload optional."""
    write(tag)
    out = '/scratch/output/governance-suite-%s.zip' % tag
    if os.path.exists(out): os.remove(out)
    files = sorted(list(scan()) + ['MANIFEST.json'])
    tmp = '/tmp/full-list.txt'
    with open(tmp, 'w') as f:
        for p in files: f.write(p + '\n')
    subprocess.check_call(['zip', '-q', out, '-@'], cwd=ROOT, stdin=open(tmp))
    kb = os.path.getsize(out) / 1024
    print('%s: %d files%s, %.1f MB -> %s' % (tag, len(files),
          '' if WITH_VAULT else ' (vault documents excluded)', kb / 1024, out))


def zip_vault(tag):
    """The vault on its own, so the sources are durable without fattening the site archive."""
    out = '/scratch/output/governance-suite-vault-%s.zip' % tag
    if os.path.exists(out): os.remove(out)
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        for fn in filenames:
            rel = os.path.relpath(os.path.join(dirpath, fn), ROOT)
            if 'vault' in rel.split(os.sep) and fn != 'MANIFEST.json':
                files.append(rel)
    if not files:
        print('no vault documents to archive'); return
    tmp = '/tmp/vault-list.txt'
    with open(tmp, 'w') as f:
        for p in sorted(files): f.write(p + '\n')
    subprocess.check_call(['zip', '-q', out, '-@'], cwd=ROOT, stdin=open(tmp))
    print('vault %s: %d files, %.1f MB -> %s' % (tag, len(files), os.path.getsize(out)/1e6, out))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'write': write(sys.argv[2])
    elif cmd == 'diff': show(sys.argv[2])
    elif cmd == 'zip': zip_delta(sys.argv[2], sys.argv[3])
    elif cmd == 'full': zip_full(sys.argv[2])
    elif cmd == 'vault': zip_vault(sys.argv[2])
    else: sys.exit(__doc__)
