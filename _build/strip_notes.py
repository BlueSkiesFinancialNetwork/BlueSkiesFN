"""Last build step: take the NEEDS TREVOR notes out of the served pages.

The notes stay in the build scripts (and in index.html's footer source, common.py), where they mark what is still
waiting on information. Visitors can read any HTML comment with View Source, so the pages that go live carry none of
them. Safe to run again and again.

usage: python3 -I strip_notes.py <site_root>
"""
import glob
import os
import re
import sys

root = sys.argv[1]
NOTE = r'<!--\s*NEEDS TREVOR:(?:(?!-->).)*-->'  # one note, never running past its own end
LINE = re.compile(r'^[ \t]*' + NOTE + r'[ \t]*\n', re.S | re.M)  # a note on a line of its own: drop the line
INLINE = re.compile(NOTE, re.S)  # a note beside other markup: drop just the note

changed = 0
pages = [p for p in glob.glob(os.path.join(root, '**', '*.html'), recursive=True)
         if not os.path.relpath(p, root).startswith(('_', '.'))]
for path in pages:
    with open(path, encoding='utf-8') as f:
        s = f.read()
    out = INLINE.sub('', LINE.sub('', s))
    if out != s:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(out)
        changed += 1
left = sum(open(p, encoding='utf-8').read().count('NEEDS TREVOR') for p in pages)
assert left == 0, f'{left} notes left in the served pages'
print(f'strip_notes: {changed} pages cleaned, {len(pages)} checked')
