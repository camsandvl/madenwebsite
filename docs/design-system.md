# Muebles Maden: design system in code

All values live in `src/styles/tokens.css`, and no other file in `src/` hard-codes a color, font or px value. The only exceptions are the media-query widths 768px and 1024px, because CSS can't read tokens there. `/sistema` shows the system live.

Each value has one of four sources:

- **Guide:** stated in `design/Maden_Guia_de_diseno_web.pdf`.
- **Screen NN:** shown in that designer screen.
- **Measured:** measured on `design/pantallas/limpias` (2×) and divided by 2.
- **Gap:** the guide is silent, so the nearest guide value is reused.

## Color (Guide)

| Token | Value | Name and use |
|---|---|---|
| `--color-page` | #F7F5EF | Marfil: background of every page |
| `--color-surface`, `--color-photo` | #E7E4DC | Blocks, product backgrounds, photo placeholder |
| `--color-text`, `--color-action` | #41301D | Café nogal: titles, text, primary button |
| `--color-action-hover` | #2A1F12 | Primary button hover |
| `--color-muted`, `--color-band` | #7C5B3D | Nogal claro: secondary text, inactive menu, highlighted band |
| `--color-accent` | #9A9B56 | Olive: active menu line, focus, NUEVO tag |
| `--color-on-accent` | #2B2B2B | Text on olive |
| `--color-label-on-dark` | #EEE2BA | Lino: labels on walnut backgrounds (reserved) |
| `--color-line` | #B8B0A3 | Gris cálido: borders, filter outlines, dashed placeholder |
| `--color-header-line` | #DBD6CD | Header line, accordion lines (Screen 04, measured) |

Olive and #B8B0A3 are never used for small text on light backgrounds.

## Type

- **Fonts (Guide):** Cormorant Garamond Medium for titles, never italic. Inter for body text, as the stand-in for Neue Haas Grotesk Display Pro.
- **Sizes (Guide and screens):**

  | Text | Size | Source |
  |---|---|---|
  | Hero title | 72 | Screen 01 |
  | Catalog title | 60 | Screen 03 |
  | Piece title | 56 | Screen 04 |
  | Section titles | 52 | Screens 02 and 08 |
  | Subtitle | 32 | |
  | Project names | 28 | Screen 07 |
  | Card names | 26 | |
  | Support text | 19 Light | |
  | Body | 18 Light, line height 1.6 | |
  | Secondary text, menu and buttons | 16 | |
  | Breadcrumb and placeholder note | 14 | |
  | Label | 13 Medium, uppercase | |
  | Tag | 12 | |

- **Measured:**
  - Heading line height 1.1 (Screen 02).
  - Label letter spacing 0.15em (Screen 01).
  - Tag letter spacing 0.08em (Screen 03).
- **Fonts served:** Cormorant Regular and Medium; Inter Light, Regular and Medium. They are Latin-subset WOFF files in `public/fonts/`, with their licenses.

## Space and layout (Guide)

- **Scale:** 8, 16, 24, 32, 48, 64.
- **Exceptions the guide states:** 22 between hero elements, 28 block padding, and 28×32 band padding.
- **Page:** content width 1152, margins 64.
- **Columns:** gaps of 32 for 2–3 columns and 24 for 4.
- **Header:** 112 tall including its 1px line. The logo is 46 tall; the minimum is 32, which the footer uses.
- **Menu:** items 34 apart.
- **Text and touch:** text width 640; touch targets at least 44.

## Components

| Component | Spec | Source |
|---|---|---|
| Primary button | 52 tall, 2px corners, Medium 16, café background, ivory text, hover #2A1F12 | Guide |
| Button padding | 32 left and right | Measured, Screen 01 |
| Secondary button | Café border, hover #E7E4DC | Guide |
| On-band button | Ivory background, café text | Screen 07 |
| Focus | 2px olive outline | Guide |
| Menu | Inactive nogal claro; active café Medium with a 2px olive line 12 below | Measured, Screen 01 |
| Filters | 44 tall, fully rounded, selected café with ivory text, others #B8B0A3 border | Guide |
| Filter padding | 18 left and right | Measured, Screen 03 |
| Tags | EXCLUSIVO café with ivory text; NUEVO olive with #2B2B2B text | Guide |
| Tag placement | Padding 6×10, inset 16 from the photo corner | Measured, Screen 03 |
| Photo placeholder | #E7E4DC, dashed #B8B0A3, image icon (28), title Medium 16, note 14, suggested size | Guide and Screen 03 |
| Product card | Photo box 300 tall, name 26, detail 16, "Ver detalle →" | Screen 03 |
| Piece page | Main image 620:420, accordion rows 60 (no thumbnails: one photo per piece) | Screen 04 |
| Store cards | 330 tall on #E7E4DC | Screen 08 |
| Room tiles | 340 tall | Screen 11 |
| Letter photo | 560:414 | Screen 02 |

**Below 768px (Guide):**

- Titles drop to 40.
- Margins drop to 20.
- Columns stack.
- Buttons go full width.
- The menu becomes a three-line button.

## Gaps: where the guide is silent

| # | Gap | What we did |
|---|---|---|
| G1 | Section vertical padding | 96 on desktop (64 + 32), 64 on phones; title block to content 64 / 48. All built from the 8-step scale |
| G2 | Letter spacing, underline | Measured (see above); underline 1px |
| G3 | The prototype's dark hero and contact band | Hero on marfil with a surface-colored arch behind the set (owner's choice, see below); band on nogal claro (Screen 07) |
| G4 | Footer | Marfil, 1px #DBD6CD top line, logo at 32, label headings, 16 text |
| G5 | Screen 11's four photo tiles | Not used (owner's choice). "Lo que hacemos" keeps the prototype's small furniture illustrations, in #7C5B3D on #E7E4DC, for three lines: Comedores, Dormitorios, Roperos y clósets. They draw themselves once on scroll: outline first, then the fill, one after another (still with reduced motion) |
| G6 | WhatsApp float | Kept (owner's decision): a round café (#41301D) button, 64px (52px on phones), with the WhatsApp glyph in ivory; no WhatsApp green |
| G7 | The desktop menu doesn't fit at 768 | The three-line menu stays until 1024px |
| G8 | Line height of one-line controls (buttons, pills, placeholder text) | 1.2–1.4, so the boxes match the guide heights |
| G10 | Shadows (the guide has none) | One paper shadow, owner's choice, for the letter sheet and its photo prints. Nogal claro (#7C5B3D) at 6% and 7%, offsets and blur from the 8-step scale (1/2, 8/32) |
| G9 | Header height on phones | Kept at 112, as in the guide; ask the designer |

## Owner decisions that override the guide

- The guide's quote CTA ("Solicita una cotización") is not used. The site keeps WhatsApp: "Escríbenos por WhatsApp" and "Preguntar por WhatsApp".
- The menu keeps "Catálogo", not "Productos", and the URL stays `/catalogo`.
- The home hero is "Arco", from the owner's reference image:
  - All marfil, with the label "Desde 1985" (from Screen 01), the official logo as the title, the line and the primary button on the left.
  - The set turns, large, in front of an arch at the right: surface color (#E7E4DC), a pill-radius top, fading into the floor. On phones and portrait tablets the words sit on top and the arch and set below.
  - The header stays hidden over the hero and slides in once the reader scrolls past it (or tabs into it), so the logo is never shown twice. The hero fills the screen. Code: `heroLogo` in `src/layouts/Base.astro`.
  - The large logo is `public/brand/maden-imagotipo-grande.webp`, cut from the official master (`design/logo/Imagotipo_Maden.png`), not recolored.
  - The set in the hero is the owner's own photo of the dining set, cut out of its white background so it stands in the arch. The owner rejected the 3D model (it looked plastic) and the drawn alternatives, and asked for the real photo. Code: `src/components/HeroComedor.astro`. Image: `public/hero/comedor.webp` (PNG fallback beside it); source in `design/fotos/hero/`.
- Sections have a subtle intro, once, as they scroll into view: titles rise and are uncovered from the top, and every other line, card and block fades up a little, with a small stagger. The hero, the letter and the "Lo que hacemos" drawings have their own. Nothing moves with reduced motion. Code: `.rv` in `src/styles/base.css` and the script in `src/layouts/Base.astro`.
- The catalog filters are dropdowns, not the guide's rounded pills. The pill style stays in the tokens and on `/sistema` in case it's wanted later.
- Piece pages name the stores without linking to them. Until a piece's stores are confirmed, the page asks the visitor to write on WhatsApp instead.
- The catalog is only the owner's eight dining sets (photos retouched from his, originals in `design/fotos/catalogo/`). The sample pieces and the three pieces from Screen 08 were removed. The filters are the table's shape and the number of chairs. The names (Milán, Mónaco, Holanda…) are provisional until the owner confirms the real ones.
- Catalog cards use the photos' 3:2 shape instead of Screen 03's fixed 300px height, so the whole set shows.
- The home stores section uses "Muestrario" instead of Screen 08's cards. It shows three overlapping swatches built from the 8-step scale (192 × 224, 32 overlap). Each is in one guide tone: #E7E4DC, #7C5B3D and #2A1F12. They show names only, with no links and no numbers.
- The site shows no prices, quantities, favorites, search or account icons, because it does not sell.
