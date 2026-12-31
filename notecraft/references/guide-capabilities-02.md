# notecraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Writing and page content

* Block-based editing in the page's finished look, with autosave through a temporary file and a
  rename (a page file that is a link is written in place); pages over 50 MB and attachments over
  512 MB are refused (`README.md`;
  `crates/store/src/page.rs` `MAX_PAGE_BYTES`, `assets.rs` `MAX_ASSET_BYTES`).
* Headings, paragraphs, bold/italic/underline/strikethrough, links, quotes, lists, task boxes,
  code blocks, tables with cell editing/merge/shading, inline images and file attachments
  (`crates/formats/src/markdown.rs`, `html.rs`; `docs/feature-parity.md`). Lists take **22 named
  bullet styles and 8 numbering styles** (decimal, alpha and Roman, plain or parenthesised),
  stored by style name (`crates/formats/src/list_style.rs` `BULLETS`, `NUMBERINGS`).
* **Several lines in a table cell**: Enter or Alt+Enter starts a new line in the cell, and pasted
  lines stay lines of that cell; a pasted list or picture goes under the table, with everything
  after it. On disk the break is `<br>` (`crates/ui-egui/src/pageedit.rs` `inline_paste_spans`;
  `docs/gaps.md`).
* **12 built-in tags** (To Do, Important, Question, Remember, Definition, Highlight, Contact,
  Address, Phone, Website, Idea, Critical) stored as plain text plus custom tags
  (`crates/model/src/tag.rs` `Tag::ALL`).
* **15 kinds of paper** behind a page: none; four ruled spacings (narrow, college, standard,
  wide); four grid sizes; three dot sizes plus triangle dots; and NoteCraft's own ruled and
  squares, each with a paper colour and a rule-line colour (`page.paper`;
  `crates/ui-egui/src/ribbon.rs` `RuleLines`). A page with no paper of its own is plain;
  `page.paper paper=none` writes `none` into the page, while an empty value clears it
  (`crates/store/src/page.rs`).
* TeX equations rendered natively (a KaTeX-style subset through RaTeX), Mermaid diagrams rendered
  in the page, and a code/source view of every file the page owns (`crates/math/`,
  `crates/diagram/`; `docs/feature-parity.md`).
* **Inline calculator** — typing a sum and `=` at the end of an ordinary paragraph, then Space or
  Enter, writes the answer after the `=`: `+ - * / ^` (also `×`, `÷`, `−`), brackets, postfix `%`,
  `sqrt sin cos tan log ln abs round`, `pi` and `e`, in radians to 10 significant digits; one
  Undo takes the answer back. Headings, lists, quotes, tables, code and equations never trigger
  it, and plain numbers or non-finite sums give nothing (`crates/math/src/calc.rs`,
  `crates/ui-egui/src/pageedit/calculator.rs`).
* **Text styles and presets**: Home > Styles > More Styles > Edit Styles edits the 11 text styles
  (Page Title, Headings 1–6, Citation, Quote, Code, Normal), with built-in `Default` and
  `Classic` (id `onenote`) presets plus user-saved ones, applied globally or to the active notebook; the choice
  lives in settings (`style_presets`, `style_preset`, `style_overrides`) and per-notebook
  overrides in the notebook's `_node.toml` — there is no engine command for it
  (`crates/model/src/styles.rs`, `crates/ui-egui/src/editstyles.rs`,
  `crates/store/src/settings.rs`, `crates/store/src/ops.rs`).
* Ink with five nibs, pressure from a pen on Windows (a finger or mouse writes at full pressure),
  solid, dashed or dotted lines, shapes, lasso, replay,
  Ink to Text/Math on this computer; ink is stored as `ink.svg` with `nc:dabs` readings, and a
  dashed or dotted stroke adds `nc:line`. On a touch screen a second finger within half a second
  of a lone finger that draws, erases, drags a shape or loops a lasso takes that just-started work
  back and both fingers scroll; held ink that was moved and Draw > Select are left alone
  (`crates/ui-egui/src/touch.rs`; `docs/gaps.md`; checked with recorded event sequences, not yet
  on a pen tablet or a Windows touch device). A **pencil case** (Draw > Pencil Case) holds at most 48
  pens, shapes, erasers and commands over the page. `ink.pencil_case` sets its contents, whether
  it is out, where it stands and whether it folds after a tool is chosen (all parameters
  optional). Contents are `pen=<kind:#rrggbb:tenths[:dashed|dotted]>`, `shape=<id>`,
  `eraser=<id>` or `command=<id>` joined by `|`. Shape ids are `line`, `arrow`, `rectangle`,
  `rounded-rectangle`, `square`, `ellipse`, `circle`, `diamond`, `triangle`, `star`,
  `double-arrow`, `parallelogram`, `trapezoid`, `pentagon`, `hexagon`, `octagon`, `axes`,
  `axes-3d`, `cube`, `cuboid`, `cylinder`, `cone`, `sphere`, `triangular-prism`,
  `triangular-pyramid` and `square-pyramid`. The last 16 are offered only through the case.
  The first nine rack pens answer `Alt+1` to `Alt+9` and `Alt+0` returns to typing (`crates/ink/src/shapes.rs`,
  `crates/formats/src/ink.rs`, `crates/ui-egui/src/pencil_case.rs`,
  `crates/ui-egui/src/ribbon.rs`; `docs/gaps.md`).
* **A drawing over 16 MiB or 20,000 strokes cannot be saved**: the page keeps its last saved ink,
  and the desktop window shows an `ink-too-large` dialog and keeps a recovery copy in
  `ink-recovery` beside the settings file (no password; none for a protected section). While the
  ink is unsaved, `engine.execute` refuses commands other than `export.*` and `app.quit` does not
  close the window; `ui.dialog.close` closes the dialog and leaves the ink unsaved
  (`crates/ink/src/svg.rs` `MAX_BYTES`, `crates/ui-egui/src/app/ink_recovery.rs`; `docs/gaps.md`).
* Right-to-left text with per-page, per-line and per-run direction; a line that mixes the two
  directions is laid out by the Unicode algorithm, so a number inside Arabic keeps its digits in
  order, while the window itself is not mirrored (`crates/formats/src/render.rs`; `docs/gaps.md`
  "Right-to-left text works").
* **12 themes** (light and dark × six accents: default, red, green, yellow, blue, gray), with
  contrast checked by a test (`crates/ui-egui/src/theme.rs` `Theme::all`, `Accent::ALL`). The
  purple accent is retired, so `ui.theme accent=purple` fails.
* Pasting reads clipboard HTML before plain text, so headings, marks, links, lists and tables
  survive a paste, and a clipboard picture becomes a file beside the page (over 20,000 px a side
  or 64,000,000 pixels is refused); plain text that is
  written in Markdown (headings, lists, quotes, code fences, GFM tables) is read as Markdown
  too — a tab between cells is never Markdown (spreadsheet rows still arrive as a table), and a
  lone `# ` line counts as a heading only when a blank line follows it, or once other Markdown
  marks are present — while Paste > Keep text only pastes the text as it is; in a paste of
  several lines, a line starting `[ ]`, `[x]` or a ballot box is a to-do, and copied list lines
  keep their marks; RTF and copied file
  lists are not read (`crates/ui-egui/src/clipboard.rs`, `crates/ui-egui/src/pageedit.rs`
  `pasted`, `crates/formats/src/pasted_text.rs`; `docs/gaps.md`).
* Search across every page of every open notebook, tag search across scopes, optional spoken-word
  search in approved transcripts (`search.query`, `tags.find`, `search.spoken`;
  `crates/store/src/search.rs`, `spoken.rs`).
* Page versions and a notebook recycle bin with restore and purge (`page.versions`,
  `page.version.restore`, `recycle.*`; `crates/store/src/recycle.rs`).
* Backups: automatic or on demand, whole-notebook copies with retention (`backup.*`;
  `crates/store/src/backup.rs`).
* OCR of printed text in pictures and ink with local `ocrs` models, used for search and copying;
  alt text can be written per picture (**partial**: needs model files, handwriting is read less
  reliably, and a picture over 64,000,000 pixels is not read; `ocr.refresh`, `ocr.text`,
  `alt.set`; `crates/ocr/`).
* Optional **voice** feature for local reviewed dictation (**partial**: the desktop packages are
  built with the microphone path in, a plain `cargo build` has none, and recognition plus device
  behaviour are unverified; `voice.*`, `Cargo.toml` feature `voice`, `crates/voice-core/`,
  `crates/voice-runtime/`; `docs/gaps.md`).

### Import, export, print

* **Imports OneNote** (**implemented with gaps**): `.one` section files, `.onetoc2` colour
  metadata and `.onepkg` packages (LZX/MSZIP cabinets), preserving sections, pages, sub-pages,
  pictures, attachments, some tags and ink; a picture or file the store refuses is counted as
  missing data rather than reported as carried; from the window or `notecraft-cli import onenote`
  (`crates/onenote/`, `crates/import/`; `docs/gaps.md`). Heading, quote and code styles come
  over, as do bold, italic, underline, strikethrough, font, size, colour and highlight
  (`crates/import/tests/styles_import.rs`).
* **Imports Joplin** `.jex` archives: notebooks → notebooks, folders → sections, notes → pages,
  resources → `assets/`. Only regular tar entries are read, so a symlink or hardlink entry in an
  archive from elsewhere is skipped, never followed, and the source is only read. The report names
  each skipped item: folders nested more than 64 deep are left out, a notebook that fails does not
  stop the others, and folders in a parent cycle become top-level notebooks
  (`crates/import/src/joplin.rs`; `notecraft-cli import joplin --help`).
* **Imports Obsidian vaults**: `notecraft-cli import obsidian VAULT` (or File > Open > Import
  Obsidian vault) makes the vault one notebook named after its folder: a folder of notes becomes
  a section, a folder of folders a section group, each note a page, and loose notes in a folder
  that also has folders go in a section named Notes. `[[Wikilinks]]` become links to the other
  page, embedded or linked pictures and files are copied into the page's `assets/` folder,
  front matter and `%%comments%%` are left out, hidden folders (such as `.obsidian` and
  `.trash`) are skipped, and files a note names that are not in the vault are listed in
  `missing-files.txt` in the notebook; the vault is only read. Folders nested more than 64 deep
  are left out and named in the report
  (`crates/import/src/obsidian.rs`; `notecraft-cli import obsidian --help`).
* **Imports images and files**: PNG, JPEG, GIF and WebP; JPEG XL is decoded, never written
  (`Cargo.toml` `image`, `jxl-oxide`; `docs/gaps.md`).
* **Printouts**: PDF pages rasterised natively with `hayro`; Office documents go through
  LibreOffice to PDF first (`docs/printout-behavior.md`, `crates/ui-egui/src/printout.rs`).
* **Portable export**: File > Export / Share / Send Page prepares a reviewed export in the
  original HTML/CMGFM formats with metadata, ink and attachments, then writes a new folder
  (browser hosts get a ZIP). Limits: 4096 files, 256 MiB, depth 64; `.notecraft`, VCS records and
  symlinks are excluded (`docs/portable-export.md`; `crates/store/src/export.rs`
  `MAX_FILES`/`MAX_BYTES`/`MAX_DEPTH`; `export.prepare`, `export.write`, `export.cancel`).
* **Print / PDF**: File > Print (Ctrl+P) previews the page or section, prints via CUPS on macOS
  and Linux or the Windows print system, and saves a **raster PDF at 200 dpi** (≤400 sheets)
  (`crates/ui-egui/src/print/mod.rs` `DPI`, `MAX_SHEETS`; `docs/feature-parity.md`).
* **Print to NoteCraft** (**partial**: built but never tried with a real printer). A PDF printed
  to NoteCraft, or dropped into `send-to-notecraft` beside the settings file, becomes a printout
  on a page, placed where File > Options says (ask by default, or the current page, a new page in
  the section, a chosen section). The printer comes from the Windows setup, the macOS PDF-menu
  entry, or the Linux deb/rpm CUPS backend
  (`docs/how-to/add-pictures-and-files.md` "Print to NoteCraft"; `crates/ui-egui/src/send_to.rs`).
* Insert > Spreadsheet puts a table on the page even when GridCraft is not installed (and says
  why); tables export to CSV for GridCraft; pictures use "Save picture as...", drawings export
  SVG (`crates/ui-egui/src/gridcraft.rs`; `docs/feature-parity.md`).

### Platform, languages, themes

* Release assets for **Windows x64** (MSI/portable), **Linux x64 and aarch64**
  (deb/rpm/AppImage/flatpak/pkg.tar.zst/tar.gz), **macOS** (aarch64/x86_64 DMG and CLI zip),
  **Android arm64** (APK) and **FreeBSD x86_64** (portable tar.gz,
  `packaging/freebsd/package.sh`), and a browser WASM demo runs at notecraft.cloud/demo
  (`README.md` "Downloads"; `.github/workflows/nightly-release.yml`; `android/`).
* The browser build comes from a patch pipeline outside the workspace (`.github/web-build/`,
  `docs/gaps.md`), not an in-tree wasm target; the demo keeps files only in the tab.
* **Interface languages**: 22 translated locales (ar, de, es, fa, fi, fr, he, hi, hu, it, ja, ka, ko,
  nl, pl, pt-BR, ru, sv, tr, uk, ur, zh) plus English,
  so `i18n/` holds 23 `.tsv` catalogs (`crates/ui-egui/src/i18n.rs` `EMBEDDED`, `OFFERED`); the
  Automatic choice shows the system language it stands for (`crates/ui-egui/src/language_flag.rs`).
  Georgian has its own face, `NotoSansGeorgian.ttf` (`crates/text/src/lib.rs`).
