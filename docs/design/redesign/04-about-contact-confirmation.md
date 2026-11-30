# HIRAYA-4 - About, Contact and Confirmation restyle (Mystical Escape)

Repo: kennmasing-zuitt/airline-booking-system (`~/projects/airline-booking-system`). Static site (HTML + CSS + Bootstrap) on GitHub Pages: https://kennmasing-zuitt.github.io/airline-booking-system/

PR 4 of 4, the last group. Done so far: home (#8, #10, #11), Flight listings (#12), destination pages (#13), booking pages (#14, 99e129e). Read #12-#14 first and reuse what they built: `subpage.css` (dusk header, hollow headline, subpage footer, nav active state, shared field and button rules). Move anything two groups need into `subpage.css` instead of copying it.

Scope: `about.html`, `contact.html`, `confirmation.html` (+ `about.css`, `contact.css`, `common.css`, the `@import`s in `index.css`). Do not touch pages already done.

## Sources of truth (in this order)
1. `DESIGN.md` (repo root). If anything disagrees, DESIGN.md wins. Kenneth: "Follow DESIGN.md directive."
2. Approved Figma mockups, file https://www.figma.com/design/rdM885pLqrH995q4N2ArD2, page "About, Contact, Confirmation":
   - About: Desktop Dark `34:3`, Desktop Light `34:80`, Mobile Dark `34:153`, Mobile Light `34:217`
   - Contact: Desktop Dark `34:281`, Desktop Light `34:399`, Mobile Dark `34:517`, Mobile Light `34:626`
   - Confirmation: Desktop Dark `34:735`, Desktop Light `34:783`, Mobile Dark `34:831`, Mobile Light `34:870`
   - Components: Info card `33:19` (Style=Value for About, Style=Contact for Contact), Social icons `33:21`-`33:30`, Map embed `33:34`, Field `29:36`, Button `24:10`, Nav `16:30`, Footer / Subpage `16:47`.
   - PNG exports: `~/aloop-packages/hiraya/HIRAYA-4/mockups/` (`<page>-{desktop,mobile}-{dark,light}.png`, `info-card.png`).

## About
- Header: hollow "Enter the World of Hiraya", subheading "Explore our origins." Nav: "About" active.
- Our story: photo (`images/our-story.webp`) left, text right on desktop; photo on top on phones. Keep all four paragraphs; end with "Some journeys are meant to be discovered." in the serif headline style.
- Divider, then Mission and Vision side by side (stacked on phones), then divider.
- "Our core values": three Info cards (Value style): photo, tagline (label style), title (serif), text. Cards share the tallest card's height.
- No magenta on this page (no primary action).

## Contact
- Header: hollow "Send a Whisper Across the Horizon", subheading "Hiraya is listening." Nav: "Contact" active.
- Three Info cards (Contact style): Office address, Contact numbers, Email, each with its photo. Numbers and email addresses in DM Mono. Cards share the tallest card's height (Kenneth's rule; the address card is the tallest).
- "Message us" form (left) and "Visit us" (right, the existing Google Maps iframe in a 1px concrete border, square corners; keep its `title`). Phones: form, then map.
  - Fields as in #14 (labels Jura, values DM Mono, "Optional" only on Message, which has no `required`; focus underline; `:user-invalid` error message).
  - Placeholders: Name "Your name" (was "Your Name"), Message "How can we help?" (new). Keep the others.
  - Submit: the page's only magenta action, full width, "Send message" (was "Send"; Kenneth approved).
- Divider, then "Subscribe to our special offers" (copy, email field, "Subscribe" as the teal outline secondary button, privacy note) and "Connect with us" with the white SVG social icons from `images/social-*.svg` (dark in light mode, as in the home footer). Give the subscribe email its own visible label linked with `for`/`id` (add an id such as `subscribeEmail`; keep `name="email"`).

## Confirmation (boarding pass)
- Header: hollow "Thank You", subheading "We received your details." Nav: no active link.
- The pass: stub on the left ("Status" label, "RECEIVED" in DM Mono, three small tie holes), a 2px teal tear line, body on the right with the existing note "This is a demo site, so no booking, message or subscription was actually sent." and one magenta "Back to home" link to `./index.html`. Phones: stub on top, horizontal tear line, body below.

## For all three
- Keep every form `action`, `id`, `name`, `type` and `required`; both forms must still submit to `confirmation.html`. Keep all copy, links, images and the map.
- Link `theme.css` and `subpage.css` directly in each page.
- After this PR no page should need `about.css`, `contact.css` or `common.css` in their old form. Remove rules (and files, and their `index.css` imports) that nothing renders any more, and prove it with the selector audit you used in #12/#13. `index.html` must still render pixel-identical to main.

## Kenneth's review rules
- Never widen a container to fit content; make text adjust (container query units / clamp).
- Sibling cards share the tallest one's height (stretch, never a fixed height).
- No magenta where there is no primary action.
- Measure alignment, overlap and horizontal overflow at every width; nothing touches by accident.

## Checks before handing over
- All three pages: screenshots at 1440, 820 and 390, dark and light (`~/aloop-packages/hiraya/HIRAYA-4/shots/`), compared against the mockup PNGs. Plus contact focus and error states in both modes.
- No horizontal overflow at 320-1920; headlines clear of the logo slab and subheading ("Send a Whisper Across the Horizon" is the longest headline on the site).
- Contact form and subscribe form: a valid submit reaches `confirmation.html`, an empty required field blocks it. Labels linked, keyboard order top to bottom, focus visible.
- `index.html`, `flightListings.html`, the six destination pages and the six booking pages render exactly as on main.

## Git
- No AGENTS.md: branch `style/about-contact-confirmation-mystical-escape` from current `main` (99e129e or later), open a PR, **do not merge**: Kenneth merges in the GitHub UI.
- Conventional PR title, e.g. `feat: Mystical Escape theme for About, Contact and Confirmation (dark and light)`. Commits conventional.
- Copy this spec into the branch as `docs/design/redesign/04-about-contact-confirmation.md`.
- Don't touch release PR #9 or `.github/workflows/`.
- Write your delivery estimate as epoch seconds to `~/aloop-packages/hiraya/HIRAYA-4/hiraya-4.eta` when you start, and update it if it changes.

## Hand back
Do NOT call request_review (it starts an automatic board review; Kenneth wants Staff to review in Slack). Post your summary as a card comment, then call `kanban_block` with kind `needs_input` and reason `Ready for Staff review: PR #<n> @ <short sha>`. Summary: PR URL, head SHA, files changed and removed, screenshot folder, overflow measurements, form submit results, the selector audit for removed CSS, deviations from the mockup.
