# Designer files: source material

This folder holds the designer's originals. The site never serves anything from here. The files the site uses are copied into `public/`, and every design value is written into `src/styles/tokens.css`.

| File | What it is |
|---|---|
| `Maden_Guia_de_diseno_web.pdf` | The design guide. It is the source of truth for colors, type, components, sizes and the responsive rules. |
| `pantallas/con-medidas/01..11.png` | The 11 screens with measurement annotations. |
| `pantallas/limpias/01..11.png` | The same screens without annotations, at 2× (2560 px wide for a 1280 design). Divide any measurement by 2. |
| `pantallas/limpias/Tipografia_*.png` | Type specimens. |
| `logo/Imagotipo_Maden.png` | **Official logo master.** The site uses a cropped, resized copy at `public/brand/maden-imagotipo.png` (header and footer) and a larger one at `public/brand/maden-imagotipo-grande.webp` (home hero title). |
| `logo/legado/Maden S.A.Original.png` | Old gold-gradient logo. **Do not use.** The guide says the logo is never recolored. |
| `fuentes/` | Original font files and licenses. The site serves Latin-subset WOFF copies from `public/fonts/`. |

The screens used to style each part of the site:

| Screen | Used for |
|---|---|
| 01 | Hero, header and buttons |
| 02 | The letter and the step blocks |
| 03 | Catalog filters and product cards |
| 04 | Piece page |
| 07 | Contact band |
| 08 | Stores section (its three piece photos are no longer used) |
| 11 | "Lo que hacemos" tiles |

Screens 05, 06, 09 and 10 are not built, because they fall outside the approved layout.

## 3d/comedor-hero/: hero dining set (3D prototype, no longer used)

The owner rejected the 3D set; the hero now shows his photo (see `fotos/hero/`). These files are kept only as a record, and the site no longer loads anything built from them.

| File | What it is |
|---|---|
| `referencia-comedor.jpeg` | The owner's photo of the set. It is the only reference. |
| `build_comedor.py` | Builds the whole scene in Blender. All sizes are in its `DIMENSIONS` block. |
| `comedor-hero.blend` | The scene the script produces. Open it in Blender. |
| `render/preview.png` | Preview render with a transparent background. |
| `make_wood_texture.py`, `textures/caoba.jpg` | The seamless mahogany grain the model uses. Blender's procedural grain can't be exported to the web. |

Rebuild everything from the project root with `blender -b -P design/3d/comedor-hero/build_comedor.py`. It used to export `public/3d/comedor-hero.glb` and its poster; both were removed from the site.

## fotos/calidad/

Original photos for "Nuestra calidad" (1600×1200, 4:3). The site serves WebP copies from `public/calidad/` with the same names.
- `01-estructura.jpg`: chair leg joint (Estructura y patas de madera)
- `02-respaldo.jpg`: back of a cabinet (Respaldo de cartón piedra)
- `04-garantia.jpg`: hand on a finished tabletop (Un año de garantía)
- `03-puertas.jpg`: shelves and divider inside a cabinet (Puertas, costados y entrepaños de MDF)

## fotos/hero/

- `comedor-recorte.png`: the owner's photo of the dining set (`3d/comedor-hero/referencia-comedor.jpeg`) with the white background removed. The site serves it as `public/hero/comedor.webp`, with `comedor.png` as a fallback.

## fotos/catalogo/

The owner's eight dining sets, retouched (1536×1024 PNG). The site serves WebP copies with the same names from `public/catalogo/`. The names are provisional.
