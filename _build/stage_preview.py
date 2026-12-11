"""Copy the site into a folder for the private preview artifact, rewriting folder links (pricing/) to
index.html files, which the preview needs. Prints the files that changed since the last run.

usage: python3 -I _build/stage_preview.py <site_root> <staging_folder>
Then publish the printed files to the preview artifact (see .claude/CLAUDE.md).
"""
import os, re, shutil, sys
src, dst = sys.argv[1], sys.argv[2]
def fix(m):
    attr, url = m.group(1), m.group(2)
    if re.match(r'^(https?:|mailto:|tel:|#|data:|javascript:)', url): return m.group(0)
    path, sep, rest = re.match(r'^([^#?]*)([#?]?)(.*)$', url).groups()
    if path == '' : return m.group(0)
    if path.endswith('/'): path += 'index.html'
    elif path in ('.', '..'): path += '/index.html'
    return f'{attr}="{path}{sep}{rest}"'
changed = []
for root, dirs, files in os.walk(src):
    dirs[:] = [d for d in dirs if not d.startswith(('.', '_'))]
    for f in files:
        p = os.path.join(root, f); rel = os.path.relpath(p, src)
        if f.startswith('.') or rel in ('README.md', 'package.json'): continue  # package.json is only for the host
        out = os.path.join(dst, rel)
        if f.endswith('.html'):
            data = re.sub(r'(href)="([^"]*)"', fix, open(p).read()).encode()
        else:
            data = open(p, 'rb').read()
        if os.path.exists(out) and open(out, 'rb').read() == data: continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'wb').write(data); changed.append(rel)
print('\n'.join(changed))
