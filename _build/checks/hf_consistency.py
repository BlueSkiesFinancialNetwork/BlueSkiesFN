"""Every page's header nav and footer nav should match once relative paths and the current-page mark are removed.
usage: python3 -I hf_consistency.py <site_root>"""
import glob, os, re, sys
os.chdir(sys.argv[1])
def norm(s):
    s = re.sub(r'(href|src)="(\.\./)+', r'\1="', s)
    s = re.sub(r' aria-current="[^"]*"', '', s)
    s = re.sub(r' class="([^"]*?)\s*is-current\s*"', r' class="\1"', s)
    return re.sub(r'\s+', ' ', s)
hdrs, ftrs, rows = {}, {}, []
for f in sorted(glob.glob('**/index.html', recursive=True)):
    if f.startswith('_'): continue
    s = open(f).read()
    h = re.search(r'<nav class="site-nav".*?</nav>', s, re.S); n = re.search(r'<nav class="footer-nav".*?</nav>', s, re.S)
    hdrs.setdefault(norm(h.group(0)) if h else None, []).append(f)
    ftrs.setdefault(norm(n.group(0)) if n else None, []).append(f)
    rows.append((f, s.count('data-client-login'), len(re.findall(r'href="[^"]*rightcapital', s, re.I))))
print('pages:', len(rows))
print('distinct headers:', len(hdrs), [len(v) for v in hdrs.values()])
print('distinct footers:', len(ftrs), [len(v) for v in ftrs.values()])
print('client-login links per page:', sorted(set(r[1] for r in rows)), ' pages with 3:', [r[0] for r in rows if r[1] == 3])
print('rightcapital hrefs:', sum(r[2] for r in rows))
