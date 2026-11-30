# Hiraya Mystical Escape

A dark, calm concrete theme pierced by one portal of neon magenta and teal light, with a daylight version for bright contexts.

This is the theme-factory summary. `DESIGN.md` in the repo root is the source of truth for the site; if the two disagree, DESIGN.md wins.

## Color Palette

- **Ocean**: `#04141A` - Near-black teal background (dark mode)
- **Neon Magenta**: `#FF2BD6` - The one primary action and the active step
- **Neon Teal**: `#00F5D4` - Routes, links, selected seat, "you are here"
- **Dusk Violet**: `#3E1A5C` - Hero sky only, as a gradient from Dusk Indigo `#140E3A`

## Typography

- **Headers**: Gloock (display word as a hollow outline, stretched tall)
- **Body Text**: Instrument Sans

## Best Used For

Travel and booking products, night-time or premium brands, landing pages and mockups that need one dramatic focal point on a quiet dark field.

## Rules

- **Label font:** Jura Medium, uppercase, tracking 0.32em.
- **Data font:** DM Mono for times, prices, codes, seats and booking references. Use tabular figures.
- **Text on magenta fill:** ink `#04141A` in dark mode (5.86:1). White fails at 3.2:1. Light mode uses white on the deeper magenta.
- **Magenta text on dark:** use Primary Signal `#FF7AE6`, not the neon itself.
- **Error:** ember `#FF7A5C`, the one colour added to the canvas palette. Always shown with an icon and words.
- **Shape:** square corners. 2px corners on seats only. Depth comes from tone and glow, never drop shadows.

## Light mode (Daylight Concrete)

The same tokens with daylight values: Ando concrete at noon. The neons are deepened so they work as text on light grey. Every component text pair is at least 4.5:1.

- **Background**: `#ECEDEA` · **Surface**: `#F6F7F4` · **Surface Raised**: `#FFFFFF`
- **Primary**: `#BE1194` with white text (5.68:1) · **Primary Signal**: `#A30F7E`
- **Secondary**: `#00756A` with white text (5.6:1)
- **Concrete**: `#D3D1CB` · **Concrete Light**: `#63616B`
- **Dusk Indigo / Violet (hero)**: `#DED6F3` / `#CBB8EA`
- **Text**: `#1F3036` · **Text Strong**: `#04141A` · **Text Muted**: `#53646A`
- **Error**: `#AE3519`

DESIGN.md currently describes dark mode only. If light mode is approved, add it to DESIGN.md before it goes into code.
