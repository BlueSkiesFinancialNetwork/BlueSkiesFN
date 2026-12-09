# How the site is built

Most pages are written by the small Python scripts in this folder. The words for each page are in plain text inside
its script, so updating a page means editing its script, then rebuilding.

**Don't edit a generated page's HTML directly.** The next rebuild writes over it. Change the script instead.

## Which file holds what

| Page or part | Edit this |
|---|---|
| Home page | `../index.html`, by hand. The build refreshes its menu, footer, booking box and airline logo strip (`patch_hand_pages.py`, `patch_marquee.py`). |
| Styles and page behaviour | `../assets/site.css` and `../assets/site.js`, by hand |
| Header, footer, menu, contact details, client login link, the booking box at the bottom of each page and its Calendly link (`CALENDLY`) | `common.py` |
| Services, Pricing, Copilot, 404 | `gen_services.py`, with `pricing.py` (fees, tiers, calculator) and `copilot.py` |
| Business Owners | `gen_biz.py` |
| Cadet, First Officer, Captain, Why Blue Skies | `gen_seats.py`. Prices come from `pricing.py`, so they always match the Pricing page. |
| Case stories | `gen_cases.py`, with the client profiles in `cases_data.py` |
| Free Reviews | `gen_reviews.py`. The three reviews' booking links are `REVIEW_CALENDLY` in `common.py`. |
| Privacy | `gen_legal.py` |
| Who We Serve | `gen_wws.py`. `silhouette.json` is the outline of the map. |
| Each airline page | `gen_delta.py`, `gen_united.py`, `gen_alaska.py` and so on. `airline.py` is the layout they share. |
| Site address, link previews, sitemap, robots.txt, visitor stats | `site_meta.py` |

Notes starting with `NEEDS TREVOR` mark something still waiting on information or a decision. They live in
the build scripts only: the last build step (`strip_notes.py`) takes them out of the pages, so visitors can't read
them with View Source. To list what's still open: `grep -rn "NEEDS TREVOR" _build/*.py`.

## Rebuild and check

```sh
_build/build.sh   # rebuild every generated page
_build/check.sh   # check every page
```

`build.sh` needs Python 3 only. Running it twice gives the same result.

`check.sh` does four things:

1. Confirms every page has the same menu and footer.
2. Looks for broken links between pages.
3. Opens each page at phone and desktop width. It flags anything wider than the screen, heading order problems,
   images with no description, small tap targets, tiny text and script errors.
4. Checks colour contrast. It prints nothing when every page passes.

Steps 3 and 4 need Node with Playwright and its Chromium browser. Step 4 installs its one package (axe-core) itself.

These flags from step 3 are expected, because their sizes were chosen on purpose:

- Small text on Pricing: the compare table, the badge, the fee table and the compact phone calculator.
- Small text on Business Owners: the fee table.
- Small text on Who We Serve: the map labels.
- Two small tap targets on Pricing: the "Learn more" link to the Copilot page and the asterisk that jumps to the
  note on alternative investments.

And this one from step 4:

- Contrast on the home page: the big outlined numbers 01, 02 and 03 beside "The Blue Skies 3 C's". They are
  decoration, hidden from screen readers; the list already numbers the three C's.

## Publishing

Folders starting with `_` (`_build`, `_plan`, `_source`) are working files, not part of the website. Leave them out
when uploading the site to a host.

The live site deploys from GitHub to Hostinger, which copies the whole repository. Its settings: root directory = the
top of the repository, no build command, no output directory, no environment variables. Two files make that work:

- `package.json` at the top holds nothing but a name. Hostinger only offers folders that have one. Keep it the only
  one in the repository: when `_build/checks` had its own, Hostinger chose that folder and published the test tools
  instead of the site. (That is why check.sh installs its checker package without a package.json.)
- `.htaccess` answers "not found" for the working folders, hidden files (`.git`, `.env`) and the host's setup files,
  so only the site itself can be opened.

Every push to `main` on GitHub goes live by itself (Hostinger's auto-deployment, about a minute). The build's
`asset_versions.py` step tags the links to site.css and site.js with a fingerprint of each file
(`site.css?v=e96f94a7`): Hostinger tells browsers to keep those two files for 7 days, and the tag changing is what
makes browsers fetch the new copy right after an update. `site_meta.py` writes `sitemap.xml` and `robots.txt` from
the site's address (`SITE_URL`), listing every page that is in search.
