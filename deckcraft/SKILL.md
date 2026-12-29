---
name: deckcraft
description: >-
  DeckCraft is the ArtCraft open-source PowerPoint-compatible presentation app for macOS (also
  Windows, Linux, FreeBSD and the web): slides, masters and layouts, shapes, 3-D, text, tables, charts,
  SmartArt, media, transitions and animations; `.pptx`/`.potx`/`.ppsx` and `.deckcraft` read/write,
  `.ppt`/`.pot`/`.pps` import, PDF/PNG/JPEG/GIF export. Driven by 333 scriptable commands, a 12-subcommand
  `deckcraft-cli`, a JSON control channel, a 27-tool MCP server and the web build's `window.deckcraft`
  page API. Use whenever the user mentions DeckCraft, `.deckcraft` or `deckcraft-cli`, asks what it can
  do, wants to build, edit, render, present, export, verify, repair, troubleshoot or script a deck — even
  if the app is not named but the job is presentation work ("make a deck", "turn this outline into
  slides", "export these slides to PDF", "why did my PPTX lose its animations?"). Not for page layout
  (brochures, books) — that is DesignCraft.
---

Matches DeckCraft 0.21.0.

# DeckCraft

**Start here.** DeckCraft makes and exports PowerPoint-compatible decks: slides, masters, layouts, shapes, text, tables, charts, SmartArt, media, transitions and animations; it reads/writes `.pptx`/`.potx`/`.ppsx` and `.deckcraft`, imports `.ppt`, and exports PDF/PNG/JPEG/GIF.

- **Route:** headless `deckcraft-cli` (`run`, `render`, `convert`, `info`, `mcp --headless`) → stdio MCP (`deckcraft-cli mcp`, which uses the open window while the ArtCraft Launcher's Settings › AI agents switch allows it and otherwise runs headless) → token-authenticated loopback control channel (`deckcraft --control PORT --control-token-file PATH`) → GUI; a web build installs `window.deckcraft`.
<!-- os:macos -->
- **Installed-version check:** `/Applications/DeckCraft.app/Contents/MacOS/DeckCraft --version` must print `deckcraft 0.21.0`, and `/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli --version` must print `deckcraft-cli 0.21.0` (the bundle ships the CLI beside the app). A `deckcraft-cli` already on `PATH` can be an older build even when its command count matches.
<!-- os:end -->
<!-- os:linux -->
- **Installed-version check:** `deckcraft --version` must print `deckcraft 0.21.0`, and `deckcraft-cli --version` must print `deckcraft-cli 0.21.0` (the `.deb` and `.rpm` put both in `/usr/bin`). A `deckcraft-cli` already on `PATH` can be an old build even when its command count matches.
<!-- os:end -->
<!-- os:windows -->
- **Installed-version check:** `& "$env:LOCALAPPDATA\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe" --version` (Windows PowerShell; an all-users install is under `$env:ProgramFiles\ArtCraft\DeckCraft`) must print `deckcraft-cli 0.21.0`; it is installed beside `deckcraft.exe`. A `deckcraft-cli` already on `PATH` can be an old build even when its command count matches.
<!-- os:end -->
<!-- os:macos -->
- **A stale CLI is drift, not a correction:** the app bundle decides; use the matching 0.21.0 CLI — the one inside `DeckCraft.app` — before using `commands`/`describe`, and never rewrite the counts below from an older CLI. If the app bundle itself is not 0.21.0, the installed app wins — re-derive ids and counts from a CLI that matches it.
<!-- os:end -->
<!-- os:linux -->
- **A stale CLI is drift, not a correction:** the installed app decides; use the 0.21.0 CLI that ships with it before using `commands`/`describe`, and never rewrite the counts below from an older CLI. If the installed app itself is not 0.21.0, it wins: re-derive ids and counts from the CLI that ships with it.
<!-- os:end -->
<!-- os:windows -->
- **A stale CLI is drift, not a correction:** the installed app decides; use the 0.21.0 CLI that ships with it before using `commands`/`describe`, and never rewrite the counts below from an older CLI. If the installed app itself is not 0.21.0, it wins: re-derive ids and counts from the CLI that ships with it.
<!-- os:end -->
<!-- os:macos -->
- **Fast loop:** `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`, then `deckcraft-cli info probe.deckcraft` and `deckcraft-cli render probe.deckcraft --all out/`.
<!-- os:end -->
<!-- os:linux -->
- **Fast loop:** `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`, then `deckcraft-cli info probe.deckcraft` and `deckcraft-cli render probe.deckcraft --all out/`.
<!-- os:end -->
<!-- os:windows -->
- **Fast loop:** `& $cli run --cmd 'file.new={}' --cmd 'slide.new={\"title\":\"Probe\"}' --save probe.deckcraft`, then `& $cli info probe.deckcraft` and `& $cli render probe.deckcraft --all out/`. Set `$cli` as under Getting the CLI.
<!-- os:end -->
- **Biggest limit:** no MP4/MOV export, no `.ppt` writer, no `.odp`/macros/password protection; PDF artwork is raster, a PPTX round-trip is lossy, and real-world deck fidelity is unmeasured.
<!-- os:linux -->
- On Linux, read `Cmd` as `Ctrl` in every shortcut in this file.
<!-- os:end -->
<!-- os:windows -->
- On Windows, read `Cmd` as `Ctrl` in every shortcut in this file.
<!-- os:end -->

## Overview

DeckCraft is an open-source (MIT OR Apache-2.0), pure-Rust presentation application targeting Microsoft PowerPoint for Mac parity — and better speed, openness and agent control (README.md; AGENTS.md; `Cargo.toml`). It builds decks with masters, eleven layouts, eight original themes, shapes, text, tables, charts, SmartArt, audio and video; presents them full screen or in a window with transitions and animations; and exchanges PowerPoint `.pptx` (plus 97–2003 `.ppt` on import) and its own `.deckcraft` (README.md §"What works today"; `crates/ppt/src/lib.rs`). It is **alpha**: the parity docs claim **84% feature breadth** (P0 92%, P1 82%, P2 55%) and **~55% ready for real work**, both by the project's own measurement (ROADMAP.md; `docs/target-app-parity.md`; `docs/parity-checklist.md`). The workspace is **15 crates plus three apps** (`apps/deckcraft`, `apps/deckcraft-cli`, `apps/deckcraft-web`) on Rust edition 2024 (`Cargo.toml`); shared layers live in `storytold/craft-libs` on one pin (`c7f3ca30…`) — `craft`, `craft-video`, `craft-metafile`, `craft-drawingml`, `craft-pptx`, `craft-deckcraft-format`, `craft-pdf`, `craft-ui`, `craft-i18n`, `craft-nightly`, `craft-mcp-server` and the framework's keymap/theme/window crates — with the in-tree crates remaining as facades that re-export the library APIs (`Cargo.toml`, `crates/geom/src/lib.rs`, `crates/media/Cargo.toml`). The UI runs on egui 0.37 through the shared `craft-ui` runtime and `craft::platform` (`crates/ui-egui/src/platform.rs`; `crates/ui-egui/src/i18n.rs`). Source: GitHub `storytold/deckcraft`.

Everything user-visible is a **command with an id**, and `Session::execute` is the single dispatch path shared by the ribbon, keyboard, CLI, control channel and MCP (`crates/engine/src/lib.rs`; `crates/engine/src/cmd.rs`). Before calling a command id, control method, MCP tool or export option you have not used in this session, read `references/commands-and-formats.md`: it holds the command, shortcut, control-method, MCP-tool and file-format tables.

## Capabilities

### Automation surface at a glance

| Surface | At the pinned DeckCraft 0.21.0 |
|---|---|
| Engine commands (`CommandSpec`) | **333** unique ids (235 ordinary / 57 `noundo` / 39 `query` macros plus two direct specs) |
| Engine shortcuts | **57** commands (56 distinct strings; one real collision, `Cmd+Shift+V`) |
| UI-only commands (`UI_COMMANDS`) | **56**, 18 with default chords (21 `DEFAULT_CHORDS` entries; `app.backstage` has two) |
| CLI subcommands | **12** (`info render render-transition convert run commands describe app mcp bench links version`) |
| Control-channel methods | **52** accepted strings: 49 canonical (30 app methods + 14 window-input/screenshot methods + 5 `ui.dialog.*`), plus the aliases `ui.menu.invoke`, `command` and `ui.text` |
| MCP tools | **27**, plus resources `deckcraft://document`, `deckcraft://commands` |
| Web page API | `window.deckcraft`: `request`, `execute`, `commands`, `docInspect`, `uiInspect`, `screenshot` |
| Transitions | **49** rows (48 + `none`) |
| Animations | **107** entries (24 entrance, 17 emphasis, 23 exit, 40 motion-path incl. `customPath`, 3 media) |
| Themes / layouts / shape presets | **8** themes × 4 colour variants / **11** layouts + `Custom` / **183** presets in 9 categories (catalog in craft-libs' `craft-drawingml`) |
| Charts / SmartArt / starters / icons / text warps | **28** chart types (7 `chartEx` + `RegionMap`) / **45** layouts, 9 styles, 17 colour sets / **6** starter decks / **70** Lucide 1.56.0 icons / **40** warps (craft-libs) |
| Pattern fills | **48**-preset gallery (54 DrawingML names known) |
| 3-D presets | **28** cameras offered (62 known), 12 bevels, 12 materials, 15 light rigs |
| UI languages | **4** — English, German, French and Spanish (`LANGUAGES` in `crates/ui-egui/src/i18n.rs`; `auto` follows the system or browser language) |

Check `deckcraft-cli commands | wc -l` only after matching versions. Counting `cmd!` alone misses `text.compose` and `text.deleteSurrounding`, declared directly in `crates/engine/src/cmd/text.rs` (331 macro sites + 2 direct specs = 333).

The MCP surface is 27 tools: `list_commands`, `run_command`, `batch`, `new_presentation`, `open_presentation`, `list_presentations`, `save_presentation`, `export`, `inspect_document`, `inspect_slide`, `render_slide`, `add_slide`, `go_to_slide`, `add_shape`, `add_text_box`, `set_text`, `insert_picture`, `insert_table`, `insert_chart`, `select`, `pointer`, `select_tool`, `key`, `type_text`, `screenshot`, `call_app` and `agent_folders` (`screenshot` and `call_app` need the open window; `agent_folders` answers in both modes (the session's read/write folders, or `unrestricted: true` when a headless session has no roots; full table in `references/commands-and-formats.md`). `key`/`type_text` map to `engine.key`/`engine.text`; `list_presentations` wraps `file.list`. `batch` refuses more than **1 000 commands** and stops once its gathered results pass **64 MiB** (`crates/mcp/src/tools.rs`); the JSON-RPC batch handler has the same caps and speaks MCP **2025-06-18** (also 2025-03-26 and 2024-11-05, from craft-libs `craft-mcp-server`) (`crates/mcp/src/server.rs`).

Plain `deckcraft-cli mcp` finds the open DeckCraft window through the connection file the app publishes (`agent-connection.json` in its settings folder) while the ArtCraft Launcher's *Settings › AI agents* switch allows agents; otherwise it runs a headless session (`--headless` always does; `--when-closed launch|headless|error` overrides the Preferences › AI Integrations choice for a closed app). `--connect PORT` is deprecated and requires the app's token (`--control-token`/`--control-token-file`); `--automation-read-root`/`--automation-write-root` force the headless server (`docs/mcp.md`; `crates/mcp/src/agents.rs`).

### Deck structure and design
- **Slides, masters and layouts.** Eleven standard layouts plus `Custom` (`LayoutType`, `crates/model/src/lib.rs`). Slide/notes/handout masters, placeholder inheritance, sections, notes, comments, headers/footers, custom shows and slide sizes are modelled; **deleting a slide prunes it from every custom show**, undoably (`crates/engine/src/cmd/slide.rs`). **`slide.new` rejects a nonempty `title` or `body` when the chosen layout has no matching text placeholder** (empty strings are fine); `slide.selectSlides` takes an `anchor` slide id for a grid range, and `slide.notes` takes `coalesce: true` to join consecutive editor changes into one undo step.
- **Themes.** Eight original themes — DeckCraft, Harbor, Ember, Meadow, Nocturne, Paper, Coral Reef, Slate — with colour, font and effect schemes and four colour variants (`builtin_themes`, `theme_variants` in `crates/model/src/theme.rs`). Design ▸ Browse for Themes imports `.thmx`, `.pptx` or `.potx`; `design.themes` also returns colour and font schemes opened from the current master, and `design.theme`/`design.colors`/`design.fonts` with `{opened: true}` restore the opened presentation's theme from the Design gallery.
- **Starter decks.** Six originals — Briefing, Lesson, Pitch, Field Notes, Quarterly, Evening Talk — via `file.new {template}` / `file.templates` (`crates/engine/src/templates.rs`).
- **Shapes.** 183 preset shape/connector generators in 9 gallery categories (catalog in craft-libs' `craft-drawingml`, re-exported as `deckcraft_geom::preset`), with adjust handles, glued connectors, freeform/curve/scribble, ink-to-shape, merge operations, gradient/picture/pattern fills, dashes, arrowheads, shadows, glow, soft edges and reflections. **`shape.merge` refuses a shape inside a group**; **`shape.connect` glues to a shape inside a group** and an unknown id is an error, and with no `fromSite`/`toSite` it picks the facing sites along the dominant direction (one given picks the closest site of the other shape); **`shape.flip` is refused on a SmartArt graphic**; **Merge Shapes drops the merged shapes' animations and clears triggers that pointed at them** (Fragment keeps each connected component and its holes as a separate shape); **`shape.adjust`/`shape.quickStyle` reject a negative or fractional `index`**; `shape.fill`/`shape.move`/`shape.setBounds` take an optional `slide` with explicit ids; `shape.effects` needs at least one key.
- **3-D.** Format Shape ▸ 3-D Format/Rotation: 28 camera presets offered (62 known), 12 bevels, 12 materials, 15 light rigs, X/Y/Z rotation, depth and contour (`crates/engine/src/cmd/three_d.rs`); `a:scene3d`/`a:sp3d`/`a:flatTx` on a text body and `a:scene3d` on a group stay as raw XML and round-trip (≤64 KiB, element names validated on write: `crates/model/src/text.rs`; craft-libs `crates/drawingml/src/write.rs::valid_raw3d`, `crates/pptx/src/{read,write}/shapes.rs`). Rendering is approximate — see limitations.
- **Text.** In-place editing with DrawingML run/paragraph properties, bullets and numbering (point-sized bullets preserved), columns (1–16), autofit, vertical and RTL text, fields, hyperlinks, tab stops, line spacing, 40 WordArt warps, AutoFormat/Smart Quotes, and paragraph alignment including `thaiDist`. **A tab stop past the right margin clamps to the margin; right-aligned segments end at the margin, centre and decimal stops account for the segment's width and stay inside when they fit, and wrapping moves a tab with the following segment when both fit together on a fresh line**; **a hanging indent's indent position is the first line's implicit tab stop** (LTR only) (`crates/text/src/{breaking,layout}.rs`; `docs/architecture.md`). `format.paragraph` rejects an unknown `align` and accepts `centre`/`justifyLow` (`crates/engine/src/cmd/format/paragraph.rs`); `format.paragraph`, `format.margins` and `picture.adjust` need at least one key, `text.replace`'s `at` must be a complete valid match location, and `text.set` takes an optional `slide` with an explicit id.
- **Tables.** Styled tables with cell merges (diagonal borders included), row/column insert, delete and distribute, widths/heights, borders, cell fill/margins/alignment, drag- or Shift+arrow range selection, draw/erase line; centred cell anchoring, per-cell horizontal overflow and RTL column direction round-trip. Cell commands take `cells: [[row, col], …]` — exactly two integers a cell, inside the table. `table.insertColumnLeft`/`insertColumnRight` take `keepWidth: true` to shrink the other columns proportionally and keep the table's width (default widens it); the new column starts as wide as its neighbour and takes its cell formatting; a non-bool `keepWidth` is refused.

### Content
- **Pictures.** PNG, JPEG, GIF (animated, inside groups too), WebP, BMP, TIFF decode; EMF/WMF draw through craft-libs' `craft-metafile`, including EMF+-only files. Crop, brightness/contrast, duotone, alpha, artistic effects, compress and Set Transparent Colour are modelled; **Compress Pictures measures grouped pictures at their displayed size**. Photo albums take at most **48 items, 32 MiB a picture, 64 MiB in all and 400 characters of text a box**; **reopening an album is seeded within those limits, and editing an album larger than the editor can carry is refused** rather than deleting the rest (`crates/engine/src/cmd/insert/album.rs`).
- **Charts.** 28 types including the seven Office-2016 `chartEx` types, plus radar, stock, region map and combo; chart text colour, palette, gridlines, data labels, bin options and six trendline kinds with forecast and equation/R². An unchanged chart keeps its embedded workbook; pattern fills read and write (`a:pattFill`). **Pie legend keys take each slice's `<c:dPt>` colour**, and a line/radar **legend key draws a line with its marker** instead of a filled square (`crates/render/src/chart.rs`). **Past 1 000 000 points a chart, or past 4 000 000 points/256 MiB of decode across the presentation, a chart is shown empty and its original part is written back whole (`Chart.verbatim`)** — its data is not modelled while it is in that state (`crates/pptx/src/convert.rs`; craft-libs `crates/pptx/src/{read,write}/chart.rs`).
- **SmartArt.** A graphic is a group whose outline is edited in a Text Pane; 45 layouts, 9 styles, 17 colour sets, Add/Promote/Demote/Remove, layout switching, picture fill, convert to/from text or shapes; written to `.pptx` as a real diagram, and `insert.smartArt`/`smartArt.layout`/`style`/`colors` return the regenerated shape `ids`. **A diagram whose `dgm:dataModel` has no parent-child connections keeps its node text in `ptLst` order** instead of dropping it (`craft-libs/crates/drawingml/src/diagram/parts.rs`).
- **Media.** Audio: MP3, AAC/M4A, ALAC, WAV, AIFF, CAF, FLAC, Ogg Vorbis, Opus. Video: H.264, HEVC, VP9 and AV1 in MP4/MOV and WebM/Matroska, decoded in software by craft-libs' `craft-video`; the Opus decoder and the Ogg/MP4/MOV/Matroska demuxers come from craft-audio/craft-media (`crates/media/Cargo.toml`, `Cargo.toml`). Trim, fades, volume, poster frame, show-media-controls and embedded 3-D model parts are modelled. **Audio set to Hide During Show stays hidden even while it plays; a video set to Hide While Not Playing shows its poster only while playing** (`MediaClip::hidden_during_show`, `crates/model/src/lib.rs`, `crates/ui-egui/src/show/ui.rs`). At most **16 video decoders** are live at once; more videos play their sound without a picture and retry on their next play or seek (`crates/ui-egui/src/media.rs`). On `.pptx` export, embedded FLAC audio is converted to PCM WAV within a **64 MiB** conversion budget (past it the FLAC bytes are kept), and audio-only containers are kept as sound.
- **Reuse Slides.** `slide.reuseList` lists the other file's slides, `slide.reuse` inserts the chosen ones; **reused geometry and text are scaled to the destination slide size**, and the source's custom table styles come along (picker thumbnails are still missing).
- **Review.** Spell check and proofing (multi-part compounds, combining marks, hyphenated compounds), thesaurus, comments and revisions, Compare, and the Accessibility Checker: it reports missing slide titles and alt text, **alt text that is only a file name** (pictures, clips and inserted icons), **tables without a header row**, **vague link text**, and **reading-order inversions** of text boxes (`crates/engine/src/cmd/review.rs`, `crates/engine/src/cmd/review/spatial_order.rs`).
- **Other insertables.** 70 Lucide 1.56.0 stroke icons as custom shapes (`insert.icon`), WordArt, symbols, date/time fields (13 formats), slide numbers, photo albums (insert and edit), Zoom links, and an Equation dialog that inserts pretty-printed text, not OMML.

### Presenting
- **48 transitions plus "None"** (49 rows), including Morph with objects/words/characters options; **Preview plays the transition from the previous slide**, as PowerPoint does.
- **Animations.** 107 picker entries (24 entrance, 17 emphasis, 23 exit, 40 motion-path including Custom Path, 3 media controls); start modes, by-paragraph builds, click triggers, repeat, auto-reverse, bounce end, rewind, and smooth start/end/bounce easing fractions (`animation.add`/`animation.timing`); animation remove/move/timing/options reject invalid indexes.
- **Slide show.** Full-screen show or `browsed` (in a window), presenter view in a second window, pen and laser pointer, black/white screens, **See All Slides opening in the presenter window (G)**, zoom (Ctrl+wheel around the pointer), hyperlinks/actions, custom shows, kiosk looping, rehearse timings and media playback (`show.setup {type: speaker|browsed|kiosk}`, `show.start {from?, custom?, reading?, rehearse?, transitionPreview?, presenter?}`). Presenter View stays off when the host reports exactly one monitor unless `presenter: true` forces it (reading mode included); a same-origin web parent can disable it with `?host=parent&presenter=false`.
- **Views.** Normal, Outline, Slide Sorter, Notes Page and Reading; slide/notes/handout master views; Animation Pane with Play From; grayscale view mode follows into the slide thumbnails.

### Files
- **Native `.deckcraft`:** a zip with a stored `mimetype`, `presentation.json`, `media/<id>` and `chart-parts/<index>` entries; readers ignore unknown fields, and legacy `.slidecraft` files still open. Load budgets: **256 MiB `presentation.json`**, 2 GiB per entry, 4 GiB total media + chart sidecars, 100 000 items (`crates/format/src/lib.rs`; `craft-libs/crates/deckcraft-format/src/lib.rs`); the notes page is clamped to the slide-size bounds.
- **PowerPoint `.pptx`:** read and write; `.potx` and `.ppsx` are written with their own main content types. Unknown parts are kept where the model does not understand them; picture bullets render, empty presentation text styles survive saves, and a chart whose series labels were deleted stays unchanged. Embedded TrueType/OpenType/EOT fonts are read, written and drawn; a MicroType Express subset is kept and written back but not drawn, so its text uses a stand-in.
- **PowerPoint 97–2003 `.ppt`/`.pot`/`.pps`:** **import only**, leniently, through `crates/ppt` (compound-file reader, masters and title masters become masters/layouts, slide shapes keep their text formatting and pictures). Unreadable slide objects are reported in `lostSlides`; encrypted files are refused; PowerPoint 95 and earlier is refused (`crates/ppt/src/lib.rs`, `crates/engine/src/cmd/file.rs::open_other`). There is no `.ppt` writer — save the opened deck as `.pptx` or `.deckcraft`.
- **Outlines:** plain text and Markdown (headings become slides) and `.rtf` — PowerPoint's Outline/RTF save type — imported by content sniffing and by extension, honouring UTF-8, UTF-16LE and UTF-16BE byte-order marks, and exported with bold/italic/underline and outline levels; **`.txt` exports use CRLF** (`.md`/outline stay LF); **footer, date and slide-number placeholders are left out**, as in PowerPoint's outline view.
- **PDF:** slides, notes pages or handouts (1/2/3/4/6/9), Letter/A4/Legal/A3, portrait/landscape, hidden-slide and slide-range options, selectable invisible text layer (**evaluated field values, so a slide number shows as its number**), web and mail links only, bookmarks; slide artwork is a raster image, at most 64M pixels per slide. `dpi` defaults to 200 and clamps 36–600; the GUI offers a **Smaller PDF (150 DPI)** checkbox (`crates/ui-egui/src/backstage/info.rs`).
- **Images and GIF:** PNG/JPEG per slide (one, `slide`, or `all`; `transparentBackground`; DPI = scale × 72) and an animated GIF of the deck (one frame per slide, 256-colour palette, 16–3840 px wide, 0.1–600 s per slide, loop or play once, slide range incl. `"1-3,5"`, hidden slides skipped, ≤500 frames / ≤200M pixels). A single-slide picture export appends the format's extension when `path` has none, and format/path conflicts are refused (`crates/engine/src/cmd/file.rs`).
- **AutoRecover:** unsaved presentations are written to a recovery folder and reopened at the next start; saving or closing removes the entry. On Unix the recovery folder is created owner-only (`0o700`).

### Platforms
- **macOS**: signed and notarized x86_64, arm64 and universal DMGs, each with `deckcraft-cli` inside `DeckCraft.app/Contents/MacOS`; separate matching CLI zips. Windows x64/arm64/x86 (the MSI declares `perUserOrMachine` scope, so the launcher decides per-user or machine-wide; portable zips too); Linux (AppImage, Flatpak, deb, rpm, tarball; riscv64 tarball), FreeBSD x86_64/aarch64 (prebuilt archives need FreeBSD 15.1+), and a static WebAssembly site.
- **Flatpak updates are external:** stable and Nightly Flatpaks do not self-update or start host update helpers, and neither manifest grants the host-command D-Bus service; update through your software manager or `flatpak update`, or reinstall a newer standalone bundle (`README.md`; `packaging/linux/flatpak`).
- Rendering is CPU-side through `vello_cpu`; the UI is egui 0.37 under the `craft-ui` runtime (`crates/ui-egui/src/platform.rs`). Interface text is translated through `craft-i18n` catalogs embedded at build time from `CRAFT_I18N_DIR` (English, German, French, Spanish; `LANGUAGES` in `crates/ui-egui/src/i18n.rs`); a build without the catalogs is English only. The web build uses WebGPU with a WebGL2 fallback (`?webgl`), starts blank or in show with `?blank`/`?show`, downloads instead of saving, has no audio output, no TCP control channel and no persisted preferences — unless a same-origin page frames it: **`?host=parent`** (+ `&author=`, `&presenter=false`) sends the presentation to open and stores what it saves, and `data-host="page"` uses DOM events instead of an iframe. Every web build also installs **`window.deckcraft`**, whose promise functions call the same control methods as the desktop server (`apps/deckcraft-web/src/api.rs`).
- **Desktop clipboard:** Ctrl+C/X/V use the **system** clipboard through the shared framework clipboard handle (`crates/ui-egui/src/app/clipboard.rs`).

## Known limitations and not-implemented

### File exchange and PowerPoint fidelity
- **No external deck corpus.** Every PPTX test uses decks this repo authors; fidelity on real corporate decks, templates, fonts and `chartex` is mostly unmeasured, and "opens in PowerPoint without repair" is a docs claim, not verified.
- **Known PPTX round-trip losses:** media playback options (#74) are still lost — volume, autoplay, loop, rewind, play-across-slides and full-screen are model-only, while trim, fades, bookmarks and the document-level show-media-controls flag do round-trip; a combo chart's secondary value axis is read but not written when the chart is rebuilt; editing a chart's data drops its embedded workbook (an unchanged chart keeps it); a chart's category-axis number format and the 1904 date system are not carried into DeckCraft's model (`crates/pptx/src/convert.rs` sets them to none/false); imported SmartArt is redrawn with DeckCraft's simpler layouts; relationship-bearing SmartArt/OLE kept only as XML loses drawing and data parts (#203).
- **Charts over budget are placeholders.** Past 1 000 000 points for one chart, or 4 000 000 points / 256 MiB of chart decode across the presentation, the chart shows empty and its original part is kept for writing back; chart commands have no series to edit in that state (`crates/pptx/src/convert.rs`, `crates/model/src/chart.rs::Chart.verbatim`; `craft-libs/crates/pptx/src/read/chart.rs`).
- **Unsupported input:** OpenDocument `.odp` is not read, and there is no `.ppt` **writer** (97–2003 decks import, then must be saved as `.pptx`/`.deckcraft`). Macros are never run: a macro-enabled package (`.pptm`/`.potm`/`.ppsm`) is not a declared format — the OOXML reader sniffs any package with `[Content_Types].xml`, so it may import as a plain presentation, but the saved package is written as a plain `.pptx` and is not macro-enabled.
- **Password-protected decks fail with a clear error** (OOXML and `.ppt`), and there is no password protection on save.
- **Internal docs still lag the code.** `docs/architecture.md` says "24 crates" and "320 commands" (code: 15 and 333); `docs/target-app-parity.md` says 328 commands and "English only" (code: 333 and 4 interface languages); `ROADMAP.md` says "226 commands"; `docs/mcp.md` omits the batch caps; `docs/control-protocol.md`'s method table omits `app.agents`; and `format.align`'s parameter doc omits `thaiDist`. Trust the code and `deckcraft-cli commands`/`describe`.

### Pictures and media
- **SVG is not rendered.** `insert.picture` accepts `image/svg+xml`, but no decoder draws it, so an inserted SVG shows nothing and a PPTX that stores a PNG fallback beside its SVG shows that fallback.
- **HEIC is not supported**, WMA is recognised and probed but not decoded, WMV is not playable, and online video embeds are not supported. EMF/WMF render inside decks but are not sniffed by `insert.picture`.
- **Pasting a screenshot from another app is unverified on Windows** (#1414 stays open); the system clipboard itself is wired, so the open question is the Windows image path, not the clipboard API.
- **At most 16 videos hold a decoder at once**; the rest play sound only until a decoder frees up (`crates/ui-egui/src/media.rs`).
- **Web build is silent and stateless:** no audio output, no TCP control channel, no persisted preferences.

### Output
- **PDF artwork is rasterized.** Each slide is placed as a print-DPI image (capped at 64M pixels per slide raster) under an invisible real-text layer; text is selectable/searchable but the artwork is not vector.
- **No native print dialog.** File ▸ Print (Cmd+P) builds a PDF in the temp folder and opens it in the system viewer.
- **No MP4/MOV export.** Only the animated GIF exists: one static frame per slide, no transitions or build animations.

### Platform and UI
<!-- os:macos -->
- **No native macOS menu bar.** `menus::menu_tree()` exists but nothing installs it; use the ribbon, the command palette (Cmd+Shift+P) or commands.
<!-- os:end -->
- **Presenter View is a second window and stays off unless the host reports zero or at least two monitors** (or `show.start {presenter: true}` forces it); it is not placed on a chosen display by DeckCraft. A same-origin web parent can disable it with `?host=parent&presenter=false`.
- **CPU rasterization and software video decode**; no GPU slide rendering or hardware decode. **Four interface languages** (English, German, French, Spanish; others fall back to English). Pen pressure works, tilt does not.

### Feature depth
- **Charts are partial:** chart-element editing and some `chartex` behaviour are thinner than PowerPoint's.
- **Animations are partial:** 64 non-path effects of roughly 190 in PowerPoint.
- **SmartArt is shallow:** 45 simple layouts against PowerPoint's ~200, no picture layouts or 3-D styles; the Reuse Slides picker has no thumbnails.
- **No recording:** the Record tab's Record button is disabled ("Recording narration needs audio capture").
- **Equations are not authored as OMML:** the Equation dialog inserts pretty-printed Unicode text. OMML in an imported `.pptx` is kept and written back (`RunKind::Math`, `a14:m`; craft-libs `crates/drawingml/src/{read,write}.rs`) but drawn as its flattened text, so it is not typeset.
- **No AI/cloud features** (Copilot/Designer/Speaker Coach/live captions); only offline Design Ideas arrangements. **No add-ins or VBA** by policy; MCP/CLI is the automation alternative.

### Automation and data-safety behaviours to know
- **`file.close` closes a dirty document without prompting.** The UI's Close (`app.closePresentation`, Cmd+W) prompts; the raw engine command does not. Do not call `file.close` on unsaved work.
- **`app.quit` over the control channel quits without asking.** `{"save": true}` saves every dirty presentation first and answers with an error if one can't be saved (an untitled deck opens a Save dialog there), so save explicit paths before quitting.
- **`file.save`/`file.saveAs` without a `path` (and no stored path) ask the UI** and return `{"needsPath": true}`, writing nothing in headless use — always pass `path`.
- **Save targets are editable presentation formats only:** `file.save`, `file.saveAs`, `file.saveTemplate`, `run --save` and MCP `save_presentation` accept `.deckcraft`, `.pptx`, `.potx` or `.ppsx`; anything else (`.png`/`.jpg`/`.jpeg`, `.pdf`, `.txt`/`.md`/`.rtf`, `.gif`, an unknown extension) is refused before writing or changing dirty/recovery state, and an explicit `format` must match the path's extension. Use `file.export`/`--export`/`convert` for copies.
- **`file.export` is strict too:** a path with an extension must name a writable format (`deckcraft`, `pptx`, `potx`, `ppsx`, `pdf`, `png`, `jpg`/`jpeg`, `gif`, `txt`, `md`, `rtf`) and an explicit `format` must match it (`txt`/`outline` and `jpg`/`jpeg` agree); an extensionless path takes the explicit `format` and a single-slide picture export appends the format's extension. Nothing falls through to native bytes under a foreign name.
- **`run` stops at the first failing command and saves nothing.**
- **Reads are bounded and saves follow links:** every path read needs a regular file of at most 2 GiB, and a save canonicalizes the target (so it writes through a symlink), preserves the existing file's permissions, and writes via a hidden `.deckcraft.<pid>.<n>.saving` sibling that must also be inside the automation write root.
- **MCP batches are bounded:** 1 000 entries and 64 MiB of results; a batch full of `inspect_slide` answers on a notes-heavy deck can hit the byte cap and stop early (`crates/mcp/src/tools.rs`).
- **The control channel is token-authenticated.** `deckcraft --control PORT` binds `127.0.0.1` only; a client must send the app's token (`--control-token` 64 hex chars or `--control-token-file PATH`; `DECKCRAFT_CONTROL_TOKEN`/`DECKCRAFT_CONTROL_TOKEN_FILE` are fallbacks). Without either flag the app generates a per-launch token, prints it as `control token: …` on stderr, and a token file it creates is owner-only (0600 on Unix). Before authentication a request line is capped at 1 MiB; authenticated request lines and replies at 256 MiB; 16 connections, 64 queued requests, 10 min idle, 30 s blocked reply write, 60 s UI reply wait (`docs/control-protocol.md`). Never expose or port-forward it, and never put the token in shared files.
- **Agents in the open window:** while the ArtCraft Launcher's *Settings › AI agents* switch names DeckCraft, the window serves the control protocol to agents on loopback, publishing port and token file in `agent-connection.json` in its settings folder (`agent-control.token` holds the token). Requests run with the agent folders from Preferences › AI Integrations in force (default `Documents/ArtCraft/Agents/DeckCraft`); a path outside them is refused, and agents can't widen the folders (`app.agents` refuses changes from a confined request). Plain `deckcraft-cli mcp` uses that link with no port or token; `--connect` is deprecated. The web `window.deckcraft` object is the same command authority inside the page: any script of the page's origin can call it, so treat a page that embeds DeckCraft as trusted code (`packaging/web/README.md`).

## How to operate

### Getting the CLI

<!-- os:macos -->
The ArtCraft Launcher installs `DeckCraft.app`; it does not put `deckcraft-cli` on your `PATH`.
The bundle **does** ship the CLI beside the app at
`/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli` (signed nested code, the same build as
the app), so a launcher install can use that binary directly. The release also publishes
**arch-specific and universal** CLI zips: `deckcraft-cli-0.21.0-macos-aarch64.zip`,
`deckcraft-cli-0.21.0-macos-x86_64.zip` and `deckcraft-cli-0.21.0-macos-universal.zip` under
`https://github.com/storytold/deckcraft/releases/download/v0.21.0/`, so `deckcraft-cli`
answering *command not found* means "not on `PATH` yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v deckcraft-cli`. If it answers, `deckcraft-cli --version` must report
   0.21.0 to match the pin. A different version means the CLI and the app have drifted: re-check
   `deckcraft-cli commands` before trusting ids.
2. **Bundle copy** — `"/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli" --version`; to
   make it callable as `deckcraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli" ~/.local/bin/deckcraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.21.0
REL="https://github.com/storytold/deckcraft/releases/download/v$APP_VER"
# pick the archive for this Mac (or universal on either): aarch64 on Apple silicon, x86_64 on Intel
[ "$(uname -m)" = "arm64" ] && ARCH=aarch64 || ARCH=x86_64
ASSET="deckcraft-cli-$APP_VER-macos-$ARCH.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/deckcraft-cli" && cd "$HOME/Downloads/deckcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "deckcraft-cli-$APP_VER-macos-$ARCH/deckcraft-cli" "$HOME/.local/bin/deckcraft-cli"
"$HOME/.local/bin/deckcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `deckcraft-cli` of a different version without telling the user. Prefer the bundle copy
(step 2) — it is the same build as the app; a downloaded CLI is only needed on a machine without
the app.
<!-- os:end -->
<!-- os:linux -->
**Linux.** The `.deb`, `.rpm`, tarball and Flatpak bundle ship `deckcraft-cli` beside the app (`packaging/linux/package.sh`, `packaging/linux/flatpak-bundle.sh`). Find it, in this order:

1. **Installed package**: `command -v deckcraft-cli` (`/usr/bin/deckcraft-cli`). It must report 0.21.0.
2. **Flatpak**: `flatpak run --command=deckcraft-cli ai.storyteller.deckcraft --version`.
3. **AppImage**: it starts only the app (`AppRun` runs `deckcraft`). Use the tarball for the CLI.
4. **Release tarball**, user-local, no `sudo`:

```sh
V=0.21.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="deckcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/deckcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/deckcraft-cli" && cd "$HOME/Downloads/deckcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name deckcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

The recipes below write `deckcraft-cli`. From the tarball, run `export PATH="$(dirname "$CLI"):$PATH"` first. Never replace an existing `deckcraft-cli` of a different version without telling the user.
<!-- os:end -->
<!-- os:windows -->
**Windows.** The MSI and the portable zip put `deckcraft-cli.exe` beside `deckcraft.exe` (`packaging/windows/deckcraft.wxs`, `packaging/windows/package.ps1`). The MSI does not add it to `PATH`. Find it, in this order:

1. **Installed for one account** (the default): `$env:LOCALAPPDATA\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe`
2. **Installed for everyone**: `$env:ProgramFiles\ArtCraft\DeckCraft\deckcraft-cli.exe`
3. **On `PATH`**: `Get-Command deckcraft-cli -ErrorAction SilentlyContinue`. It must report 0.21.0.
4. **Release portable zip** (Windows PowerShell 5.1 or PowerShell 7, no administrator rights):

```powershell
$v = '0.21.0'; $a = "deckcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/deckcraft/releases/download/v$v"
$dir = "$HOME\Downloads\deckcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter deckcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

Set `$cli` to the path you found. The PowerShell recipes below call `& $cli`; to type `deckcraft-cli` as written elsewhere, run `Set-Alias deckcraft-cli $cli` once. Windows PowerShell 5.1 drops the double quotes inside inline JSON passed to an `.exe`. For JSON without spaces, write each quote as `\"`. For JSON with spaces, use `--cmd-file`. Never replace an existing `deckcraft-cli` of a different version without telling the user.
<!-- os:end -->

Building from source (`cargo install --path apps/deckcraft-cli --locked`) is a developer path only: it needs the full Rust toolchain and minutes of compiling. Prefer a release binary.

### Launch
<!-- os:macos -->
```sh
open -a DeckCraft                          # normal GUI
open -a DeckCraft --args --sample          # sample deck
open -a DeckCraft talk.pptx                # open a file
open -a DeckCraft --args --control 7990 --control-token-file "$HOME/.local/share/deckcraft-control.token" --sample
```
`-psn_*` is ignored. The app binary prints its version or usage and exits before opening a window: `/Applications/DeckCraft.app/Contents/MacOS/DeckCraft --version` → `deckcraft 0.21.0`; `--help` prints usage, then exits.
<!-- os:end -->
<!-- os:linux -->
```sh
deckcraft &                                # normal GUI
deckcraft --sample &                       # sample deck
deckcraft talk.pptx &                      # open a file
deckcraft --control 7990 --control-token-file ~/.config/deckcraft-control.token --sample &
```
`/usr/bin/deckcraft` comes from the `.deb` or `.rpm`; the tarball holds `bin/deckcraft`, and the Flatpak starts with `flatpak run ai.storyteller.deckcraft`. `deckcraft --version` prints `deckcraft 0.21.0` and exits before opening a window; `--help` prints usage, then exits.
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process deckcraft                                        # normal GUI
Start-Process deckcraft -ArgumentList '--sample'               # sample deck
Start-Process deckcraft -ArgumentList '"C:\path to\talk.pptx"'  # open a file
Start-Process deckcraft -ArgumentList '--control', '7990', '--control-token-file', "$env:APPDATA\DeckCraft\control.token", '--sample'
```
The MSI registers `deckcraft.exe` under App Paths, so `Start-Process` finds it (`packaging/windows/deckcraft.wxs`). The binary is `$env:LOCALAPPDATA\Programs\ArtCraft\DeckCraft\deckcraft.exe` (installed for one account, the default) or `$env:ProgramFiles\ArtCraft\DeckCraft\deckcraft.exe` (for everyone). `deckcraft.exe` is a window-only program and may print nothing in a console (`apps/deckcraft/src/main.rs`), so read the version from `deckcraft-cli.exe --version`.
<!-- os:end -->
GUI flags: `--control PORT`, `--control-token TOKEN`, `--control-token-file PATH`, `--sample`, `--show`, `--help`/`-h`, `--version`/`-V`, and file paths. The port can also come from `DECKCRAFT_CONTROL_PORT`; the token from `DECKCRAFT_CONTROL_TOKEN`/`DECKCRAFT_CONTROL_TOKEN_FILE`. The desktop parser is hand-rolled: an unknown argument is treated as a file path, so a mistyped flag shows up as a failed open, not a usage error.

### CLI
`deckcraft-cli` is the most reliable automation surface; it needs no window.

| Command | What it does |
|---|---|
| `info FILE` | JSON: slides, layouts, theme fonts, sections, slide size (`document.inspect`) |
| `render (FILE \| --sample) [--slide N \| --all] [--scale S] [--edit] [--transparent] OUT` | PNG per slide; `--all` writes `slide-01.png…` in directory OUT; `--slide N` writes the single file OUT (a directory is refused; on macOS and Linux with `Is a directory (os error 21)`); default scale 2; `--slide` 0-based |
| `render-transition FILE --slide N --t T[,T...] [--width PX] OUT.png` | Frames of the transition into slide N |
| `convert IN OUT` | Save in OUT's extension through `file.export`: `.deckcraft`, `.pptx`/`.potx`/`.ppsx`, `.pdf`, `.txt`/`.md`/`.rtf`, `.png`/`.jpg` (first slide), `.gif`; other extensions are refused |
| `run [--in FILE \| --sample] [--cmd ID[=JSON] \| --cmd-file FILE]... [--save OUT] [--export OUT [--export-params JSON]] [--print]` | Run commands, then save as `.deckcraft`/`.pptx`/`.potx`/`.ppsx` (`--save`) or export a copy (`--export`); stops and saves nothing on the first error |
| `commands [FILTER]` / `describe COMMAND` | List ids/params; explain one |
| `app [--port PORT] [--control-token TOKEN \| --control-token-file PATH] COMMAND [JSON]` / `--method METHOD [JSON]` | One authenticated request to a running `deckcraft --control` (default port 7979) |
| `mcp [--headless] [--when-closed launch\|headless\|error] [--sample] [--automation-read-root DIR]... [--automation-write-root DIR]...` | MCP server on stdio: uses the open window while AI agents are allowed, else headless; `--connect PORT` is deprecated and needs `--control-token`/`--control-token-file`; both root flags and both spellings repeatable, and force the headless server |
| `bench (FILE \| --sample) [--runs N] [--json]` | Time open/draw/save/PPTX reopen/PDF export and peak memory |

`--cmd-file FILE` reads one command per line from a UTF-8 file (blank lines and full-line `#` comments skipped, CRLF and a BOM accepted, 16 MiB a line), which avoids shell quoting and command-line length limits; it can repeat and mix with `--cmd` in order.

Examples:
<!-- os:macos -->
```sh
deckcraft-cli commands format.
deckcraft-cli describe shape.insert
deckcraft-cli run --cmd 'slide.new={"layout":"titleOnly","title":"Q3 results"}' \
  --cmd 'shape.insert={"preset":"roundRect","rect":[80,160,320,120],"text":"Revenue"}' \
  --save q3.deckcraft
deckcraft-cli render q3.deckcraft --all --scale 1 out/
deckcraft-cli convert q3.deckcraft q3.pdf
deckcraft-cli run --in q3.deckcraft --export q3.rtf
```
<!-- os:end -->
<!-- os:linux -->
```sh
deckcraft-cli commands format.
deckcraft-cli describe shape.insert
deckcraft-cli run --cmd 'slide.new={"layout":"titleOnly","title":"Q3 results"}' \
  --cmd 'shape.insert={"preset":"roundRect","rect":[80,160,320,120],"text":"Revenue"}' \
  --save q3.deckcraft
deckcraft-cli render q3.deckcraft --all --scale 1 out/
deckcraft-cli convert q3.deckcraft q3.pdf
deckcraft-cli run --in q3.deckcraft --export q3.rtf
```
<!-- os:end -->
<!-- os:windows -->
```powershell
# One command per line in a file, so no quoting is lost
$cmds = 'slide.new={"layout":"titleOnly","title":"Q3 results"}',
        'shape.insert={"preset":"roundRect","rect":[80,160,320,120],"text":"Revenue"}'
[IO.File]::WriteAllText("$PWD\q3.cmds", ($cmds -join "`n"))
& $cli commands format.
& $cli describe shape.insert
& $cli run --cmd-file q3.cmds --save q3.deckcraft
& $cli render q3.deckcraft --all --scale 1 out/
& $cli convert q3.deckcraft q3.pdf
& $cli run --in q3.deckcraft --export q3.rtf
```
<!-- os:end -->
`--print` prints each command's **answer**; it is not a printer flag. Each answer is printed on one line prefixed `<command> → ` (for example `file.new → {"document":1,"slides":1}`), so a script parsing `--print` output must strip the prefix before the JSON. `convert` writes through `file.export`, so it gives no PDF-layout options and only the first slide for PNG/JPEG; use `run --export` or `file.export` for notes/handouts and all slides.

### Conventions that prevent most automation bugs
- Coordinates are **points** on a 960×540 (16:9) slide unless the deck says otherwise; a rect is `[x, y, width, height]`.
- **Slide indices are 0-based**; `render --all` names files from 1 (`slide-01.png`), while `file.export all` names `stem1.png`, `stem2.png`.
- **Shape ids are looked up on the page being edited** — the current slide in Normal view, the master/layout/notes page in Master views — never another slide; `slide.go {index}` changes the current slide; `slide.new` inserts after it and selects the new slide (pass `at` for an index), and rejects a nonempty `title`/`body` when the layout has no matching placeholder. **A freshly opened file has slide 0 current**, so separate CLI runs that each add a slide without `at` all insert at index 1 and the deck ends up in reverse order — pass `at`, or `slide.go` to the last slide first, when scripting across runs.
- Commands that add a shape select it; `format.*` acts on the selection, while many shape commands take `ids` directly — **`ids` entries that don't resolve are an error, not a silent fall back to the selection**.
- Text bodies use `\n` for a new paragraph and a leading tab per level for bullets.
- **Every index parameter is strict:** a negative or fractional `index`/`from`/`at`/`master`/`layout` is an error; a valid index past the last slide is also an error; `review.spellingChange` rejects an overflowing `start`; `text.replace`'s `at` must be a complete valid match location; `comment.next`/`comment.prev` reject a malformed `index`; animation remove/move/timing/options reject invalid indexes; table row/column and `cells` commands reject invalid cells and out-of-table entries, and column inserts refuse a non-bool `keepWidth`; `shape.adjust`/`shape.quickStyle` reject a negative/fractional `index` (values past 16/41 clamp); `format.margins`, `format.paragraph`, `picture.adjust` and `shape.effects` need at least one key.
- **`format.align` also accepts `thaiDist`**, although its parameter doc string lists only left/center/right/justify/justifyLow/distributed, and **an unknown `align` name still falls back to left**; `format.paragraph` and `format.paragraphDialog` accept the same names (plus `centre`, `justifyLow`) and **error** on anything else.

### Documents, open/save/export
- One process can hold several presentations; `file.new`/`file.open` add documents, `file.list` lists them, `window.next` cycles the active one, and `view.newWindow` opens a second, non-editing window on the same deck. **Opening a file already open brings its document forward and returns `alreadyOpen: true`** instead of loading a second copy.
- **Open:** `file.open {path}` — native `.deckcraft`, `.pptx`/`.potx`/`.ppsx`, `.ppt`/`.pot`/`.pps` (97–2003, import only), and `.txt`/`.md`/`.rtf` outlines (RTF by content sniffing, not only extension; UTF-8/UTF-16LE/UTF-16BE BOMs honoured), plus `.thmx`/`.pptx`/`.potx` through `design.browseTheme`. Open is lenient for PPTX and PPT: unknown records/parts skipped or kept, unreadable slides reported in `lostSlides`, damaged files open as a repaired copy, and media lengths/sizes are filled in from headers.
- **Save:** `file.save {path?, format?: deckcraft|pptx|potx|ppsx}` / `file.saveAs {path, format?}` / `file.saveTemplate {path}`; the format follows the extension, which must be `.deckcraft`, `.pptx`, `.potx` or `.ppsx`, and an explicit `format` must match it. **Export-only and unknown formats are refused: use `file.export`.** Writes go to a hidden `.deckcraft.<pid>.<n>.saving` sibling (also checked against the automation write root) renamed over the target, so a failed save never truncates the old file.
- **Export:** `file.export {path, format?, ...}`; `path` must have a writable extension or an explicit `format` (an explicit `format` must match the extension; `txt`/`outline` and `jpg`/`jpeg` agree). PNG/JPEG: `slide?`/`all?`/`scale?`/`transparentBackground?` (the extension is appended to a single-slide path with none); PDF: `layout`, `perPage` (handouts only, exactly 1/2/3/4/6/9), `paper`, `orientation`, `dpi`, `slides`, `includeHidden`, `textLayer`, `frame`; GIF: `width`, `secondsPerSlide`, `loop`, `slides`, `includeHidden`; outline: `outline`/`txt` (`.txt` CRLF)/`rtf`. All requested image indices are validated before any file is written.
- **Native format as source of truth:** keep the `.deckcraft` master and treat `.pptx` as an exchange copy. Native save is lossless for DeckCraft's model (chart payloads included); PPTX has the known losses above.

### Drive a running app
Start `deckcraft --control 7990 --control-token-file PATH` (it creates the token file owner-only if missing, or use `--control-token TOKEN` for 64 hex characters; with neither, the app generates a token and prints `control token: …` on stderr). Then either `deckcraft-cli app --control-token-file PATH …` or raw JSON lines:
<!-- os:macos -->
```sh
deckcraft-cli app --port 7990 --control-token-file "$HOME/.config/deckcraft.token" --method ui.screenshot '{"path":"shot.png"}'
deckcraft-cli app --port 7990 --control-token-file "$HOME/.config/deckcraft.token" shape.insert '{"preset":"star5","rect":[100,100,200,200]}'
```
<!-- os:end -->
<!-- os:linux -->
```sh
deckcraft-cli app --port 7990 --control-token-file ~/.config/deckcraft.token --method ui.screenshot '{"path":"shot.png"}'
deckcraft-cli app --port 7990 --control-token-file ~/.config/deckcraft.token shape.insert '{"preset":"star5","rect":[100,100,200,200]}'
```
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process deckcraft -ArgumentList '--control', '7990', '--control-token-file', "$env:APPDATA\DeckCraft\control.token"
& $cli app --port 7990 --control-token-file "$env:APPDATA\DeckCraft\control.token" --method ui.screenshot '{\"path\":\"shot.png\"}'
& $cli app --port 7990 --control-token-file "$env:APPDATA\DeckCraft\control.token" shape.insert '{\"preset\":\"star5\",\"rect\":[100,100,200,200]}'
```
<!-- os:end -->
The lines on the wire authenticate first (the token is a 64-character hex string; a challenge-response exchange via `auth.challenge` avoids sending it):
```json
{"id":1,"method":"auth","params":{"token":"<64 hex characters>"}}
{"id":1,"ok":true,"result":{"authenticated":true}}
{"id":2,"method":"engine.execute","params":{"command":"shape.insert","params":{"preset":"star5","rect":[100,100,200,200]}}}
{"id":3,"method":"ui.screenshot","params":{"path":"shot.png"}}
```
Use `ui.inspect` first to learn the window, `canvasRect`, `slideRect` and `canvasScale`, the active tool, dialogs and documents; `ui.pointer` takes **slide points**, while `ui.move`/`ui.click`/`ui.drag` take **window points** (egui coordinates, as `ui.inspect` reports them). The MCP equivalent is plain `deckcraft-cli mcp` (open window while AI agents are allowed) or the deprecated `deckcraft-cli mcp --connect 7990 --control-token-file PATH`. For headless MCP:
<!-- os:macos -->
```json
{"mcpServers":{"deckcraft":{"command":"deckcraft-cli",
  "args":["mcp","--automation-read-root","work/deck","--automation-write-root","work/deck/out"]}}}
```
<!-- os:end -->
<!-- os:linux -->
```json
{"mcpServers":{"deckcraft":{"command":"deckcraft-cli",
  "args":["mcp","--automation-read-root","work/deck","--automation-write-root","work/deck/out"]}}}
```
<!-- os:end -->
<!-- os:windows -->
```json
{"mcpServers":{"deckcraft":{"command":"C:\\Users\\YOU\\AppData\\Local\\Programs\\ArtCraft\\DeckCraft\\deckcraft-cli.exe",
  "args":["mcp","--automation-read-root","work/deck","--automation-write-root","work/deck/out"]}}}
```
Replace `YOU` with the account name. An all-users install is under `C:\Program Files\ArtCraft\DeckCraft`.
<!-- os:end -->
Paths outside the roots are refused with ordinary tool errors; a root left out grants none of its access, `--flag=DIR` works, each flag may be repeated (multiple roots per kind), and roots cannot be combined with `--connect`. Giving either root makes plain `mcp` headless; without roots plain `mcp` uses the open window while the launcher's AI agents switch allows it (the window confines to its Preferences › AI Integrations folders) and otherwise follows the closed-app choice in Preferences (`--when-closed launch|headless|error` overrides it). `--headless` always stays without a window.

### Drive a web build from its page
A web build (embedded or standalone) installs `window.deckcraft`; calls are promises over the same methods, so `execute("shape.insert", …)` is exactly the desktop `engine.execute`:
```js
await window.deckcraft.execute("shape.insert", { preset: "roundRect", rect: [100, 100, 240, 120], text: "Hello" });
const doc = await window.deckcraft.docInspect();
const { data } = await window.deckcraft.screenshot();   // base64 PNG
```
A call rejects if the app does not answer within 30 s (`packaging/web/README.md`); the shared craft-libs `web-api` contract also refuses a 65th call waiting at once and releases a call the page gave up on. This is a page-local surface, not a network one — there is no port to connect to.

### Environment and logs
<!-- os:macos -->
- Settings/logs: `~/Library/Application Support/DeckCraft/` (`ui.json`, `prefs.json`, `agents.json`, `logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB; while the launcher's AI agents switch allows agents, `agent-connection.json` and `agent-control.token`); recovery: `…/DeckCraft/Recovery/`.
<!-- os:end -->
<!-- os:linux -->
- Settings/logs: `~/.config/deckcraft/` or `$XDG_CONFIG_HOME/deckcraft/` (`ui.json`, `prefs.json`, `agents.json`, `logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB; agent link: `agent-connection.json`, `agent-control.token`); recovery: `~/.local/share/deckcraft/recovery/` or `$XDG_DATA_HOME/deckcraft/recovery/`.
<!-- os:end -->
<!-- os:windows -->
- Settings/logs: `%APPDATA%\DeckCraft\` (`ui.json`, `prefs.json`, `agents.json`, `logs\deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB; agent link: `agent-connection.json`, `agent-control.token`); recovery: `%APPDATA%\DeckCraft\Recovery\`.
<!-- os:end -->
- `DECKCRAFT_CONTROL_PORT` sets the control port; `DECKCRAFT_CONTROL_TOKEN` / `DECKCRAFT_CONTROL_TOKEN_FILE` supply the control token when the flags are absent; `DECKCRAFT_LANGUAGE` overrides the interface language for a run; `DECKCRAFT_NO_AUDIO=1` plays silently; `DECKCRAFT_NO_PREFS=1` skips preferences (and the agent link); `DECKCRAFT_NO_RECOVERY=1` skips AutoRecover; `DECKCRAFT_DICTIONARIES` adds dictionary folders; `RUST_LOG` sets log levels.

## Working with an AI agent

### Choose the surface
1. **Headless CLI** (`deckcraft-cli run`, `render`, `convert`, `info`, `mcp --headless`) — best for generating decks, batch exports and verification. No window, no GUI state.
2. **MCP stdio** (`deckcraft-cli mcp`) — best when the agent has an MCP client; plain `mcp` goes to the open DeckCraft window while the launcher's AI agents switch allows it and otherwise runs headless, so use the 27 tools when they fit and `run_command`/`batch` for anything they do not wrap, and `inspect_document`/`inspect_slide` before editing. A headless session starts with no document: call `new_presentation` or `open_presentation` first. `batch` stops at the first error unless `keepGoing`, and is capped at 1 000 commands / 64 MiB of results; tools reject unknown argument names rather than guessing. `agent_folders` names the folders the session may open and save in.
3. **Control channel** (`deckcraft --control PORT` with `--control-token-file PATH` or `--control-token TOKEN`) — only when a human and agent must share a live window, or UI-only state (dialogs, selection, screenshots) matters. Always `ui.inspect`/`ui.screenshot` before pointer work; never click blind, and pass the token on every client.
4. **Web page API** (`window.deckcraft`) — only inside a page that already runs the web build; it is the same command authority with a 30 s promise timeout and no network port. Use it to build editor-like web integrations, not to reach a desktop app.

### Prepare inputs
- **Pictures:** PNG, JPEG, WebP, GIF, BMP, TIFF (not SVG, not HEIC; EMF/WMF only when already inside a deck). Pre-render logos and icons to PNG with transparency.
- **Audio/video:** MP3, AAC/M4A, ALAC, WAV, AIFF, CAF, FLAC, Ogg, Opus; H.264/HEVC/VP9/AV1 in MP4/MOV/WebM/MKV. Transcode WMA/WMV first. Keep a deck to a handful of simultaneously playing videos — 16 decoders is the hard cap.
- **Outlines:** a Markdown file with `#` headings, a tab-indented plain-text file, or `.rtf` (`\outlinelevel` paragraphs, falling back to `\li` indent) imports directly (`slide.fromOutline`); UTF-8, UTF-16LE and UTF-16BE BOMs are honoured; footer/date/slide-number placeholders are skipped on export, and `.txt` exports use CRLF.
- **Themes:** `.thmx`, or a `.pptx`/`.potx` whose first master holds the theme and layouts.
- **Legacy decks:** `.ppt`/`.pot`/`.pps` can be opened and converted to `.pptx`/`.deckcraft`; expect `lostSlides` for objects the importer could not find.

### Inspect, repair and convert
<!-- os:macos -->
- `.deckcraft` is a zip: inspect `presentation.json`, `media/<id>` and `chart-parts/<index>` with `unzip -l`/`unzip -p`. Repair damaged media by restoring the member; do not rewrite the JSON unless the schema is understood. Older files with inline chart bytes still load and migrate on save; a manifest over 256 MiB is refused.
<!-- os:end -->
<!-- os:linux -->
- `.deckcraft` is a zip: inspect `presentation.json`, `media/<id>` and `chart-parts/<index>` with `unzip -l`/`unzip -p`. Repair damaged media by restoring the member; do not rewrite the JSON unless the schema is understood. Older files with inline chart bytes still load and migrate on save; a manifest over 256 MiB is refused.
<!-- os:end -->
<!-- os:windows -->
- `.deckcraft` is a zip: inspect `presentation.json`, `media/<id>` and `chart-parts/<index>` with `tar -tf` (list) and `tar -xf` (extract). Repair damaged media by restoring the member; do not rewrite the JSON unless the schema is understood. Older files with inline chart bytes still load and migrate on save; a manifest over 256 MiB is refused.
<!-- os:end -->
- Do **not** hand-edit a `.pptx` zip to "fix" it: use DeckCraft commands and re-export. Unknown PPTX parts are preserved by the writer, but hand-edited XML can break content types or relationships.
- Convert between `.deckcraft`, `.pptx`, `.pdf`, `.txt`/`.md`/`.rtf` and images with `convert`, remembering that `convert` writes only the first slide for PNG/JPEG and uses default PDF options; an opened `.ppt` has to be saved as `.pptx` or `.deckcraft`.
- A chart written back verbatim (over budget) will not respond to chart edits; replace it with a fresh `insert.chart` if the data must be editable.

### Verify exports
- Read the command result: exports return `{path, bytes}` or `{files}`; assert the file exists and its size is plausible. A zero-byte or missing file is a failure even if the process exited 0.
- Re-open the result: `deckcraft-cli info out.pptx` and compare slide count/titles/layouts; `deckcraft-cli render out.pptx --all` and look at the PNGs.
- For PDF, check page count and extracted text; the text layer is selectable but the artwork is raster, and evaluated fields (a slide number) appear as their values.
- For `.pptx` and `.ppsx`, the strongest test is opening it in PowerPoint/Keynote and checking for a repair prompt, animations, media and theme fonts. The project has not tested a real-deck corpus.
- For GIF, verify the `GIF89a` header, dimensions, frame count and delay; transitions/builds are intentionally absent.

### Do not
- Do not insert SVG, HEIC, or EMF/WMF via `insert.picture` and expect them to draw.
- Do not promise `.odp`, macros/VBA, password protection, an `.ppt` writer or MP4 export.
- Do not call `file.close` or `app.quit` on unsaved work; use `app.quit {"save": true}` only after saving explicit paths.
- Do not use `file.save`/`--save` for anything but `.deckcraft`, `.pptx`, `.potx` or `.ppsx`: export-only formats and unknown extensions are refused; use `file.export`/`--export`/`convert`. Give `file.export` a writable extension or an extensionless path with an explicit `format`.
- Do not assume PDF is vector or that a `.pptx` round-trip is lossless.
- Do not rely on font metrics matching PowerPoint exactly; substitute faces change line breaks. Verify visually.
- Do not expose the control channel beyond loopback, and always supply its token (`--control-token`/`--control-token-file`, never in shared files). Do not run untrusted scripts in a page that hosts `window.deckcraft`.
- Do not trust `docs/` where it contradicts the code (command and crate counts, the language list, MCP batch caps, the missing `app.agents` row, the `thaiDist` parameter doc are stale).

## Verification protocol

Alpha software with active auto-updates: the installed build is the truth, and a zero exit code is not proof of a good export.

<!-- os:macos -->
1. **Print the versions and compare with the pin (0.21.0).** `/Applications/DeckCraft.app/Contents/MacOS/DeckCraft --version` must print `deckcraft 0.21.0`, and `/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli --version` must print `deckcraft-cli 0.21.0`. If the app bundle differs, it wins: re-read ids and counts with the CLI that ships in it. If a `deckcraft-cli` on `PATH` differs, it is CLI drift — use the bundle copy (or install the 0.21.0 CLI) before using `deckcraft-cli commands`/`describe` — and say which version you actually drove.
<!-- os:end -->
<!-- os:linux -->
1. **Print the versions and compare with the pin (0.21.0).** `deckcraft --version` must print `deckcraft 0.21.0`; `command -v deckcraft-cli && deckcraft-cli --version` must print `deckcraft-cli 0.21.0`. If the installed app differs, it wins: re-read ids and counts with a CLI that ships with that app. If only a separate CLI copy differs, it is CLI drift: install the 0.21.0 CLI before using `deckcraft-cli commands`/`describe`, and say which version you actually drove.
<!-- os:end -->
<!-- os:windows -->
1. **Print the versions and compare with the pin (0.21.0).** `& $cli --version`, with `$cli` set as under Getting the CLI, must print `deckcraft-cli 0.21.0`; the CLI installed beside `deckcraft.exe` has the app's version. If the installed app differs, it wins: re-read ids and counts with a CLI that ships with that app. If only a separate CLI copy differs, it is CLI drift: install the 0.21.0 CLI before using `deckcraft-cli commands`/`describe`, and say which version you actually drove.
<!-- os:end -->
<!-- os:macos -->
2. **Round-trip a throwaway deck.** In a temp dir: `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`; `deckcraft-cli info probe.deckcraft`; `deckcraft-cli convert probe.deckcraft probe.pptx`; `deckcraft-cli info probe.pptx` and compare slide count, titles and layouts. Never run destructive tests on the only copy of a deck.
<!-- os:end -->
<!-- os:linux -->
2. **Round-trip a throwaway deck.** In a temp dir: `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`; `deckcraft-cli info probe.deckcraft`; `deckcraft-cli convert probe.deckcraft probe.pptx`; `deckcraft-cli info probe.pptx` and compare slide count, titles and layouts. Never run destructive tests on the only copy of a deck.
<!-- os:end -->
<!-- os:windows -->
2. **Round-trip a throwaway deck.** In a temp dir: `& $cli run --cmd 'file.new={}' --cmd 'slide.new={\"title\":\"Probe\"}' --save probe.deckcraft`; `& $cli info probe.deckcraft`; `& $cli convert probe.deckcraft probe.pptx`; `& $cli info probe.pptx` and compare slide count, titles and layouts. Never run destructive tests on the only copy of a deck.
<!-- os:end -->
3. **Spot-check the surface you will drive.** `deckcraft-cli commands FILTER` and `deckcraft-cli describe ID` show the ids and parameter names the installed CLI really accepts; compare them with the tables here before scripting. UI-only commands and pointer/window control need the running desktop app — begin with `ui.inspect` and never click blind; headless MCP accepts only its documented method subset (`references/commands-and-formats.md`).
4. **Save before every export, then check the artefact.** `file.save` is atomic via a hidden `.saving` sibling; exports are ordinary writes. Check existence and non-zero size, PNG dimensions (and alpha when `transparentBackground` was used), PDF page count and selectable text, `.pptx` reopen plus render, GIF `GIF89a` header/dimensions/frame count, RTF re-open as an outline. Record the command lines and options so a failure is reproducible.
5. **Look at the pixels.** `deckcraft-cli render probe.deckcraft --all out/` (or MCP `render_slide`) and inspect the PNGs. Text overflow, missing fonts, blank SVG/EMF pictures and chart scaling are failures the exit code cannot see.
6. **Open the result in the target app.** If PowerPoint or Keynote is available, open the exported `.pptx` and check for a repair prompt, animations, media and theme fonts; if it is not, state that fidelity is unverified instead of claiming parity. Keep the `.deckcraft` master: it preserves chart payloads and other DeckCraft-only constructs and is the safest thing to reopen after a failure.
