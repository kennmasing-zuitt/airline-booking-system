---
version: alpha
name: Hiraya
description: Airline booking in the "Mystical Escape" language. Still concrete calm, one burst of neon light, and the trip as a threshold.
colors:
  primary: "#FF2BD6"
  primary-signal: "#FF7AE6"
  on-primary: "#04141A"
  secondary: "#00F5D4"
  on-secondary: "#04141A"
  background: "#04141A"
  surface: "#0A1E26"
  surface-raised: "#122A34"
  concrete: "#2A2D33"
  concrete-light: "#8E8C9C"
  dusk-indigo: "#140E3A"
  dusk-violet: "#3E1A5C"
  text: "#C4ECE8"
  text-strong: "#FFFFFF"
  text-muted: "#8AA7B0"
  error: "#FF7A5C"
typography:
  display:
    fontFamily: Gloock
    fontSize: 9rem
    fontWeight: 400
    lineHeight: 0.85
    letterSpacing: "0.02em"
  headline:
    fontFamily: Gloock
    fontSize: 2.5rem
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: "0.01em"
  title:
    fontFamily: Instrument Sans
    fontSize: 1.25rem
    fontWeight: 600
    lineHeight: 1.3
  body-md:
    fontFamily: Instrument Sans
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.55
  body-sm:
    fontFamily: Instrument Sans
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: Jura
    fontSize: 0.75rem
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "0.32em"
  data-lg:
    fontFamily: DM Mono
    fontSize: 2rem
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "0.04em"
  data-md:
    fontFamily: DM Mono
    fontSize: 0.9375rem
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: "0.06em"
rounded:
  none: 0px
  sm: 2px
  full: 9999px
spacing:
  hairline: 1px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  xxl: 64px
  gutter: 24px
  margin-desktop: 80px
  margin-mobile: 20px
components:
  page:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
  hero-search:
    backgroundColor: "{colors.dusk-indigo}"
    textColor: "{colors.text-strong}"
    typography: "{typography.display}"
    padding: 64px
  hero-search-band:
    backgroundColor: "{colors.dusk-violet}"
    textColor: "{colors.text}"
    typography: "{typography.label}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: 16px 32px
    height: 56px
  button-primary-hover:
    backgroundColor: "{colors.primary-signal}"
    textColor: "{colors.on-primary}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: 16px 28px
    height: 56px
  link:
    backgroundColor: "{colors.background}"
    textColor: "{colors.secondary}"
    typography: "{typography.body-md}"
  field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-strong}"
    typography: "{typography.data-md}"
    rounded: "{rounded.none}"
    padding: 16px
    height: 56px
  field-label:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
  field-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.body-sm}"
  flight-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.data-lg}"
    rounded: "{rounded.none}"
    padding: 24px
  flight-card-selected:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.primary-signal}"
  fare-price:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-strong}"
    typography: "{typography.data-lg}"
  route-line:
    backgroundColor: "{colors.background}"
    textColor: "{colors.secondary}"
    typography: "{typography.label}"
  seat-available:
    backgroundColor: "{colors.concrete}"
    textColor: "{colors.text}"
    typography: "{typography.data-md}"
    rounded: "{rounded.sm}"
    size: 40px
  seat-selected:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.data-md}"
    rounded: "{rounded.sm}"
    size: 40px
  seat-taken:
    backgroundColor: "{colors.background}"
    textColor: "{colors.concrete-light}"
    rounded: "{rounded.sm}"
    size: 40px
  step-indicator:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
  step-indicator-active:
    backgroundColor: "{colors.background}"
    textColor: "{colors.primary}"
  nav-link:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.label}"
    padding: 8px
  nav-link-active:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-strong}"
  theme-switch:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-muted}"
    rounded: "{rounded.none}"
    size: 32px
  theme-switch-selected:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
  section-title:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-strong}"
    typography: "{typography.headline}"
  card-title:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-strong}"
    typography: "{typography.title}"
  boarding-pass:
    backgroundColor: "{colors.concrete}"
    textColor: "{colors.text-strong}"
    typography: "{typography.data-md}"
    rounded: "{rounded.none}"
    padding: 40px
  booking-ref:
    backgroundColor: "{colors.concrete}"
    textColor: "{colors.primary-signal}"
    typography: "{typography.data-lg}"
  alert-error:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.error}"
    typography: "{typography.body-sm}"
    padding: 16px
  caption:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-muted}"
    typography: "{typography.body-sm}"
---

## Overview

Hiraya is the airline booking site, restyled with the *Mystical Escape* canvas. The product treats a trip as a threshold. You start in a calm, near-black world of concrete planes, and the one thing that glows is the way through: the next action, the chosen flight, the seat that is yours.

Three ideas from the canvas carry over into the product:

- **Light sets the hierarchy, not labels.** Brightness ranks things: magenta is the hottest, teal is next, pale text is the base, and concrete grey recedes.
- **Asymmetric but fixed in place.** A strict grid with hard left edges. Heavy masses (results, seat map) sit on one side, and open space sits on the other.
- **Loud but minimal type.** One huge hollow serif headline per screen. Everything else is short tracked labels and monospace data, never paragraphs.

The product does need things the poster didn't: readable body text, form errors, and dense data. The extensions below cover them without breaking the mood.

## Colors

The palette is the canvas palette, with roles assigned.

- **Primary, Neon Magenta (#FF2BD6):** the hottest light. Used only for the **one primary action per screen** ("Search flights", "Continue", "Pay") and the active step. Text on magenta is always **ink (#04141A)**, at 5.86:1. White on magenta is only 3.2:1, so it is not allowed.
- **Primary Signal (#FF7AE6):** a lighter magenta for magenta *text* and focus rings on dark surfaces: hover state, selected flight time, booking reference. 8.19:1 on the background.
- **Secondary, Neon Teal (#00F5D4):** the radial lines. Used for routes, links, the selected seat, and other "you are here" markers. 13.4:1 on the background, and ink text on teal is 13.4:1.
- **Background, Ocean (#04141A):** the calm near-black water. The default page.
- **Surface (#0A1E26) / Surface Raised (#122A34):** fields, cards, and the selected card. They separate by tone, not shadow.
- **Concrete (#2A2D33) / Concrete Light (#8E8C9C):** the Ando wall. Concrete is the material for physical things: seats and the boarding pass. Concrete Light marks unavailable items (taken seats, sold-out fares) at 4.54–5.7:1.
- **Dusk Indigo (#140E3A) / Dusk Violet (#3E1A5C):** the sky. Used only in the search hero, as a vertical indigo-to-violet gradient. Never behind small text.
- **Text (#C4ECE8), Text Strong (#FFFFFF), Text Muted (#8AA7B0):** pale teal-white body text; white for prices, times and headings; muted for labels and help text (5.86:1 on surface-raised, the darkest pairing used).
- **Error (#FF7A5C):** the **one deliberate addition** to the canvas palette. Magenta is the action colour, so an error can't also be magenta. A warm ember reads as a warning without competing with the primary action. It is 5.82:1 on surface-raised and is always paired with an icon and words.

Every text pairing in the components is at least WCAG AA (4.5:1).

### Light mode ("Daylight Concrete")

The front matter holds the Dark values, which are the default. Light mode uses the same token names with daylight values. Which mode shows is the visitor's choice in the colour-mode switch (see Components): **System** (the default) follows the device setting (`prefers-color-scheme`), **Light** and **Dark** override it. Ando concrete at noon: the neons are deepened so they work as fills with white text and as text on light grey. Every component text pair is still at least 4.5:1; the lowest is 4.83:1 (primary on background).

- **primary** #BE1194 · **primary-signal** #A30F7E · **on-primary** #FFFFFF (5.68:1 on primary)
- **secondary** #00756A · **on-secondary** #FFFFFF (5.6:1)
- **background** #ECEDEA · **surface** #F6F7F4 · **surface-raised** #FFFFFF
- **concrete** #D3D1CB · **concrete-light** #63616B
- **dusk-indigo** #DED6F3 · **dusk-violet** #CBB8EA (a lavender dawn in the hero)
- **text** #1F3036 · **text-strong** #04141A · **text-muted** #53646A
- **error** #AE3519

The logo slab stays dark in both modes on purpose, because the logo art is white. The header slab hangs from the top edge with its teal line at the bottom; the footer slab stands on the bottom edge with its teal line on top. The social icons are white files; in Light mode they are inverted to ink.

In code the tokens live in `theme.css` as `--color-*` custom properties, with the site's older variable names pointed at them. Dark is in `:root`. Light is one set of values written for two selectors: `:root[data-theme="light"]` (the visitor chose Light) and `:root:not([data-theme])` inside `@media (prefers-color-scheme: light)` (System on a light device); `data-theme="dark"` keeps Dark on a light device. Each block also sets `color-scheme`, so form controls and scrollbars match. Rules that differ by mode but aren't colours (icon inversion, the select arrow, the toggler border, labels on concrete) read tokens too (`--icon-filter`, `--select-arrow`, `--nav-toggler-border`, `--label-on-concrete`), so page CSS never needs a mode block of its own.

The choice is saved in `localStorage` (`hiraya-theme`: `light` or `dark`; System removes it) and set as `data-theme` on `<html>` by a small inline script at the top of each page's `<head>`, before any stylesheet, so a page never flashes the wrong mode. `theme-switch.js` handles the switch itself. Without JavaScript the site follows the device, as before, and the switch is hidden. Figma file: "Hiraya — Mystical Escape Theme" (variables in a `Color` collection with Dark and Light modes).

## Typography

- **Gloock, display and headline:** the stretched serif. The hero `h1` is set in `display` as a **hollow outline** (`color: transparent; -webkit-text-stroke: 1.5px` in Text Strong), stretched vertically with `transform: scaleY(1.45)` from the top-left origin. A transform doesn't change layout, so reserve the extra height with a bottom margin (about 1.2em plus 16px for two lines, 1.6em plus 16px for three on phones, so stretched descenders clear the next line). Size on the home page: `clamp(3.5rem, 1.5rem + 6.5vw, 9rem)`. Keep it at 48px or larger so the 1.5px stroke stays readable, and give browsers without `text-stroke` solid text (`@supports not`). Use it once per screen.
- **Instrument Sans, title and body:** the readable face the poster never needed. Body text stays to one or two sentences: fare rules and baggage notes.
- **Jura, label:** uppercase with wide tracking (0.32em). For field labels, step names, button text and section markers: FROM, TO, DEPART, PASSENGERS, CONTINUE.
- **DM Mono, data-lg and data-md:** everything a traveller compares: flight numbers (LG 0412), times (06:40), airport codes (MNL / TAC), prices, seat numbers (14A), booking references. Use `font-variant-numeric: tabular-nums` so columns line up.

## Layout

- **Grid:** 12 narrow columns, 24px gutters, 80px outer margin on desktop. On mobile: 4 columns, 20px margins. All content sits on the hard left column edge, and nothing is centred except short rows of equal items (e.g. the "Why Journey With Hiraya?" heading and its three photos).
- **Spacing:** 8px base scale (`xs` 4 to `xxl` 64).
- **Opposing weights:** each screen pairs a dense mass with an open contour. Results go on columns 1–7 and the trip summary or open space on 9–12; the seat map on 1–6 and seat details with the price on 8–12. Never mirror.

Key screens:

1. **Search (hero):** dusk gradient band with the hollow, stretched headline on the hard left edge and open sky on the right. The search form runs along one hard-left row: FROM / TO / DATES / PASSENGERS fields, then the single magenta "Search flights" button.
2. **Results:** a stack of `flight-card`s, each showing time to time in `data-lg`, airport codes, duration, stops, and the fare on the right. The `route-line` is a thin teal line between the codes, with tick marks for stops. The selected card gets `surface-raised`, a 2px teal left edge and Primary Signal times.
3. **Seat map:** a fuselage outline in concrete hairlines. Seats are `seat-available` (concrete), `seat-selected` (teal fill, ink number) or `seat-taken` (background with a Concrete Light outline and diagonal line). The legend is text, never colour alone.
4. **Passenger details:** single-column fields on the left half and a trip summary on the right. Errors appear under the field with an icon and ember text.
5. **Payment:** the same layout. The price total is in `data-lg` white, with one magenta "Pay" button.
6. **Confirmation / boarding pass:** a concrete `boarding-pass` slab with a vertical teal "slit" separator (the canvas wall slit) between stub and body. The booking reference is in Primary Signal `data-lg`, alongside a QR code and a short "Have a safe passage" line.

## Elevation & Depth

There are no drop shadows. Depth is **light, not lift**:

- Layers separate by tone: background, then surface, then surface-raised.
- Emphasis is **glow**: the primary button gets a 24px outer bloom in Primary (`box-shadow: 0 0 24px`), at full strength in Dark, as the Figma Button, and at 70% in Light, where it is softer but still the strongest light on the page. The selected seat gets the same bloom at 35% of its own colour, and a teal 2px focus ring gets a 12px bloom. Use at most two glowing elements in a viewport.
- Glow is static everywhere.

## Shapes

- Hard edges by default (`rounded.none`): poured concrete planes, sharp cards and buttons.
- `rounded.sm` (2px) only for seats, so the seat map reads as physical objects.
- `rounded.full` only for round photos and progress dots.
- Dividers are 1px hairlines in Concrete. Tie-hole dots (4px circles in Concrete at panel corners) can decorate the boarding pass. Nothing else is decorative.

## Components

- **`button-primary`:** magenta fill, ink Jura label, square corners, 56px tall. One per screen. Hover switches to Primary Signal. Disabled turns to surface with Text Muted (never a dim magenta).
- **`button-secondary`:** surface fill with a teal label and a 1px teal border. Used for "Back", "Change search" and "Add bag".
- **`field` / `field-label` / `field-error`:** surface box with a muted Jura label above and a white DM Mono value. Focus draws a 2px Primary Signal underline plus bloom. Errors use ember text and an icon below.
- **`flight-card` / `flight-card-selected`:** tonal cards in the hard-left stack. The selected state uses Primary Signal times and a teal left edge. It does not use a magenta fill, because the magenta fill is reserved for the action.
- **`fare-price`:** white DM Mono. The currency code sits in a smaller Jura `label` before it (PHP 4,820).
- **`route-line`:** a teal hairline with Jura labels for stops (1 STOP / CEB).
- **`seat-available` / `seat-selected` / `seat-taken`:** 40px square seats, with the seat number inside in DM Mono.
- **`step-indicator` / `step-indicator-active`:** SEARCH / FLIGHT / SEAT / DETAILS / PAY as tracked Jura labels. The active step is magenta with a 2px underline.
- **`section-title`, `card-title`, `caption`:** Gloock headline for section heads, Instrument Sans title inside cards, muted body-sm for help text.
- **`boarding-pass` / `booking-ref`:** a concrete slab with the reference in Primary Signal, split by the teal slit.
- **`alert-error`:** a surface-raised bar with ember text and an icon. Used for payment declines and sold-out fares.
- **`nav-link` / `nav-link-active`:** tracked Jura labels in the top bar. The active link is Text Strong with a 2px teal line 8px under the word. The line spans the word only, from the first letter to the last (not the link's padding, not the trailing letter-spacing, not the full-width row of the phone menu).
- **`theme-switch`:** the colour-mode switch, a radio group "Colour mode" of three 32px icon buttons (screen, sun, moon: "Use device setting", "Light mode", "Dark mode") in one 1px Concrete frame with square corners. Icons are Text Muted; the selected one gets a Surface fill, a teal icon and a 2px teal bottom line, the same language as the active nav link. Never magenta, because changing the mode is not a primary action; its focus ring is teal too. Arrow keys move the choice. On desktop it sits after the last nav link behind a 1px Concrete divider, right edge on the grid line; on phones and tablets it sits in the top bar, 8px left of the menu button, so it is reachable without opening the menu.
- **`hero-search` / `hero-search-band`:** the dusk gradient (Dusk Indigo to Dusk Violet) with the hollow, stretched headline. Every subpage header uses the same smooth gradient. Behind the headline sits a faint Baybayin wave (Text Strong at 20% opacity, 11% on phones; `alon.css`) that drifts slowly (24 by 12px over 40s, back and forth) and stays still when the device asks for reduced motion.

## Do's and Don'ts

**Do**
- Keep one magenta action per screen. Light is the hierarchy.
- Set every time, price, code and seat number in DM Mono with tabular figures.
- Align to the hard left column edge and balance with an open area on the opposite side.
- Pair every state (error, taken, selected) with text or an icon, never colour alone.
- Follow the visitor's colour-mode choice, and the device (`prefers-color-scheme`) when it is System; never hard-code a hex in page CSS, use the `--color-*` tokens.

**Don't**
- Don't put white text on magenta (3.2:1). Use ink.
- Don't use magenta for errors or for decoration.
- Don't use the hollow headline more than once per screen, or below 48px.
- Don't add shadows, gradients outside the hero, or rounded cards.
- Don't centre forms or mirror layouts.
- Don't let any element touch the viewport edge. Margins are fixed.
