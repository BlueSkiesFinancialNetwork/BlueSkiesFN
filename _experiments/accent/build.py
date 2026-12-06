"""Build the color-idea preview: a copy of the staged site with accent.css and the switch added to every page.

usage: python3 -I build.py <staged site dir> <out dir>
The staged site is what stage.py writes for the main preview. The live site is never changed.
"""
import os
import re
import shutil
import sys

src, out = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(out):
    shutil.rmtree(out)
shutil.copytree(src, out, ignore=shutil.ignore_patterns('undefined'))
for f in ('accent.css', 'accent-preview.js'):
    shutil.copy(os.path.join(here, f), os.path.join(out, 'assets', f))
n = 0
for dirpath, _, files in os.walk(out):
    for f in files:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dirpath, f)
        s = open(p).read()
        m = re.search(r'<link rel="stylesheet" href="((?:\.\./)*)assets/site\.css">', s)
        assert m, p
        rel = m.group(1)
        add = (f'{m.group(0)}\n  <link rel="stylesheet" href="{rel}assets/accent.css">'
               f'\n  <script src="{rel}assets/accent-preview.js"></script>')
        s = s.replace(m.group(0), add, 1)
        open(p, 'w').write(s)
        n += 1
print(n, 'pages')
