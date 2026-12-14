# Desk & Co Workspaces — design spec

Comps: `desktop.png` (1440 px wide) and `mobile.png` (390 px wide). Copy for every block is in `COPY.md`. Retype nothing from the image.

## Colours

| Token | Hex | Used for |
|---|---|---|
| `--primary` | `#2D3142` | Buttons, logo mark, featured plan, step rules |
| `--primary-ink` | `#FFFFFF` | Text on primary |
| `--accent` | `#EF8354` | Eyebrow tint, icons, bullets, badge, panel circle |
| `--bg` | `#F6F6F4` | Page background, plan cards |
| `--ink` | `#1A1C24` | Body text, footer background |
| `--muted` | `#5F6270` | Secondary text |
| `--line` | `#DCDCD6` | Borders and dividers |
| `white` | `#FFFFFF` | Cards, alternate sections |

## Type

Both fonts are free on Google Fonts.

| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Headings, logo, prices, step numbers | Montserrat 800 (prices and logo 800, card titles 700) | h1 56 px · h2 38 px · h3 18–21 px | h1 38 px · h2 30 px |
| Body | DM Sans 400; 500 for nav; 700 for buttons and eyebrow | 17 px / 1.6 | 17 px / 1.6 |
| Lede paragraph | DM Sans 400 | 20 px | 18 px |
| Price | Montserrat 800 | 44 px | 44 px |
| Eyebrow, panel title, footer headings | uppercase, letter-spacing 0.08em | 14–15 px | 14–15 px |

## Spacing and shape

- Spacing scale: 8 · 16 · 24 · 32 · 48 · 72 px. Every gap in the comp is one of these.
- Content width: 1160 px max, 24 px side padding.
- Section padding: 72 px top and bottom on desktop, 48 px on mobile.
- Radius: cards 14 px, hero panel 24 px, logo mark 10 px, buttons fully rounded.
- Buttons: 48 px tall, 22 px side padding, 2 px border.

## Layout notes

- **Header:** logo left, nav centre, button right. Below about 900 px the nav and button collapse into a menu button (the menu doesn't need to open for T2).
- **Hero:** two columns (text wider than panel) on desktop; stacked on mobile, with both buttons full width.
- **What we offer / Plans:** three equal columns on desktop, one column on mobile. The middle plan is the featured one.
- **How it works:** three steps in a row on desktop, stacked on mobile.
- **Visit us + Timings:** two columns on desktop, stacked on mobile.
- **Footer:** three columns on desktop; on mobile the brand block spans full width with two columns under it.

The 900 px switch is where *this* design was drawn to change. Your T2 breakpoints should come from where *your* build starts to look wrong, as the card says.

## Icons and images

The comps use simple shapes instead of photos and icon fonts. Use the same shapes (SVG or CSS), or swap in an icon set or your own photos, as long as size and position match.
