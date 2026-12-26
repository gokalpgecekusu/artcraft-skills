# Formats, documents, machines and desktop reference

## Native `.stencilcraft` document

Plain JSON, millimetres, canvas y growing downwards (so `top` is the smaller y). Header:
`"stencilcraft": {"name": "stencilcraft", "version": 2}` — **version 2 is the only
supported native version**; older and newer versions are rejected. Serialization and
validation live in shared `craft-stencilcraft-format` / `craft-stencilcraft-document`
crates (pinned in `Cargo.toml`), exposed through `crates/doc`.

Top-level keys include: `board` (`width_mm`, `height_mm`), `kerf` (`width_mm`,
`apply_to_exports`), `layers` (`name`, `visible`, `members`, optional colour/guide/lock
fields), `operations` (`id`, `name`, `kind`, `settings`, `color`, `visible`, `locked`,
`members`, `icon`), `shapes` (`id`, `path` as kurbo-style path elements, `hidden`,
`locked`, optional `text`, `production` fields e.g. line/fill colour, material, attach,
combine members), `groups`, `pages`, `guides`, grid/snap settings, `images` (placed
rasters with embedded PNG and placement), and metadata (`title`, `notes`, thumbnail).
Shapes are stored once; layers/operations reference ids via `members`. Operation kind and
tool settings belong to the operation, not the shape. `shapes` can be created by hand for
tests.

Operation kinds used in commands/docs: `cut`, `kiss-cut`, `die-cut`, `draw`, `score`,
`engrave` (with strategy/Line/Fill/Raster settings and `kerf_mm` override), `perforate`,
`print-then-cut`, `guide` (never sent). `shapes.set-production` can also set `send` tags
(`tool1`, `tool1-outline`, `tool2`, `tool2-outline`, `ignore`) and clear fields.

### Live text fields (`text.add` / `text.edit`)

`text` (string), `font {family, style?, file?}` (`"StencilCraft Single Line"` is the
built-in single-stroke font; `file` loads a TTF/OTF/TTC up to 64 MiB and is re-read on
layout), `size` in points (0.01–5000; 1 pt = 25.4/72 mm), `x`, `y` mm (first baseline
anchor), `alignment` `left|centre|right|justify` (`center` accepted), `letter_spacing`
percent of em (−100..1000; 0 = font spacing), `line_spacing` percent of normal (1..1000;
100 = normal), `kerning` bool (default true), `vertical` bool (top-to-bottom columns),
`weld` bool (merge overlapping letters; ignored for the single-line font), `flow`:
`{kind:"straight"}` (default), `{kind:"curve", diameter_mm}` (positive arches up, negative
dips, 0 straightens), `{kind:"on-path", shape|path, start (0–1), offset_mm, flip}`
(letters rigidly turned to the first contour; closed paths wrap, open continue straight;
`start` is the fraction of path length where the anchor sits), `letters`:
`[{index, dx_mm, dy_mm, rotate_deg}]` (per-character nudges about baseline origin; index
counts newlines), `style` on add (`cut` default; `engrave` for single-line). `text.edit`
fits the affine transform made to the shape since the last layout and lays it out again;
if the outline was node-edited/pathfindered or the font is missing it refuses rather than
discarding the edit — undo or `text.to-outlines`. `text.ungroup` `to:"lines"` needs
straight text; `to:"letters"` makes one live text per letter in place. `text.monogram
{initials (1–4), font, size?, x, y, frame?: none|circle(default)|square|diamond|scallop,
padding_mm? (default 3)}` adds `[text, frame]`. `text.fonts {query?}` lists families with
styles and a `single_line` flag. `text.change-case {ids, case:
upper|lower|title|sentence}`, `text.replace-all {find, replace, options?, ids?}`,
`text.smart-punctuation {ids?, quotes?, dashes?, ellipsis?}` edit in one undo step.

### Image tracing and cleanup parameters

`image.trace {id, options?, style?: cut|engrave, area?: [x,y,w,h] mm, compound?: bool}`:
options threshold (0–100 %, default 50), despeckle (px area, default 4), low_pass/high_pass
(0–50 px), colour_range `{hue_min, hue_max, min_saturation}`, smoothing (0–50 px,
default 1), corner_threshold (0–180°, default 60), mode `all-edges` (default) |
`outer-edge` | `detach` (removes traced pixels). Outer contours get positive shoelace area
in document coordinates, holes negative. `image.trace-colours {id, colours (1–16
#rrggbb), ignore?, options?, area?}` traces each colour into its own layer/path
(compound). `image.remove-background {id, tolerance}` flood-fills border-connected
colours within tolerance % of the border's dominant colour; other cleanup commands:
`image.adjust`, `image.reduce-colours {colours 1–16}`, `image.despeckle {area_px}`,
`image.smooth {radius_px 1–10}`, `image.erase-brush {points_mm, radius_mm}`,
`image.erase-colour {x_mm, y_mm, tolerance, contiguous?}`, `image.rectify {corners,
width_mm, height_mm}`, `image.fit-board {id}`, `image.set-bounds {id, x, y, width,
height, rotation_deg?}`, `image.place`, `image.remove`. Limits: 64 MiB inputs, 16 Mpx
decode/10,000 px side for images, 200,000 vector paths; HEIC/HEIF refused.

## Import/export formats

| Direction | Format | Behaviour/limits |
| --- | --- | --- |
| Native read/write | `.stencilcraft` JSON v2 | Only supported native version; older/newer rejected. |
| Import vector | SVG / SVGZ | Paths + basic shapes, groups, affine transforms, physical units/viewBox/preserveAspectRatio, local `<use>`/`<symbol>`, CSS subset (type/class/id/attr selectors, combinators, `:not`/child/last/root), stroke colours → `Line #rrggbb` layers, `clip-path` via booleans. Skips/warns on `<text>`, masks, filters, `@media`, external refs, unsupported CSS; `<image>`/`<foreignObject>`/unknown drawables fail. CLI `import-svg` keeps per-colour layers; desktop/MCP flatten. |
| Import vector | DXF | LINE, LWPOLYLINE (bulges), POLYLINE, CIRCLE, ARC, ELLIPSE, SPLINE and more; normalized to extents; optional join open paths (default 0.05 mm); fit to page optional. |
| Import vector | PDF, EPS/PS, AI | Vector paths only (fills, text, embedded images, symbol instances dropped); PDF page 1; AI detected by content (%PDF or %!PS). |
| Import Silhouette | `.studio` (v2), `.studio3` (v3) | Lossy read-only: page size + page-coordinate outlines, line colours → layers; groups/live text/fill colours/layers dropped; protected/encrypted designs rejected; no writer; GSD/GSP unsupported. |
| Import raster | PNG, JPEG (incl. JPEG-LS), BMP, GIF (first frame), TIFF, WebP | Placed as image objects (default dpi 96 CLI/MCP, 300 dpi desktop; embedded DPI preferred unless `--dpi` overrides); HEIC/HEIF refused. |
| Export vector | SVG, SVGZ | Production SVG per operation layer with cut/engrave classes/colours and mm viewBox; `artwork:true`/desktop Artwork SVG uses visual stroke widths and includes unassigned paths. |
| Export vector | DXF R2000 ASCII | LWPOLYLINE modelspace, `$INSUNITS=mm`, red cut/blue engrave layers, board-height Y reflection; curves flattened to line segments; no ARC/block reuse. |
| Export vector | PDF | One board-sized page; cut red/engrave blue; placed images embedded; 0.25 mm strokes; no printer control. |
| Export G-code | `.gcode` | `G21`/`G90`; one subpath at a time (`G0` travel beam/power off, `G1` cut with feed and S); feed/power/engrave-power/passes/ramp/laser mode; per-operation settings override; unsupported operation kinds skipped with warnings; passes >10 clamped; closed contours return to start. |
| Export raster | PNG / JPEG | White board, placed images, red cut/blue engrave hairlines; chosen dpi (CLI default 300; render 1–4800 dpi, max 64 Mpx); PNG/JPEG carry DPI metadata. |
| Export sheets | Print Then Cut PDF/PNG | `export_print_sheet` / `production.print-sheet`: one page per sheet PDF or PNG per sheet (`-NN` when multiple, 50–1200 dpi); registration marks, artwork, bleed (`bleed` default on, `bleed_mm` 0–10 default 1.27), mat options. |
| Export registration | SVG | `print-cut`/`export_print_and_cut`: artwork page plus 12 mm margin, three fixed registration marks; manual alignment only. |
| Export tiles | SVG | `run --tile-sheet` / `tile.run` writes `PREFIX-00.svg`… with optional corner brackets/overlap guides, page or artwork bounds, ≤4096 sheets; empty sheets skipped; `tile-preview`/`tile.preview` writes one framed preview page. |

`export.svg`/`export.dxf`/`export.pdf`/`export.image`/`export.gcode` and the CLI `run`
exports apply kerf compensation via `apply_for_export` when the document has
`kerf.apply_to_exports && width_mm > 0` or a visible Cut operation has `settings.kerf_mm >
0`; CLI `--apply-kerf MM` always compensates for that run.

## Kerf, tiling and offset details

- **Kerf**: offset distance = kerf width / 2; outer contours grow, contours at odd nesting
  depth shrink (counters/holes), even depth grow (islands). Joins `miter` (default,
  bevelled past miter limit), `round`, `bevel`; default miter limit 4 (minimum 1).
  Contours thinner than twice the offset close or split instead of inverting; a hole
  narrower than the kerf is kept on its drawn line. Engrave operations and open contours
  are untouched. `shapes.offset {ids, distance_mm, join?, miter_limit?, weld?}` offsets
  live shapes (positive grows, negative internal; flattened polylines); `weld` unites
  overlapping offsets.
- **Tiling**: `sheet_w`/`sheet_h` positive mm; `overlap_mm` ≥0; geometry clipped per sheet
  (closed contours crossing the edge become open runs); empty sheets skipped; sheet cap
  4096; `marks` adds corner brackets and overlap guides; scope `page` (default) or
  `artwork` (visible output bounds past the page edge). Shapes past the page edge in page
  scope produce `past_board_warning` (text in CLI/desktop warnings and `tile.run`/
  `tile.preview` warnings). No overlap merging/re-joining.

## Project templates (25)

`templates.list` returns `{id, name, description, category, params}` for 9 `wizard` ids
(`blank`, `card`, `emboss`, `gift-tag`, `pixscan`, `print-and-cut`, `sketch`, `stamping`,
`stipple`) and 16 `starter` ids (`vinyl-sticker`, `heat-transfer-tshirt`, `sticker-sheet`,
`greetings-card`, `stencil`, `sketched-message`, `foil-stamp-card`, `foil-stamp-notebook`,
`acrylic-light`, `metal-engraved-decor`, `embossed-card`, `embossed-sticker`, `coin-case`,
`faux-leather-tray`, `leather-earrings`, `leather-keychain`). `document.new-from-template
{template, params?}` replaces the document with the template (keeps kerf); params include
`preset`, `width_mm`, `height_mm`, `fold` (`vertical`/`horizontal`), `hole_mm`. Page,
mat/media, operation layers (score/pen/foil/emboss/stipple/engrave), mirror and
registration marks come from our own template definitions in `crates/doc/src/templates.rs`.

## Desktop shortcuts (from `apps/stencilcraft/src/menus.rs`)

Modifier chords use the platform primary key (Cmd on macOS, Ctrl elsewhere); the menus
show the platform's label.

| Action | Shortcut |
| --- | --- |
| New… / New from Template… / Open… / Close / Save / Save As… | Cmd+N / Cmd+Shift+N / Cmd+O / Cmd+W / Cmd+S / Cmd+Shift+S |
| Save as PDF… / Print… / Send to Machine… / Quit | (menu only) / Cmd+P / Cmd+L / Cmd+Q |
| Undo / Redo | Cmd+Z / Cmd+Shift+Z |
| Cut / Copy / Paste / Paste in Front / Paste in Back / Paste in Place | Cmd+X / Cmd+C / Cmd+V / Cmd+F / Cmd+B / Cmd+Shift+V |
| Clear (Delete) / Duplicate / Select All / Deselect All | Delete / Cmd+D / Cmd+A / Cmd+Shift+A |
| Group / Ungroup | Cmd+G / Cmd+Shift+G |
| Zoom In / Zoom Out / Fit Page in Window / Actual Size / Zoom to Selection / Center Page | Cmd++ / Cmd+- / F / Cmd+1 / Cmd+Alt+0 / C / C |
| Character panel / Paragraph panel / Place Lettering / Spelling / Check Spelling | Cmd+T / Cmd+Alt+T / T / F7 / F7 |
| Show Send / Show Design / Home / etc. | menu items; see `apps/stencilcraft/src/menus.rs` (some items are disabled or `NotYet`) |

## Cutter catalog — 40 rows (`crates/machine/machines.toml`)

`?` = not publicly documented; force/speed are in the machine's own unit (Silhouette steps,
Grbl S/mm/min). Support: blank = driver row, `export-only`, `experimental`, `unsupported`.
Most USB IDs for Silhouette are `0b4d:…`; Alpha rows use `3844:…`. Per-model tool
availability and hardware validation notes are in `docs/machine.md` (and the hardware
status paragraph below).

| id | Model | Dialect / protocol | Support | USB | Cut W×L (mm) | Holders | Force | Speed | Bluetooth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `portrait` | Silhouette Portrait | legacy GP-GL | driver | 0b4d:1123 | 206×3000 | 1 | 1–33 | 1–10 | no |
| `portrait-2` | Portrait 2 | legacy | driver | 0b4d:1132 | 203×3000 | 1 | 1–33 | 1–10 | ? |
| `portrait-3` | Portrait 3 | cameo4 | driver | 0b4d:113a | 203×18290 | 1 | 1–33 | 1–30 | yes |
| `portrait-4` | Portrait 4 | cameo4 | driver | 0b4d:113f | 216×18290 | 1 | 1–33 | 1–30 | yes |
| `cameo` | CAMEO | legacy | driver | 0b4d:1121 | 304×3000 | 1 | 1–33 | 1–10 | no |
| `cameo-2` | CAMEO 2 | legacy | driver | 0b4d:112b | 304×3000 | 1 | 1–33 | 1–10 | no |
| `cameo-3` | CAMEO 3 | cameo3 | driver | 0b4d:112f | 304.8×3000 | 2 | 1–33 | 1–10 | yes |
| `cameo-4` | CAMEO 4 | cameo4 | driver | 0b4d:1137 | 304.8×3000 | 2 | 1–33 | 1–30 | yes |
| `cameo-4-plus` | CAMEO 4 Plus | cameo4 | driver | 0b4d:1138 | 372*×3000 | 2 | 1–33 | 1–30 | yes |
| `cameo-4-pro` | CAMEO 4 Pro | cameo4 | driver | 0b4d:1139 | 600×3000 | 2 | 1–33 | 1–30 | yes |
| `cameo-pro-mk2` | CAMEO Pro MK II | cameo4 | driver | 0b4d:1146 | 609×18290 | 2 | 1–33 | 1–30 | ? |
| `cameo-5` | CAMEO 5 | cameo4 | driver | 0b4d:1140 | 330.2×3000 | 2 | 1–33 | 1–30 | yes |
| `cameo-5-plus` | CAMEO 5 Plus | cameo4 | driver | 0b4d:1141 | 372×3000 | 2 | 1–33 | 1–30 | yes |
| `cameo-5-alpha` | CAMEO 5 Alpha | cameo4 | driver | 3844:0001 | 330.2×3000 | 2 | 1–40 | 1–30 | yes |
| `cameo-5-alpha-plus` | CAMEO 5 Alpha Plus | cameo4 | driver | 3844:0002 | 372×3000 | 2 | 1–40 | 1–30 | yes |
| `curio` / `curio-2` | Silhouette Curio, Curio 2 | export-only | export-only | ? | ? | ? | ? | ? | ? |
| `craft-robo-cc200-20` | Craft Robo CC200-20 | legacy | driver | 0b4d:110a | 200×1000 | 1 | 1–33 | 1–10 | ? |
| `craft-robo-cc300-20` | Craft Robo CC300-20 | legacy | driver | 0b4d:111a | ? | ? | 1–33 | 1–10 | ? |
| `silhouette-sd-1` / `-2` | Silhouette SD | legacy | driver | 0b4d:111c / 111d | ? | ? | 1–33 | 1–10 | ? |
| `graphtec-ce6000-40/60/120` | Graphtec CE6000 | gpgl | driver | ? | media 484/712/1346 wide | ? | panel | panel | ? |
| `graphtec-ce7000-40/60/130/160` | Graphtec CE7000 | gpgl | driver | ? | media 484/712/1372/1626 wide | ? | panel (max 450 gf) | panel | ? |
| `graphtec-ce-lite-50` | Graphtec CE LITE-50 | gpgl | driver | ? | 498×3000 | ? | panel | panel | ? |
| `generic-gpgl` | any GP-GL plotter | gpgl | driver | — | `--media-size` | 1 | panel | 1–10 | — |
| `generic-hpgl` | HP-GL: Roland, USCutter, Vinyl Express… | hpgl | driver | — | `--media-size` | 1 | panel | panel | — |
| `generic-dmpl` | DMPL cutters (experimental) | dmpl | experimental | — | `--media-size` | 1 | panel | panel | — |
| `grbl-laser` | Grbl laser / knife | gcode | driver | — | `--media-size` | 1 | S 0–1000 | 1–60000 mm/min | — |
| `cricut-joy`, `cricut-joy-xtra`, `cricut-explore-air-2`, `cricut-explore-3`, `cricut-maker`, `cricut-maker-3`, `cricut-venture` | Cricut models | unsupported | unsupported | ? | public widths unconfirmed | — | — | — | yes |

`*` community estimate. Silhouette mats: `none`, `12x12`, `12x24`, `8x12`, `15x15`,
`24x24`, `8.5x12` (per-model support in `machines.toml`/`docs/machine.md`); Alpha has no
documented mat. Media presets (`MEDIA_PRESETS` in `craft-machine`; `cut --help` lists
them): default vinyl sticker id `102`; `--media` accepts a preset name prefix or numeric
id; `--force`/`--speed` override per job. Desktop preparation mats and usable areas are
in `packaging` / `crates/layout/mat-groups.toml` (Cricut groups `cricut`, `joy`,
`joy-xtra`, `venture`, each reserving a 0.25 in / 6.35 mm border where documented).

### Job settings and dialect notes

- **Cut order** (`order`): `roller` (default; sort by feed-axis top edge), `speed`
  (nearest-neighbour), `none` (document order); above 5000 paths per operation both sort
  modes fall back to feed-axis sort. **Interior first** (`interior_first`, default true):
  paths enclosed by a closed path are cut first. **Closed overcut** (`closed_overcut` /
  `--closed-overcut`, 0–5 mm): each closed contour continues past its start; not for pen.
  **Line-segment overcut** (`--overcut`, 0–2 mm): at corners sharper than 30° the blade
  runs past and back; flattened curves untouched. **Mirror** (`--mirror`): flips about
  media/mat centre; refused with registration marks. **Weld** (`--weld`): unites overlapping
  closed contours per operation (≤5000 paths); small shape wholly inside another counts as
  hole. **Layers** (`--layer NAME:SET` / `layers`): one operation per layer/line colour;
  `NAME` is layer name or `#rrggbb`; `SET` = `skip` or comma-separated `tool=1|2` (alias
  `holder=`), `passes=N`, `force=N`, `speed=N`; unknown layer/field/out-of-range values
  error. **Registration marks** (`--regmarks W,L,X,Y`, `--regmark-search`, `--regmark-quad`
  / `regmarks`): print-and-cut `TB*` setup; sender waits for ready/marks found, no reply
  aborts before cutting; mirror refused. **Track enhancing** (`--track-enhancing`): FY
  flag, effective at force ≥19.
- **Dialect setup**: Silhouette/CAMEO 4-line preamble (`TG`, `FN`, `J`, `FX`, `TJ`, `FC`,
  `FE`, `FF`, `TF` for AutoBlade, `FY`, then `M`/`D` moves); CAMEO 3 similar; legacy
  GP-GL (`FW`, `!`, `FX`, `FC`, `FY`, `FN`, `TB`, `\`, `Z`, `L`, `FE`, `FF`); all park
  with `M<below>,0`+`SO0`. Generic HP-GL uses `IN;`, `SP1;`, `PU`/`PD`, `SP0;` (40
  units/mm, bottom-left origin, y reflected); GP-GL at 0.1 mm steps; DMPL experimental
  `;:`, `EC1`, `U`/`D`, `@` (0.001 in). GP-GL force/speed are device steps; generic
  plotters get force/speed from the panel; Grbl uses G-code serial.
- **Transports**: `cut --device DEV` / engine hardware: `usb[:BUS-ADDR]` (`nusb`, build
  with `--features usb`; desktop enables by default), `/dev/ttyUSB0[@BAUD]` or
  `serial:PATH` (`serial` feature), `tcp:HOST:PORT`, `file:PATH`, `stdout`. `devices`
  enumerates USB descriptors (`--status` queries readiness/firmware); `devices --probe
  DEV` probes any transport without moving. Desktop USB/BLE/Classic sessions check
  firmware/readiness before sending and report bytes/outcomes; a device reporting a
  different model aborts before cutting.

### Print & Cut sheet and registration

`print_sheets`/`export_print_sheet` lays out per-mat printable sheets with registration
marks (`silhouette`, `cricut` or `four-corner` styles; default mark length 20 mm,
thickness 0.5 mm, inset 15.9 mm; page default US Letter; bleed on, 1.27 mm), artwork and
placed rasters. `print-cut` produces a single printable SVG with the artboard plus 12 mm
margin and three asymmetric marks (top-left square, top-right and bottom-left corner
marks) for manual orientation; print at 100% / actual size with fit-to-page disabled.
Neither path emits sensor commands, compensates printer scaling or calibrates the machine
— treat any automatic Print & Cut workflow as not implemented and test on paper first.

## Desktop-only helpers and notes

- **Recovery and library**: bounded autosave snapshots every 30 s (`crates/doc/src/recovery.rs`:
  `snapshot`, `list`, `restore`, `discard`, atomic writes) offered at startup/File › Open
  Recovered; local design library (`crates/doc/src/library.rs`: folders, favourites,
  search, thumbnails, recycle bin). Not engine commands, not exposed via MCP/control.
- **Clipboard**: desktop Copy/Cut/Paste exchange paths, groups and placed images through
  Craft Objects; cross-app copies use outlines/embedded pixels, text copies out as
  outlines, linked files are never fetched; ordinary Paste offsets 80 screen pixels,
  Paste in Place keeps coordinates; mixed pastes undo in one step.
- **G-code Preview**: desktop panel shows a static per-operation legend and emitted
  polylines (or Raster bitmap) in operation colours, generated off the UI thread; CLI
  `--preview` prints the parsed per-operation summary. No time estimate or animation.
- **Settings/preferences**: `UserPrefs` fields in `apps/stencilcraft/src/main.rs` cover
  theme, units, grid/guides, print marks, mat preview, custom materials, recent fonts,
  spelling dictionary, page setups, defaults, import options etc.; stored under the
  settings root (`profile.rs`). `STENCILCRAFT_CONFIG_DIR` overrides, empty disables;
  `STENCILCRAFT_NO_STARTUP_DIALOG=1` keeps Windows startup errors on stderr. Nightly
  builds use a separate profile and reject `--control`.
- **Web preview**: `apps/stencilcraft/src/web.rs` starts the editor under Trunk/WASM with
  document/SVG/image open and download, but many File/export/machine actions are disabled
  or return "not yet"; the release workflow sets `has-web: false`. Do not promise browser
  export or machine parity.
