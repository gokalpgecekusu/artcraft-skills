# DesignCraft — EPUB, type, alignment and export/print

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 8. Other engine/UI surfaces still current

### EPUB Split Document

| Command | Params / result |
|---|---|
| `document.epubSplit` | `{split?: "off"\|"exportTags"\|{style: name}}` → `{split}` (query with no `split`); stored with the document, survives rename and IDML (`EPubExportPreference`) |
| `file.exportEpub` | adds `split?: "off"\|"exportTags"\|{style: name}` for one export (document setting by default) |
| `style.exportTag` | adds `split?: bool` (paragraph styles only; EPUB-only Export Tagging flag) |

- `off` (default) writes one content file; `exportTags` splits before each paragraph whose style has
  Split Document on; `{style}` splits before each paragraph of that style. Navigation and note links
  point across the files (`crates/epub/src/lib.rs`; `crates/engine/src/cmd/export.rs`).

### Type, notes and variables

| Command | Params / result |
|---|---|
| `story.options` | `{story?, frame?, opticalMargin?: bool, opticalMarginSize?: pt (0.1–1296, default 12)}` → `{stories}`; Story panel; `type.selectionAttrs.storyOptions` mirrors it (`null` where stories differ) |
| `type.para` / paragraph styles | `ignoreOpticalMargin?` opts a paragraph out of the story's hanging punctuation |
| `list.bullets` / `list.numbers` | `{on?: bool}` (default: off when every selected paragraph has the list, else on); applies/strips the default hanging indent (18 pt / −18 pt) |
| `note.convertFromText` | `{author?}` → `{story, id}`; selected text becomes a new note |
| `note.next` / `note.previous` | `{}` → `{story, id, pos}`; caret after the neighbouring note's anchor; unavailable in table cells/footnotes |
| `variables.convertToText` | `{}` — selected variable instances become the text they show on their page |
| `variables.convertAllToText` | `{name}` — every instance of one variable in the document becomes text; the variable stays defined |
| `app.hyphenationDialog` | `{}` — Hyphenation Settings of the selected paragraphs (UI command; connected app only) |
| `app.keepOptionsDialog` / `app.nestedStylesDialog` / `app.grepStylesDialog` | `{}` — the matching Paragraph Style Options sections for the selected paragraphs (UI commands) |

- `anchored.insert {ids, story?, pos?, position?, yOffset?, align?, …}` also takes **text frames**:
  the frame keeps its story, text, styles, corners and appearance, and a cycle in the resulting
  threads is refused before the edit (`crates/engine/src/cmd/anchored.rs` `check_anchored`).
  `anchored.select {story, index}`, `anchored.resize {story?, index?, from, to, content?}` (own-space
  rects; text reflows around it), `anchored.contentTransform {story?, index?, dx?, dy?, scale?}` and
  `anchored.linkCaption {image, caption?|null}` address one anchored object without pointer gestures.
- `spelling.status {}` / `spelling.at {story, at}` / `spelling.ignoreWord {word}` — per-language
  checking (`checked` false means no dictionary, not correct; English built in, others via an
  installed Hunspell dictionary or the settings folder's `dictionaries/`).
- `type.leadingStep {amount?}` — Alt+Up/Down step the selected text's leading by 2 pt (10 pt with
  Cmd/Ctrl), each run from its own resolved leading.
- Document-wide list/footnote/endnote numbering is built once per document version
  (`crates/doc/src/numbering.rs` `NumberStarts`, `Document::number_starts`); use it instead of
  asking per story when creating many stories.

### Alignment, navigation and recent files

| Command | Params / result |
|---|---|
| `selection.key` | `{id}` — makes a selected item (≥ 2 selected) the Align key object; toggling clears it |
| `object.align` | `{edge, to?: selection\|keyObject\|margins\|page\|spread, ids?}`; `to` defaults to `keyObject` while a key object is set |
| `view.goBack` / `view.goForward` | `{}` (UI, `Cmd+PageUp`/`Cmd+PageDown`) — retrace page jumps at the current zoom (`crates/ui-egui/src/page_history.rs`) |
| `view.linkBadge` | `{}` (UI) — Show/Hide Link Badge in View › Extras; control `ui.set {linkBadge}`, MCP `ui_set` |
| `view.storyEditorParagraphMarks` | `{}` (UI) — Show/Hide Paragraph Break Marks in the Story Editor |
| `file.openRecent` | `{index}` (engine) — open an entry from File › Open Recent |
| `app.openRecent` | `{index}` (UI) — the same with an alert when the file can't be opened |
| `prefs.set` | `recentFilesMax?: 0–100` (default 20) trims/extends the recent list; `saveFormat?`, `rtlFeatures?` |

### Export and print changes

- `file.exportPdf` adds `created?: int (Unix seconds)` for reproducible output (default: now), and
  `output: {conversion: none|destination|preserveNumbers, …}` — convert to a loaded CMYK destination
  profile (it becomes the PDF/X output intent and blending space) or to sRGB IEC61966-2.1 (Screen and
  Email preset; placed PDF/SVG keeps its own colours; PDF/X warns and omits the sRGB destination).
- `file.exportPng` / `file.exportJpeg` write one numbered file per page or spread at 72–1200 ppi
  (JPEG adds `quality` 1–100 and CMYK via the working space; PNG adds `transparent`); no `path`
  returns base64 `images`. `file.flattenerPreview {}` lists the regions/objects the export
  flattener rasterises per spread.
<!-- os:macos -->
- `file.print` adds `duplex`, `media` (a `file.printerMedia` key) and CUPS `driverOptions` (via
  `file.printerOptions`); `file.printBooklet` adds `paper`, `orientation` and `print` (printer
  instead of a PDF, Automatic flip by orientation).
<!-- os:end -->
<!-- os:linux -->
- `file.print` adds `duplex`, `media` (a `file.printerMedia` key) and CUPS `driverOptions` (via
  `file.printerOptions`); `file.printBooklet` adds `paper`, `orientation` and `print` (printer
  instead of a PDF, Automatic flip by orientation).
<!-- os:end -->
<!-- os:windows -->
- `file.print` adds `duplex`; `file.printBooklet` adds `paper`, `orientation` and `print` (printer
  instead of a PDF, Automatic flip by orientation). `file.printerOptions` returns no options on
  Windows, `driverOptions` is refused, and `file.printerMedia` does not exist there.
<!-- os:end -->
- `file.print` adds `created?: int` too.
- `file.exportPdf` with `standard: "x4"` and `designcraft-cli validate-pdf` report fonts that
  draw visible text without an embedded font program, including inside placed PDF forms; invisible
  (render mode 3) text is exempt. Nothing embeds, substitutes or outlines those fonts automatically
  (`docs/gaps.md` §28).
- Hyperlink rectangles for text inside anchored frames are found as well
  (`crates/pdf/src/links.rs` `source_rects`).
- Compress Images also compresses greyscale images coloured by a swatch, as a grey JPEG
  (`crates/pdf/src/export/graphics.rs`, `crates/pdf/src/export.rs` `CoverageImage::jpeg`).
- The Export PDF dialog keeps live transparency for a non-X-1a preset until a flattener is chosen
  explicitly; a saved preset that predates that flag is migrated on load
  (`crates/ui-egui/src/state.rs` `PdfExportSettings`, `crates/ui-egui/src/prefs.rs`).
