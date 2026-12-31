# DesignCraft — Shortcuts and sample command recipes

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 9. Shortcut import (`window.importShortcuts`)

Source: `crates/ui-egui/src/shortcut_import.rs`; UI command entry in
`crates/ui-egui/src/menus.rs`; `docs/file-format-parity.md` keyboard row.

```text
window.importShortcuts {path | text}
  → {set, imported, changed, conflictsCleared, skipped, unmatched,
     unmatchedWithoutShortcut, unreadable}
```

- Input is a set saved by InDesign's Keyboard Shortcuts ▸ **Show Set**: `.txt`, UTF-8 (BOM
  accepted) or UTF-16 (BOM or zero-byte pattern), Windows (`Shift+Ctrl+S`) or Mac (`⇧⌘S`) key names,
  at most 8 MiB (`MAX_BYTES`). Lines are `<item> --- <context>: <keys>, <context>: <keys>` or
  `[none defined]`.
- Matching: menu path + label first, then engine menu placement, then a unique label. Only the
  **Default** context applies; a type/text command with no Default entry takes its **Text** entry.
  A matched command takes the set's shortcut (or loses its own when the set says `[none defined]`);
  commands holding a key the set takes lose theirs and appear in `conflictsCleared`. When two items
  want the same keys, the later one wins and the earlier is listed in `skipped` with `takenBy`.
- `changed` lists `{id, label, item, from, to}`. `unmatched` lists `{item, keys, reason?}`; tool
  items that cannot change are marked `reason: "tool keys are fixed"`. `unreadable` lists
  unreadable key strings with a reason. `imported` counts applied decisions.
- Limitations: no `.indk` files, no non-Default contexts, no Control-key chords (macOS Control is
  not a command modifier here), no writing/exporting a set. It is a UI command: headless MCP errors;
  use the connected app (`designcraft-cli app window.importShortcuts …` or MCP connected `execute`).
- Reset everything with `window.resetShortcuts {}`; set one command with
  `window.setShortcut {id, shortcut: "Cmd+Alt+J" | "" | null}` → `{shortcut, conflicts}`.

## 10. Sample commands that create or change content

| Command | Params (from the command registry) |
|---|---|
| `file.new` | `{preset?, intent?, units?, width?, height?, pages?, startPage?, facingPages?, binding?: leftToRight\|rightToLeft, columns?, gutter?, margins?, bleed?, slug?, title?, primaryTextFrame?}` — new documents get `[Basic Paragraph]` hyphenation defaults (capitalized/last word/across column off); a negative gutter is clamped to 0; a misspelt binding is refused |
| `file.newSample` | `{}` — multi-page magazine (`crates/engine/src/sample.rs`) |
| `frame.create` | `{spread?, rect: [x0,y0,x1,y1], shape?, content?, sides?, starInset?, text?, caret?, vertical?}` → `{id, story?}` |
| `text.thread` | `{from?, to?, rect?, spread?, autoflow?}` → `{story, from, to, overset, pagesAdded}`; autoflow fills the following pages before adding pages |
| `file.place` | `{path\|base64, name?, frame?, spread?, x?, y?, width?, height?, pdfPage?, pdfCrop?, loadCursor?, layoutPage?, page?, rect?, autoflow?, removeStyles?, styleMap?, styleConflicts?, link?}` — text files and `.xlsx` flow into frames/tables; with a line or open path selected it creates its own graphic frame and leaves the line alone |
| `object.layerOptions` / `object.pdfLayers` | see §7 |
| `document.epubSplit` / `file.exportEpub` | see §8 |
| `file.exportPdf` | `{path?, pages?, flatten?, spreads?, fullScreen?, bookmarksPanel?, pageLayout?, view?, advanceSeconds?, bleed?, marks?, standard?: "none"\|"x4"\|"x1a"\|"a2b", compressImages?, compression?, output?, tagged?, media?, title?, author?, created?}` → `{path, bytes, pages, warnings}` |
| `file.exportPng` / `file.exportJpeg` | `{path?, pages?, spreads?, ppi?: 72..=1200 (300), colorSpace?: rgb\|gray (rgb) / rgb\|cmyk\|gray, transparent? (PNG), bleed?, quality?: 1..=100 (85, JPEG)}` → `{files: [{path, page, pages, bytes, width, height}], pages, warnings}` (no path: base64 `images`) |
| `file.exportEpub` / `file.exportFixedEpub` | `{path?, title?, author?, language?, identifier?, coverImage?, tocTitle?, cover?, embedFonts?, split?, fixedLayout?}` / `{path?, title?, author?, language?}` |
| `file.exportPptx` / `file.exportHtml` | `{path?, pages?, lineBreaks?: keep\|reflow, rasterize?, embedFonts?, title?, author?}` / `{path?, title?, language?}` |
| `file.exportIdml` | `{path?, embedImages? (default true)}` — also `file.exportText`, `file.exportXml`, `file.printBooklet`, `file.print` |
| `file.save` / `file.saveAs` / `file.saveACopy` | `{path?, allowLoss?}` / `{path, allowLoss?}` / `{path, embedLinks?, allowLoss?}` — `.idml` paths write IDML (§7) |
| `file.idmlLosses` | `{}` → `{editorialNotes, endnotes}` |
| `links.relink` / `links.relinkFolder` / `links.relinkFiles` | `{asset\|story, path}` / `{dir?, extension?, assets?, missingOnly?}` → `{relinked, notFound}` / `{files: [{name, base64, path?}], asset?}` → `{relinked, notFound, ambiguous, failed, unused}` |
| `object.qrCode` | `{type?: url\|text\|sms\|email\|vcard, content, …, color?, rect?, spread?}` → `{id, content}` |
| `math.insert` / `math.svg` | `{latex, size?, x?, y?, spread?}` / `{latex, size?}` → `{svg, width, height}` |
| `color.extractTheme` → `swatch.addColorTheme` | `{id?}` → up to five colours from a placed raster / `{colors, name?}` |
| `data.source.select` → `data.merge` | link CSV/TSV/xlsx, then merge into a new document; a merge is capped at 1,000,000 pages (`crates/engine/src/cmd/datamerge.rs`) |
| `font.reload` | `{}` — re-read fonts installed, edited or removed while running |
| `file.package` | `{dir, idml?: true, pdf?: false, instructions?}` → `{dir, files, report}`; copies the loaded bytes and reports a lost placed-PDF layer choice |
| `layout.pages.delete` | `{pages: [0-based indices]}` → `{deleted}`; refuses every page and an index past the end |
| `layout.pages.applyParent` | `{pages: [0-based indices], parent: id\|"A-Parent"\|"A"\|null}` → `{applied}` |
| `preflight.run` | `{minPpi?, inkLimit?}` → `{issues: [{severity, kind, message, item?, page?}]}`; kinds include `overset`, `unplacedStory`, `missingFont`, `missingFontStyle`, `missingGlyphs`, `missingLink`, `lowResolution`, `rgbColor`, `emptyText`, `unsupportedGraphicLayers`, `unsupportedTypography`, `whiteOverprint`, `hyphenationUnavailable`, `inkLimit` |
| `links.list` | `{}` → placed graphics then linked text files; the panel's worker keeps the statuses current, the command reads them now |
| `file.close` | `{index?}` — closes **without asking** and discards recovery data; the UI's Close asks |

Ground truth for params: `designcraft-cli describe <command-id>` — the `params` field is the
command's own documentation string (`crates/engine/src/cmd.rs` `CommandSpec.params`); the
automation boundaries validate keys against it (`crates/engine/src/cmd/params.rs`).
