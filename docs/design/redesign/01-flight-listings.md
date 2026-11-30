# HIRAYA-1 - Flight listings restyle (Mystical Escape)

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site (HTML + CSS + Bootstrap), published to GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

This is PR 1 of 4. The home page is already done (PRs #8, #10, #11). Groups, one PR each, in this order:
1. **Flight listings** — `flightListings.html` (this card)
2. Destination pages — `samar/antique/batanes/benguet/quezon/siquijor.html` (later card)
3. Booking pages — `booking*.html` (later card)
4. About, Contact, Confirmation (later card)

Do only group 1 here. Do not touch the other pages.

## Sources of truth (in this order)
1. `DESIGN.md` (repo root). If it disagrees with anything else, DESIGN.md wins.
2. The approved Figma mockups, file "Hiraya — Mystical Escape Theme": https://www.figma.com/design/rdM885pLqrH995q4N2ArD2
   - Page "Flight listings" (node 8:3): Desktop Dark `18:2`, Desktop Light `18:169`, Mobile Dark `18:332`, Mobile Light `18:474`. Spec note on that page.
   - Page "Components": Nav `16:30`, Footer / Subpage `16:47`, Destination card `16:292`.
   - PNG exports (if Figma MCP is unavailable): `~/aloop-packages/hiraya/HIRAYA-1/mockups/flight-listings-{desktop,mobile}-{dark,light}.png`
3. Existing code to reuse: `theme.css` (tokens for both modes, nav, buttons, fields, cards, footer) and `home.css` / `index.html` (the finished home page: how the nav, logo slab, hollow headline and footer are built).

## What to build
- Restyle `flightListings.html` to the mockup, dark and light. Light mode follows `prefers-color-scheme` (same as the home page; no toggle).
- Use only `theme.css` variables. Put shared subpage pieces (dusk header band with hollow stretched headline, subpage footer, nav active state) in a shared file that groups 2-4 will reuse (e.g. `subpage.css`), and page-specific rules in `flightListings.css`. Remove old rules that nothing uses any more.
- Header: dusk band, hollow stretched serif headline (same technique as the home h1), headline starts 40px below the logo slab, then the subheading.
- Cards: one per row; desktop photo left, phones photo on top. Route line "MANILA ─── <DEST>", duration `1H 20M`, "From PHP 2,500". Hover/focus: lighter fill plus a 2px teal left edge. Links teal only.
- Nav: the current page's link is active ("Flights" here).
- No magenta where there is no primary action.
- Keep the site's placeholder data and the six destination links as they are. Use JPEG/WebP files already in `images/`; don't add new images.

## Kenneth's review rules (from the home page rounds)
- Never widen a container to fit content. Make the text adjust instead (container query units / clamp), as in PR #11.
- Cards in the same row share the tallest card's height (stretch; never a fixed height).
- Measure alignment, overlap and horizontal overflow at every width checked; nothing touches by accident, every element keeps its margin.

## Checks before handing over
- Screenshots at 1440, 820 and 390 wide, dark and light (Playwright or Chromium headless). Compare against the mockup PNGs.
- Measure: no horizontal overflow (`scrollWidth <= innerWidth`), cards aligned, headline clear of logo slab and subheading at each width.
- All links on the page still work; keyboard focus is visible.
- `index.html` unchanged and still renders the same.

## Git
- No AGENTS.md in this repo. Branch `style/flight-listings-mystical-escape` from current `main`, open a PR, and **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title (checked by the pr-title workflow), e.g. `feat: Mystical Escape theme for Flight listings (dark and light)`. Commits conventional too.
- Copy this spec into the branch as `docs/design/redesign/01-flight-listings.md`.
- Don't touch release PR #9 or `.github/workflows/`.

## Hand back
Request review with reviewer `cloud`. Summary: PR URL, head SHA, files changed, screenshot paths (in `~/aloop-packages/hiraya/HIRAYA-1/shots/`), overflow measurements, and anything you could not match from the mockup.
