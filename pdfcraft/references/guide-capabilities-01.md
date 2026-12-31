# pdfcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

Unless a bullet says **partial**, the path is wired into the UI and/or the CLI.
<!-- os:macos -->
If your installed version differs, run the bundle's `Contents/MacOS/PdfCraft --version` and `pdfcraft-cli tools` before trusting flags or tool names.
<!-- os:end -->
<!-- os:windows -->
If your installed version differs, read `ProductVersion` of `pdfcraft.exe` and run `pdfcraft-cli tools` before trusting flags or tool names.
<!-- os:end -->
<!-- os:linux -->
If your installed version differs, run `pdfcraft --version` and `pdfcraft-cli tools` before trusting flags or tool names.
<!-- os:end -->
Tool names live in `crates/automation/src/tools.rs`; command ids in `crates/engine/src/commands.rs`; UI panels and dialogs are under `crates/ui-egui/src`.

### Automation surface at a glance

| Surface | Count |
|---|---|
| Automation tools (`crates/automation/src/tools.rs`) | **217** (217 top-level `t(` declarations) |
| Command registry (`crates/engine/src/commands.rs` `COMMANDS`) | **235** |
| Tools carrying a command id (`ToolDef::command`) | 104 tools, 77 distinct ids, 75 of them registry entries |
| Commands with no headless tool | **160 of 235** |
| CLI subcommands (`apps/pdfcraft-cli/src/main.rs`) | **14 documented** + internal `check-one`; **36** `--flag` names |
| UI control methods (`crates/ui-egui/src/control.rs`, `crates/ui-egui/src/control/requests.rs`, framework) | **25 names/families**: 12 app + 13 framework |
| Launch view/preference keys (`PdfCraftApp::set_option`) | **62** |
| Interface languages | no in-tree count; catalogs from the pinned `craft-i18n` |
| All tools catalogue (`crates/engine/src/catalog.rs`) | **152 entries** in **23 groups**, **29 sections**; **20** entries and 5 whole groups are planned |
| MCP tools | the same **217**, or 17 entries under `--compact` (15 core + `tool_search` + `tool_call`) |
| MCP resources | 4 URI templates + 2 list resources; 16 MiB request-line cap |
| Convertible input extensions (`CONVERTIBLE`, `crates/create/src/lib.rs`) | **13** |
| Office import extensions (`OFFICE_EXTENSIONS`, `crates/create/src/office.rs`) | **28** (Word/Excel/PowerPoint/OpenDocument/RTF) through an installed LibreOffice |
| Office export targets (`OfficeFormat::from_extension`, `crates/engine/src/compare.rs`) | **5** kinds / 7 extensions (`docx`, `pptx`, `html`/`htm`, `rtf`, `md`/`markdown`) |
| Form-data extensions (`crates/xfdf/src/lib.rs`) | **8** extensions → 6 formats |
| Redaction patterns (`crates/redact/src/patterns.rs`) | **6** (phone, email, credit card, SSN, date, IBAN) + a custom `regex` with checksum `validate` |
| Page-image export formats | **3** (png, jpeg, tiff; `pdfcraft-cli render` also writes `.pam`) |
| Print paper presets (`PAPERS`, `crates/print/src/settings.rs`) | **23** |

`pdfcraft-cli tools` is the live capability contract; read `references/automation-tools.md` when you need an exact tool name, title or hint — it mirrors the 217-tool table. Every tool has a JSON Schema, read-only or destructive hints and an optional registry command id. Repo docs lag badly: `docs/target-app-parity.md` and `docs/ui-parity.md` still say "141 automation tools" and "184 registered commands", and `README.md` still says "no office-document-to-PDF" (real: **217** tools / **235** registered commands; Office import exists).

### Reading, navigation and text
- Tiled CPU rendering with single, continuous, two-up and two-page layouts, rotation, full screen, Read mode, light/dark/system themes and per-tab history. Optional gapless page display and an independent thumbnail slider. Full screen plays a page's transition (`/Trans`) and advances on its display time (`/Dur`) (`crates/ui-egui/src/canvas/presenter.rs`).
- **Page, zoom and rotation commands:** page commands `view.first_page`/`last_page`/`next_page`/`previous_page` (⌘⇧↑/⌘⇧↓/⌘→/⌘←), zoom `view.zoom.in`/`out`/`page_level`/`actual_size`/`fit_width` (⌘+ / ⌘− / ⌘0 / ⌘1 / ⌘2), view rotation (⌘⇧+/⌘⇧−) and **rulers** (`view.rulers`, ⌘R; `crates/engine/src/commands.rs`, `crates/ui-egui/src/app/control.rs`). **Full screen with menu bar** is `view.full_screen_with_menu_bar` (F11; the spec sets `shortcut_on_mac: false`, so macOS keeps ⌃⌘F).
- **Split view:** the current document in two panes, to the right or below, or any tab split from its tab menu (`view.split`, ⌘\; `crates/ui-egui/src/panes.rs`). One document can show in both panes with shared edits and undo but independent scroll, zoom and selection.
- Documents that hide their own chrome (`/HideToolbar`, `/HideMenubar`, `/HideWindowUI`, ISO 32000-2 Table 147) open that way; `view.toggle_interface` (F8) brings the interface back for that tab (`crates/ui-egui/src/viewer_prefs.rs`).
- Reading-order text extraction (columns, RTL runs, vertical CJK), find-as-you-type, text selection and permission-aware copy. `pdfcraft-cli text` refuses text from a document that forbids copying unless the owner password is supplied.
- Bookmarks (nested, searchable, with colour and bold/italic), page thumbnails, page labels, transitions, word/character counts, layers, attachments, reading colours and the document's initial view. The bookmark tree exports to and imports from JSON (`bookmark_export`, `bookmark_import`; `crates/organize/src/outline_io.rs`) and copies from another document by page number (`bookmark_copy`). `bookmark_suggest` proposes an outline for the whole document — tagged headings (H, H1–H6, source `structure`) or, failing that, headings inferred from text layout (source `layout`), levelled by size, with captions like "Figure 3" left out; it changes nothing and its output feeds `bookmark_import` (`crates/engine/src/suggest_outline.rs`, `crates/automation/src/tools.rs`). It is **headless-only** — no registry command and no catalogue entry — reads at most 5000 pages and 10 000 headings, and needs the copy permission because it returns text.
- **Portfolios:** a PDF portfolio opens its `/D` document first and shows its file list in the tab, in place of the cover sheet; `/View /H` keeps the list hidden (`crates/ui-egui/src/app/files.rs`). `doc_info` reports `portfolio.initial` (the presented attachment's name) and `portfolio.view`; the attachments themselves are still not extractable by any tool.
- Open parameters: a path such as `manual.pdf#page=12`, `#nameddest=Intro` or `#Intro` opens the file and applies the destination; other Adobe parameters are ignored (`crates/engine/src/open_parameters.rs`; `doc_open` reports `destination` and `warnings` for form scripts that failed on open, `crates/automation/src/documents.rs`).
- Reopening a file can restore the page, zoom and page display it was last shown with (desktop only, 100 files; `crates/ui-egui/src/persist/last_view.rs`).
- PDF 1.0–2.0, repair of damaged files with the repairs reported. Whole-file operation: no lazy disk read yet.

### Page organization, combine, split, create
- Rotate, reverse, delete, move, duplicate, replace, extract, insert blank/file pages, crop/boxes, page labels, transitions. Page copy/cut/paste exist only as commands.
- A **Page tools menu** in the Pages panel (`crates/ui-egui/src/canvas/page_tools.rs`).
- Combine with one bookmark per file, carrying links, named destinations, form fields, layer defaults, attachments and nested bookmarks; split by page count, before pages, top-level bookmarks or maximum size. `insert_file_pages` merges the source's catalog attachments into the destination, renaming duplicate name-tree keys as Combine Files does (`crates/organize/src/import.rs`).
- Create PDFs from blank pages, images (PNG/JPEG/TIFF including multi-page and BigTIFF, GIF, BMP, JPEG 2000, PCX) and `.txt`/`.text` — 13 extensions (`CONVERTIBLE`, `crates/create/src/lib.rs`); **partial** for text: WinAnsi plus Latin/Greek/Cyrillic the bundled Inter face covers, while CJK, Arabic, Hebrew and Indic text is refused (`crates/create/src/text_font.rs`, `crates/fonts/src/craft.rs`).
- **Office import:** 28 Word/Excel/PowerPoint/OpenDocument/RTF extensions convert to PDF through an installed LibreOffice (`OFFICE_EXTENSIONS`, `crates/create/src/office.rs`). File ▸ Open converts in a background worker; `doc_combine` and `doc_create_multiple` convert headlessly. `doc_open` still opens PDFs only, and the GUI's Combine, Insert Pages and Create Multiple refuse an Office file on the frame thread. **Partial:** no HTML, web-page, PostScript or EPS import; the converter needs LibreOffice and its `soffice` process is not network-sandboxed (gap 8, `docs/gaps.md`).
- Compare two documents: text diff plus optional visual-region diff, PDF report, or differences added as comments. The engine has page-scoped calls (`compare_pages`, `compare_report_of`, `mark_differences_of` in `crates/engine/src/compare.rs`) that no tool argument exposes yet. **Partial:** no filters for images/annotations/formatting, no page ranges, no scanned-document support.
- Action Wizard: list built-in actions/steps and run an action or a custom step list over many files. No action creation UI.

### Comments, bookmarks, forms, layers, attachments
- **20** `comment_add` types; replies, review status, locking and summarization; flattening is `doc_flatten`. Comment threads resolve through each reply's `/IRT`; `comment_list` reports per-reply status and the displayed rectangle; `comment_*` refuse a shared `id`. Comments copy between documents as XFDF (`comments_copy`/`comments_paste`) and a pop-up can be opened, closed or moved (`comment_popup`). Comment drawing, selection and nudging are the framework's annotate tool (`crates/ui-egui/src/tools/comments/tool.rs`), with named colour rows and recent custom colours (`crates/ui-egui/src/tools/comments/colours.rs`).
- Custom stamps can carry a fill-in `line` under the picture with `{name}`, `{date}` and `{time}`, as a dynamic stamp (`stamp_custom`'s `line` argument); a stamp is placed at the clicked point even on zoomed or offset pages.
- AcroForm listing, filling with regenerated appearances, field creation, properties, tab order, calculations and field JavaScript, automatic detection, data import/export; dotted field names create parent hierarchies. `form_focus` runs a field's enter/exit scripts and `js_event` runs a widget's pointer/focus scripts. With NeedAppearances, check boxes and radio buttons draw their `/MK` caption. A focused field is edited in place through the framework text editor (caret, selection and IME honour `/MK /R`, page rotation and view), with a calendar popover for date fields and a popup list for choices (`crates/ui-egui/src/tools/forms_ui/{editor,calendar,choice_list}.rs`).
- **XFA:** prototypes (`use`/`usehref`) are resolved before parsing, a subform without a height is as tall as its content, flowed rows and subform sets lay out as their container says, a table row starts at its minimum height and splits at page breaks, a master-page field keeps its own value per page, a linked picture is drawn from the `XFAImages` name tree, a dynamic form runs all opening scripts and lays out once, and XFA 3.3 template properties are readable from scripts (`crates/xfa/src/{proto,traverse,linked_images}.rs`, `crates/js/src/xfa/props.rs`). **Partial:** full XFA layout, scripting and flattening remain incomplete; `xfa_to_static` flattens a form to a static one and drops its scripts.
- Form calculation order with `reads`/`issues` and set/move/`fix`; text-field tables 1–100 × 1–50 with per-column name patterns. `form_calculation_order fix=true` cannot repair a formula `cycle`; a formula has to change. Date/time parsing takes a two-digit year below 50 as 20xx and the rest as 19xx, per field (`crates/forms/src/af/format.rs`).
- Document-level attachments can be added, deleted and have their description edited (`attachment_add`, `attachment_delete`, `attachment_edit`); an attachment row opens on a double-click and has a right-click menu. Still **no tool extracts an attachment**.
- Layers: `layer_set` is a view setting — `page_render` draws with it, the file never changes. Fill & Sign without prepared fields.
- **3D models:** `model_add` embeds a U3D or PRC file (recognised by its first bytes) as a 3D annotation in a rectangle, with a poster taken from a PDF page or an image; `model_render` draws a page's **PRC** model to PNG with headlight shading and can choose a named view or orbit/turn/zoom/pan it (`crates/prc-render/src/nav/`). **Partial:** U3D cannot be drawn, and no tool reads a model's measurements or activates it in a viewer.
- Links, JavaScript: `link_*`, `js_run`, `js_document_scripts`, `js_set_document_script`, `form_set_script`, `js_event`; `doc_flatten` bakes appearances in. Document actions `Open`, `WillSave` and `WillPrint` run in the host, with unasked scripts limited to highlight/zoom/focus/page requests (`crates/engine/src/js.rs`); the other document triggers are not implemented.
