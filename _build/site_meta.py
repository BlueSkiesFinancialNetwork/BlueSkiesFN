"""Head tags every page shares (icons, link previews, search basics, visitor stats), plus robots.txt, sitemap.xml and
site.webmanifest. Safe to run again and again: it replaces its own block in each page's <head>.

usage: python3 -I site_meta.py <site_root>   (gen_services.py and gen_wws.py also run it after writing pages)
"""
import glob
import json
import os
import re
import sys
from html import escape

# The live site's address (no slash at the end). Link previews get their picture and home-page link from it, and the
# canonical tags, the sitemap and Google's business details are on because it is set. www.blueskiesfn.com shows the
# same pages; the canonical tags tell search engines this address is the main one.
SITE_URL = 'https://blueskiesfn.com'

# NEEDS TREVOR: visitor stats. Paste the script Plausible gives you for the site (Site settings, then Site
# installation), between the triple quotes, then run _build/build.sh. Empty means no stats script on any page.
# site.js then also counts these actions as Plausible custom events; add each as a goal in Plausible to see it:
#   Book a call, Fit call booked, Free review booked, Email, Phone, Client login, Newsletter signup, Fee calculator.
ANALYTICS = """"""

NAME = 'Blue Skies Financial Network'
# Every page's link preview shows, and sends people to, the home page (Trevor's call).
PREVIEW_TITLE = NAME
PREVIEW_DESC = 'Fee-only financial planning built for pilots, from cadets to captains.'
PREVIEW_IMAGE = 'assets/brand/share.jpg'  # 1200 x 630
PREVIEW_ALT = 'Blue Skies Financial Network: financial planning built for pilots.'
THIN = 60  # pages with fewer words than this in <main> are placeholders: kept out of search until they're built

START, END = '<!-- site-meta -->', '<!-- /site-meta -->'
OLD_TAG = re.compile(r'\n\s*<(?:link rel="(?:icon|apple-touch-icon|manifest|canonical)"|meta (?:property="og:|name="twitter:|'
                     r'name="robots"))[^>]*>')


def words_in_main(s):
    main = s[s.find('<main'):s.find('</main>')]
    text = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style|svg)\b.*?</\1>', '', main, flags=re.S))
    return len(text.split())


def block(rel, url_path, indexable, home):
    t = [f'<link rel="icon" href="{rel}favicon.ico" sizes="32x32">',
         f'<link rel="icon" href="{rel}assets/brand/favicon.svg" type="image/svg+xml">',
         f'<link rel="apple-touch-icon" href="{rel}apple-touch-icon.png">',
         f'<link rel="manifest" href="{rel}site.webmanifest">']
    if not indexable:
        t.append('<meta name="robots" content="noindex">')
    t += ['<meta property="og:type" content="website">',
          f'<meta property="og:site_name" content="{NAME}">',
          f'<meta property="og:title" content="{escape(PREVIEW_TITLE)}">',
          f'<meta property="og:description" content="{escape(PREVIEW_DESC)}">']
    if SITE_URL:
        t += [f'<meta property="og:url" content="{SITE_URL}/">',
              f'<meta property="og:image" content="{SITE_URL}/{PREVIEW_IMAGE}">',
              '<meta property="og:image:width" content="1200">',
              '<meta property="og:image:height" content="630">',
              f'<meta property="og:image:alt" content="{escape(PREVIEW_ALT)}">',
              '<meta name="twitter:card" content="summary_large_image">']
        if indexable:
            t.append(f'<link rel="canonical" href="{SITE_URL}/{url_path}">')
        if home:
            org = {'@context': 'https://schema.org', '@type': 'FinancialService', 'name': NAME,
                   'url': f'{SITE_URL}/', 'logo': f'{SITE_URL}/assets/brand/icon-512.png',
                   'image': f'{SITE_URL}/{PREVIEW_IMAGE}', 'description': PREVIEW_DESC}
            t.append(f'<script type="application/ld+json">{json.dumps(org)}</script>')
    if ANALYTICS.strip():
        t.append(ANALYTICS.strip())
    return '\n  '.join([START] + t + [END])


def apply(root):
    pages = sorted(f for f in glob.glob('**/index.html', root_dir=root, recursive=True) if not f.startswith('_'))
    if os.path.exists(os.path.join(root, '404.html')):
        pages.append('404.html')
    indexed = []
    for f in pages:
        p = os.path.join(root, f)
        s = open(p).read()
        s = re.sub(r'\n\s*' + re.escape(START) + r'.*?' + re.escape(END), '', s, flags=re.S)
        head_end = s.index('</head>')
        s = OLD_TAG.sub('', s[:head_end]) + s[head_end:]
        not_found = f == '404.html'
        url_path = '' if f == 'index.html' else f[:-len('index.html')]
        rel = '/' if not_found else '../' * url_path.count('/')
        indexable = not not_found and words_in_main(s) >= THIN
        anchor = re.search(r'\n(\s*)<meta name="theme-color"[^>]*>', s)
        s = s[:anchor.end()] + '\n  ' + block(rel, url_path, indexable, f == 'index.html') + s[anchor.end():]
        open(p, 'w').write(s)
        if indexable:
            indexed.append(url_path)

    robots = 'User-agent: *\nAllow: /\n' + (f'\nSitemap: {SITE_URL}/sitemap.xml\n' if SITE_URL else '')
    open(os.path.join(root, 'robots.txt'), 'w').write(robots)
    sm = os.path.join(root, 'sitemap.xml')
    if SITE_URL:
        urls = ''.join(f'  <url><loc>{SITE_URL}/{u}</loc></url>\n' for u in indexed)
        open(sm, 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n'
                            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    elif os.path.exists(sm):
        os.remove(sm)
    manifest = {'name': NAME, 'short_name': 'Blue Skies', 'start_url': './', 'display': 'browser',
                'theme_color': '#004B8D', 'background_color': '#ffffff',
                'icons': [{'src': 'assets/brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                          {'src': 'assets/brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                          {'src': 'assets/brand/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png',
                           'purpose': 'maskable'}]}
    open(os.path.join(root, 'site.webmanifest'), 'w').write(json.dumps(manifest, indent=2) + '\n')
    return pages, indexed


if __name__ == '__main__':
    pages, indexed = apply(sys.argv[1])
    print(f'site meta: {len(pages)} pages, {len(indexed)} in search:', ' '.join(u or '/' for u in indexed))
