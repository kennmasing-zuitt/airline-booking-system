# HIRAYA-2 - Destination pages restyle (Mystical Escape)

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site (HTML + CSS + Bootstrap) on GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

PR 2 of 4. Done so far: home (PRs #8, #10, #11) and Flight listings (PR #12, merged as c7ca84f; card t_3725a3c7, spec `docs/design/redesign/01-flight-listings.md`). Read PR #12 first: reuse its `subpage.css` (dusk header, hollow headline, subpage footer, nav active state) and its techniques.

Scope: the six destination pages only: `samar.html`, `antique.html`, `batanes.html`, `benguet.html`, `quezon.html`, `siquijor.html` (+ `flightDetails.css`). They share one template; only the per-destination text, images and links differ. Do not touch the booking, about, contact or confirmation pages.

## Sources of truth (in this order)
1. `DESIGN.md` (repo root). If anything disagrees, DESIGN.md wins. Kenneth: "Follow DESIGN.md directive."
2. Approved Figma mockups, file https://www.figma.com/design/rdM885pLqrH995q4N2ArD2
   - Page "Destination pages": Desktop Dark `24:67`, Desktop Light `24:175`, Mobile Dark `24:283`, Mobile Light `24:382` (Samar is the template). Spec note on that page.
   - Page "Components": Button `24:10`, Booking summary `24:54` (use Context=Destination), Amenity tile `24:56`, Info cell `24:62`, plus Nav `16:30` and Footer / Subpage `16:47`.
   - PNG exports: `~/aloop-packages/hiraya/HIRAYA-2/mockups/destination-{desktop,mobile}-{dark,light}.png`
3. Existing code: `theme.css`, `subpage.css` (from PR #12), `home.css`.

## What to build
- Header: dusk band, hollow stretched headline with the destination name (bigger than Flight listings: Gloock 144 desktop / 96 mobile in the mockup; scale with the viewport like PR #12), the subheading, then the overview paragraph (max ~640px, muted text). Headline starts 40px below the logo slab.
- Content, desktop: details column (flex) | 48px | Booking summary 312px. Details = "Flight information" grid of info cells (3 columns desktop, 2 on phones) and "Amenities included" 2x2 tiles (1 column on phones). Phones: one column, summary last.
- Booking summary (Destination context): fare `PHP 2,500` + class, the destination photo, flight / route / departure date / duration, then the page's only magenta action, the existing link to `booking<Dest>.html`, labelled "Book flight".
- Times and dates in DM Mono data style per DESIGN.md: `06:20`, `30 SEP 2026` (site shows 6:20 AM / September 30, 2026). Kenneth approved this.
- Nav: "Flights" active. Link `subpage.css` directly in each page (PR #12 removed the `flightListings.css` import from `index.css`).
- Keep all placeholder data, per-destination copy, images and links. Use existing files in `images/`; no new images.

## Kenneth's review rules
- Never widen a container to fit content; make text adjust (container query units / clamp).
- Sibling cards/tiles in a row share the tallest one's height (stretch, never a fixed height).
- No magenta where there is no primary action.
- Measure alignment, overlap and horizontal overflow at every width; nothing touches by accident.

## Checks before handing over
- All six pages: screenshots at 1440, 820 and 390, dark and light (save to `~/aloop-packages/hiraya/HIRAYA-2/shots/`). Compare Samar against the mockup PNGs; check the other five for longer names/overviews (headline must not overflow; e.g. Siquijor, Benguet).
- No horizontal overflow at 320-1920; equal tile heights; headline clear of the logo slab and subheading.
- Every "Book flight" goes to its own booking page; all links resolve; keyboard focus visible.
- `index.html` and `flightListings.html` render exactly as on main.

## Git
- No AGENTS.md: branch `style/destination-pages-mystical-escape` from current `main` (c7ca84f or later), open a PR, **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title, e.g. `feat: Mystical Escape theme for destination pages (dark and light)`. Commits conventional.
- Copy this spec into the branch as `docs/design/redesign/02-destination-pages.md`.
- Don't touch release PR #9 or `.github/workflows/`.

## Hand back
Request review with reviewer `cloud`. Summary: PR URL, head SHA, files changed, screenshot folder, overflow measurements, deviations from the mockup.
