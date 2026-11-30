# HIRAYA-3 - Booking pages restyle (Mystical Escape)

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site (HTML + CSS + Bootstrap) on GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

PR 3 of 4. Done so far: home (#8, #10, #11), Flight listings (#12, c7ca84f), destination pages (#13, 3d170e5). Read #12 and #13 first and reuse what they built: `subpage.css` (dusk header, hollow headline, subpage footer, nav active state) and the booking-summary rules in `flightDetails.css` (`.booking-summary`, `.booking-summary-rows`). Move rules both groups need into `subpage.css` instead of copying them.

Scope: the six booking pages only: `bookingSamar.html`, `bookingAntique.html`, `bookingBatanes.html`, `bookingBenguet.html`, `bookingQuezon.html`, `bookingSiquijor.html` (+ `booking.css`). They are one template; only the destination name, image and summary values differ. Do not touch about, contact, confirmation or the pages already done.

## Sources of truth (in this order)
1. `DESIGN.md` (repo root). If anything disagrees, DESIGN.md wins. Kenneth: "Follow DESIGN.md directive."
2. Approved Figma mockups, file https://www.figma.com/design/rdM885pLqrH995q4N2ArD2
   - Page "Booking pages": Desktop Dark `29:99`, Desktop Light `29:209`, Mobile Dark `29:319`, Mobile Light `29:420` (Samar is the template). Spec note on that page.
   - Page "Components": Field `29:36` (Input Default / Focus / Error, Textarea), Step indicator `29:68` (use Active=Details), Booking summary `24:54` (use Context=Booking), Button `24:10`, Nav `16:30`, Footer / Subpage `16:47`.
   - PNG exports: `~/aloop-packages/hiraya/HIRAYA-3/mockups/` (`booking-{desktop,mobile}-{dark,light}.png`, `field-states.png`, `step-indicator.png`).
3. Existing code: `theme.css` (field tokens), `subpage.css`, `flightDetails.css`.

## What to build
- Header: dusk band, hollow stretched headline "It All Begins With You", subheading "Start your Hiraya journey." Headline starts 40px below the logo slab and scales like #12/#13 (it is longer than the destination names: no overflow at 320).
- Content, desktop: passenger form (flex) | 48px | Booking summary 312px. Phones: summary FIRST, then the form (matches the current `order-1` / `order-2`).
- Step indicator above the form: `01 Flight` / `02 Details` / `03 Confirmed`, "Details" active (magenta number and label, 2px underline), "Flight" done (teal number). Mark it up as an ordered list with `aria-current="step"` on the active one. Not links.
- Form "Passenger information", single column, fields in this order: Last name, First name, Middle name, Date of birth, Email address, Contact number, Special request (textarea).
  - Labels in Jura (label style), values in DM Mono, placeholder in text-muted.
  - "Optional" on the right of the label only for the fields without `required` (Middle name, Special request).
  - Focus: 2px primary-signal underline plus soft bloom. Error state (`:user-invalid`, so it only shows after the user touches the field): ember underline, icon and a short message under the field, e.g. "Enter a valid email address, e.g. name@example.com". No JavaScript needed.
  - Placeholders added by the mockup: date shows the browser's own date control (keep `type="date"`; no fake placeholder), Special request "Anything we should prepare for you?". Keep every existing placeholder.
- Submit: the page's only magenta action, full width, label "Confirm booking" (was "Send"; Kenneth approved). Keep `type="submit"` and `action="./confirmation.html"`.
- Booking summary (Booking context): destination photo, Flight / Route / Departure date / Duration, then the fare `PHP 2,500` "Starting fare per passenger" at the end. No button in the summary.
- Times and dates in the DM Mono data style per DESIGN.md (`30 SEP 2026`, `1H 20M`), same as #13.
- Nav: "Flights" active. Link `theme.css` and `subpage.css` directly in each page.
- Keep every `id`, `name`, `type`, `required` and `for` attribute exactly: the form must still submit to `confirmation.html`.
- Keep placeholder data, per-destination values and images; use existing files in `images/`.

## Kenneth's review rules
- Never widen a container to fit content; make text adjust (container query units / clamp).
- Sibling cards share the tallest one's height (stretch, never a fixed height).
- No magenta where there is no primary action.
- Measure alignment, overlap and horizontal overflow at every width; nothing touches by accident.

## Checks before handing over
- All six pages: screenshots at 1440, 820 and 390, dark and light (save to `~/aloop-packages/hiraya/HIRAYA-3/shots/`). Compare Samar against the mockup PNGs. Also a focus screenshot and an error screenshot (bad email after typing) in both modes.
- No horizontal overflow at 320-1920; headline clear of the logo slab and subheading.
- Submit with valid data reaches `confirmation.html`; submit with a required field empty is blocked by the browser.
- Labels are linked to inputs (`for`/`id`), keyboard order runs top to bottom, focus is visible.
- `index.html`, `flightListings.html` and the six destination pages render exactly as on main.

## Git
- No AGENTS.md: branch `style/booking-pages-mystical-escape` from current `main` (3d170e5 or later), open a PR, **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title, e.g. `feat: Mystical Escape theme for booking pages (dark and light)`. Commits conventional.
- Copy this spec into the branch as `docs/design/redesign/03-booking-pages.md`.
- Don't touch release PR #9 or `.github/workflows/`.
- Write your delivery estimate as epoch seconds to `~/aloop-packages/hiraya/HIRAYA-3/hiraya-3.eta` when you start, and update it if it changes (Cloud's heartbeat reads it).

## Hand back
Do NOT call request_review (it starts an automatic board review; Kenneth wants Staff to review in Slack). Instead call `kanban_block` with kind `needs_input` and reason `Ready for Staff review: PR #<n> @ <short sha>`, after posting your summary as a card comment. Summary: PR URL, head SHA, files changed, screenshot folder, overflow measurements, form submit results, deviations from the mockup.
