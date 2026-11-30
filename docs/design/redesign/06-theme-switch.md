# HIRAYA-6 - Theme switch (System / Light / Dark) and nav underline fix

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site on GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

All 20 pages are on the Mystical Escape theme. Light mode today follows only the device (`prefers-color-scheme`, 6 blocks in `theme.css`, 1 in `confirmation.css`). Kenneth now wants a visible switch, and it ships before release 1.1.0. Start from `main` after HIRAYA-5 (PR from `fix/footer-slab-and-cleanup`) is merged; reuse its versioned stylesheet links.

## Sources of truth (in this order)
1. `DESIGN.md`. Update its light-mode section in this PR (it currently says system setting, no toggle).
2. Figma file https://www.figma.com/design/rdM885pLqrH995q4N2ArD2
   - Page "Theme switch": review frames `40:652` (dark) and `40:766` (light) with the spec note.
   - Components: Theme switch `40:144` (Value=System/Light/Dark), Nav `16:30` (Desktop `16:9`, Mobile `16:22`, both now contain the switch), Nav link `16:8` (Active state: underline under the text only).
   - Every subpage screen shows the switch through the Nav instance.
   - PNG exports: `~/aloop-packages/hiraya/HIRAYA-6/mockups/` (switch, states, nav link states, About in 4 variants, and `kenneth-underline-issue.png`).

## 1. Theme switch (all 20 pages)
- Three options in one radio group named "Colour mode": System (default, follows the device), Light, Dark. Accessible names "Use device setting", "Light mode", "Dark mode"; arrow keys move; `aria-checked` on the selected one; teal focus ring.
- Look: three 32x32 icon buttons (screen / sun / moon, inline SVG, `currentColor`) in one 1px Concrete frame, square corners. Selected: Surface fill, teal icon, 2px teal bottom line. Never magenta.
- Placement: desktop after the last nav link, a 1px Concrete divider, then the switch, right edge on the grid line; vertically centred on the links. Phones/tablets (collapsed menu): in the top bar, 8px left of the menu button, visible without opening the menu, clear of the logo slab.
- Behaviour: Light/Dark is saved in `localStorage` and applied as `data-theme="light|dark"` on `<html>`; System removes both. Apply it from a tiny inline script in `<head>` before the stylesheets render, so there is no flash of the wrong mode. Also set `color-scheme` so form controls and scrollbars match.
- CSS: the light tokens must apply when `data-theme="light"`, OR when no `data-theme` is set and the device prefers light. Dark tokens when `data-theme="dark"` even on a light device. Do this without duplicating every block by hand if you can (e.g. move each light block's rules into one selector list that covers both cases); include the `confirmation.css` block and the social-icon invert. One shared script file is fine for the click handling (`theme-switch.js`, versioned like the CSS); the first-paint part stays inline.
- Without JavaScript the site must still follow the device as today, and the switch must not show a broken state (hide it or render it disabled).

## 2. Active nav link underline (Kenneth's review, all screens)
- Today the active link's teal line is `box-shadow: inset 0 -2px 0` on the whole `.nav-link` box (`theme.css` `#navbar .nav-link.active`). In the collapsed phone/tablet menu the link box is full width, so the line runs from the left edge, behind the logo slab, to the right edge (see `kenneth-underline-issue.png`). On desktop it also spans the link's side padding.
- It must underline the link text only, on every width: line width = the word's width (exclude the trailing letter-spacing after the last letter), 2px teal, same gap below the text as now. The same applies to the hover/focus styling if it draws a line.
- All four links sit on one baseline (the active link must not be taller than the others).

## Rules
- Follow DESIGN.md. Never widen containers. No magenta added. Everything not listed above renders pixel-identical to main in System mode on a dark device and on a light device.

## Checks before handing over (`~/aloop-packages/hiraya/HIRAYA-6/shots/`)
- Every page at 1440, 820 and 390: System on a dark device, System on a light device, forced Light on a dark device, forced Dark on a light device. Forced modes must match the matching System screenshots pixel for pixel.
- No flash: load each mode with the CPU throttled and capture the first frame; it must already be in the chosen mode.
- Choice persists across pages and reloads; System clears it.
- Keyboard: Tab reaches the switch, arrows change it, focus visible; screen-reader names as above (read the accessibility tree).
- Underline: at 390 (menu open), 820 (menu open) and 1440, measure the active underline's left/right against the text's left/right; difference <= 1px. Links on one baseline.
- JavaScript disabled: pages follow the device, no broken switch.

## Git
- No AGENTS.md: branch `feat/theme-switch` from current `main` (after the HIRAYA-5 merge), open a PR, **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title, e.g. `feat: theme switch (System / Light / Dark) and text-only nav underline`. Commits conventional.
- Copy this spec into the branch as `docs/design/redesign/06-theme-switch.md`.
- Don't touch release PR #9 or `.github/workflows/`.
- Write your delivery estimate as epoch seconds to `~/aloop-packages/hiraya/HIRAYA-6/hiraya-6.eta` when you start, and update it if it changes.

## Hand back
Do NOT call request_review. Post your summary as a card comment, then call `kanban_block` with kind `needs_input` and reason `Ready for Staff review: PR #<n> @ <short sha>`. Summary: PR URL, head SHA, files changed, the mode matrix results, flash test, underline measurements, keyboard/accessibility results, deviations from the mockup.
