# HIRAYA-7 - Home page tablet fixes and primary button glow

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site on GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

Kenneth's go (Slack): "go: HIRAYA-6 for the home 820 fixes + button glow". That card number was already taken by the theme switch (t_b6595577), so this is HIRAYA-7. It starts after HIRAYA-6 is merged; start from the `main` of that moment (it will include the theme switch and maybe the 1.1.0 release commit).

Found by Staff review after #16, both already on main (screenshots of the live home page at 820 light: `~/aloop-packages/hiraya/HIRAYA-7/shots-before/h820l-0*.png`):

## 1. Home page at tablet width (around 820), light and dark
- Footer newsletter: the "SUBSCRIBE" label runs out of its button (the button sits next to the email field and is too narrow for the label). Fix it so the label always fits: the text adjusts, or the button moves under the field at this width. Never widen the page container.
- Footer link columns: the "Where we fly" and "Experience" column headings run together (the columns are too narrow for the headings at this width). Give them a clear gap, e.g. let the headings wrap or reflow the columns; keep the desktop and phone layouts as they are.
- Sweep the whole home page from 768 to 1199 wide in steps of 32 px, both modes, for any other text that overflows or touches its neighbour, and fix what you find in the same way.

## 2. Primary button glow (all pages)
- Today: `theme.css` `.btn.flight-search-submit-btn` has `box-shadow: 0 0 24px -6px color-mix(in srgb, var(--color-primary) var(--glow), transparent)` with `--glow` 55% (dark) / 35% (light). On the booking pages, Contact and Confirmation it reads fainter than the mockup.
- Figma: component Button `24:10`, Kind=Primary: drop shadow 0/0, blur 24, spread -6, colour bound to `primary` at full strength. File https://www.figma.com/design/rdM885pLqrH995q4N2ArD2
- Match the mockup in Dark. In Light keep a visible but softer glow (DESIGN.md: hierarchy is set by light), and make sure it stays the one strongest element on each page. Compare against the Figma button screenshot in both modes and post side by sides.

## Rules
- Follow DESIGN.md. Never widen containers to fit content; make the text adjust. Sibling cards keep equal heights. No new magenta.
- Everything outside these two items renders pixel-identical to main (17 pages x 1440/820/390 x dark/light), except pixels covered by the button glow.
- Respect the theme switch from HIRAYA-6: check forced Light and forced Dark as well as System.

## Checks (`~/aloop-packages/hiraya/HIRAYA-7/shots/`)
- Home at 768-1199 (32 px steps) both modes: no text overflowing its box (measure `scrollWidth > clientWidth` on buttons and headings), no headings touching.
- Glow side by sides vs Figma, dark and light, on bookingSamar, contact, confirmation and home.
- Pixel diff of all pages vs main.

## Git
- No AGENTS.md: branch `fix/home-tablet-and-button-glow` from current `main`, open a PR, **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title, e.g. `fix: home page tablet layout and primary button glow`.
- Copy this spec into the branch as `docs/design/redesign/07-home-tablet-and-glow.md`.
- Don't touch `.github/workflows/` or release PRs.
- Write your delivery estimate as epoch seconds to `~/aloop-packages/hiraya/HIRAYA-7/hiraya-7.eta` when you start.

## Hand back
Do NOT call request_review. Post your summary as a card comment, then `kanban_block` with kind `needs_input` and reason `Ready for Staff review: PR #<n> @ <short sha>`.
