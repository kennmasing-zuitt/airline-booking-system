# HIRAYA-5 - Footer logo slab, stylesheet versions and cleanup

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site on GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

All 20 pages are on the Mystical Escape theme (PRs #8, #10-#15; main at a5e9cca). This is the last PR before Kenneth merges release PR #9. It changes small shared things on every page; the page layouts themselves must not change apart from the footer slab.

## 1. Footer logo slab (Kenneth's review, all 20 pages)
- The footer logo slab must sit flush on the footer's bottom edge (0 px gap), and its teal line moves to the slab's TOP edge. The header slab keeps its teal line at the bottom: the header slab hangs from the top, the footer slab stands on the bottom.
- Today: `theme.css` draws the teal line for `#logo-wrapper, #footer-logo-wrapper, #footer-logo-other-wrapper` as `box-shadow: inset 0 -2px 0` (bottom). Give the two footer slabs their own rule with the line on top. On the 19 subpages `#footer-subpage` has `padding: var(--spacing-xl) 0`, which leaves the gap under `#footer-logo-other-wrapper`; remove the gap for the slab while the links and copyright keep their spacing. Check the home footer (`#footer-logo-wrapper` in `index.html`) is flush too.
- Phones have no footer slab: no change there.
- Figma is already updated: component "Footer / Subpage" `16:47` (Desktop `16:31`, slab `16:38`: y=80 in a 240 px footer, 2 px teal top stroke, no bottom stroke). File https://www.figma.com/design/rdM885pLqrH995q4N2ArD2
- DESIGN.md: add one sentence to the logo-slab note (the paragraph starting "The logo slab stays dark in both modes"): the header slab hangs from the top edge with its teal line at the bottom; the footer slab stands on the bottom edge with its teal line on top.

## 2. Version tags on stylesheet links (so a release never shows new HTML with old cached CSS)
- GitHub Pages serves CSS with `cache-control: max-age=600`. After #15, Kenneth's browser showed the new About/Contact HTML with the old cached CSS for up to 10 minutes (incognito was fine).
- Add `?v=<version>` to every local stylesheet `<link>` in all 20 HTML files (`./theme.css?v=1.0.0`, etc.; current version from `.release-please-manifest.json`). Also to `@import`s in `index.css` if any remain.
- Make release-please bump them: put `<!-- x-release-please-version -->` on each of those lines (one link per line) and list the HTML files under `extra-files` (generic updater) for the `.` package in `release-please-config.json`. Don't touch `.github/workflows/` (your token can't push it). If the generic updater cannot work on these lines, stop and say so on the card instead of inventing another scheme.

## 3. Cleanup
- `index.css`: remove the old rounded search-tab / search-panel border rules you found in HIRAYA-1 (then lines 212-238 and 303; overridden by `home.css`). Prove it with your selector audit; `index.html` must render pixel-identical.
- Delete images nothing references any more (checked on a5e9cca): `images/communication.png`, `images/hirayaLogo.png`, `images/instagram.png`, `images/tik-tok.png`, `images/twitter.png`. Re-check with grep across `*.html`, `*.css`, `Dockerfile`, `nginx.conf`, `docs/` before deleting; keep any that turn out to be used.
- Contact map: the mockup (`34:281` / `34:399`, component Map embed `33:34`) shows a visible 1px concrete border with square corners around the Google Maps iframe. `contact.css` has a rule for it, but on the live page it doesn't show. Make it render in both modes.

## Rules
- Follow DESIGN.md. No magenta added anywhere. Never widen containers; sibling cards keep equal heights.
- Every page other than the footer slab and the map border must render pixel-identical to main at 1440, 820 and 390, dark and light.

## Checks before handing over
- Footer: screenshots of every page's footer at 1440 and 820, dark and light (`~/aloop-packages/hiraya/HIRAYA-5/shots/`). Measure the slab's bottom gap = 0 and that the teal line is the slab's top 2 px; header slab unchanged.
- Pixel diff of all 20 pages against main at 1440/820/390 x dark/light; only the footer region (and the contact map border) may differ. List the result per page.
- Every HTML file: all local stylesheet links carry `?v=` and the annotation; grep proof.
- Deleted images: grep proof that nothing references them.

## Git
- No AGENTS.md: branch `fix/footer-slab-and-cleanup` from current `main` (a5e9cca or later), open a PR, **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title, e.g. `fix: footer logo slab flush to the bottom, versioned stylesheets, cleanup`. Commits conventional.
- Copy this spec into the branch as `docs/design/redesign/05-footer-and-cleanup.md`.
- Don't touch release PR #9 or `.github/workflows/`.
- Write your delivery estimate as epoch seconds to `~/aloop-packages/hiraya/HIRAYA-5/hiraya-5.eta` when you start, and update it if it changes.

## Hand back
Do NOT call request_review (it starts an automatic board review; Kenneth wants Staff to review in Slack). Post your summary as a card comment, then call `kanban_block` with kind `needs_input` and reason `Ready for Staff review: PR #<n> @ <short sha>`. Summary: PR URL, head SHA, files changed/deleted, footer measurements, pixel-diff table, grep proofs, anything you could not do.
