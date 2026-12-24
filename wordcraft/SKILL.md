---
name: wordcraft
description: >-
  WordCraft is a Rust reimplementation of Word (alpha): a ribbon word processor that reads and writes
  .docx (password-protected, AES-encrypted), opens legacy .doc,
  reads/writes .odt/.ott/.fodt/.rtf/.html/.md/.tex, exports PDF/PNG with a strict silent-loss check,
  and ships wordcraft-cli (11 subcommands, incl. a structural .docx validator), a 19-tool MCP server
  driving the open window or a headless session, and a 29-method localhost control channel/agent
  link. Trigger on any mention of WordCraft, .docx/.doc/.odt/.rtf documents, wordcraft-cli, its MCP
  tools/control channel, templates, the Normal template, Set As Default, mail merge, macros or track
  changes, or a request to script, automate, batch-convert, validate, verify or repair it — even
  plain word-processor work ("write a .docx", "convert this .doc to PDF"). Not for PDF editing,
  organizing or PDF-to-Word (PdfCraft): PDF is only an export here.
---

Matches WordCraft 0.22.0.

# WordCraft

**Start here.**
- WordCraft is the WordCraft app — a Word-shaped word processor for `.docx` and other document formats, driven by a command engine, not a `.docx` library.
- Route ladder: `wordcraft-cli` headless → `wordcraft-cli mcp` (stdio; always pass `--automation-read-root DIR --automation-write-root DIR`; add `--headless` for a windowless session, or give the window's agent folders as both roots to drive the open window) → the authenticated `--control <port>` channel → the GUI.
<!-- os:macos -->
- Installed-version check: run `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version` (macOS). It must print `wordcraft-cli 0.22.0`. If it differs, the installed build wins: re-run `commands --json` and re-check every count and id here before acting.
<!-- os:end -->
<!-- os:linux -->
- Installed-version check: run `wordcraft-cli --version` (Linux; the `.deb` and `.rpm` put it in `/usr/bin`). It must print `wordcraft-cli 0.22.0`. If it differs, the installed build wins: re-run `commands --json` and re-check every count and id here before acting.
<!-- os:end -->
<!-- os:windows -->
- Installed-version check (Windows PowerShell): run `& "$env:LOCALAPPDATA\Programs\ArtCraft\WordCraft\wordcraft-cli.exe" --version`. For an all-users install the folder is `$env:ProgramFiles\ArtCraft\WordCraft`. It must print `wordcraft-cli 0.22.0`. If it differs, the installed build wins: re-run `commands --json` and re-check every count and id here before acting.
<!-- os:end -->
- Biggest limit: real-world `.docx` fidelity is unverified (no Word-made corpus, no comparison), so round-trip the user's own file; `--strict` proves only that every character and picture would be drawn, not layout.
- Prefer headless for scripted work; agent requests through the live window are confined to its agent folders, and the `--control` channel is not.

## Overview

WordCraft is an open-source reimplementation of Microsoft Word (Microsoft 365) in pure Rust — "writing and document design" — by the ArtCraft team (`README.md`). It is at **alpha** (`ROADMAP.md`: ~63% ready for real work, ~56% for a mainstream practitioner's week, ~62% for everyday essentials), with **517 of 529** ribbon/menu catalog features wired to live commands (97.7%, from `crates/engine/src/catalog.rs` against the registry). One codebase serves macOS, Windows, Linux, BSD and the web: egui/eframe through the craft UI framework on the GPU, no Electron. Source: GitHub **storytold/wordcraft**, MIT OR Apache-2.0. It reads and writes Microsoft's formats; Word 6.0/95 `.doc` has no public specification, so its reader follows observed file layouts. The format engines live in `storytold/craft-libs` (`craft-docx`, `craft-doc-binary`, `craft-rtf`, `craft-odf`, `craft-image-codecs`, `craft-zip`, `craft-pdf`, `craft-proof`), all pinned to one shared revision; the in-tree `crates/docx`, `crates/docbin` and `crates/formats` are adapters that keep the public APIs stable (`crates/docx/src/lib.rs`, `crates/docbin/src/lib.rs`, `crates/formats/src/odt.rs`).

Everything user-visible is a **command with an id**; the ribbon, keyboard, command search, CLI, control channel and MCP all dispatch the same registry. **Several documents can be open at once**, each in its own native window, and one document can have several windows (`crates/ui-egui/src/windows.rs`). Automation addresses a *document* by id and a *window* by the key `ui.inspect` reports.

## Capabilities

### Automation surface at a glance

| Surface | Count | Evidence / ids that matter |
|---|---|---|
| Engine commands (live ids) | **686** | includes `format.setDefault`, `para.setDefault`, `layout.setDefault`, `styles.setDefault`, `defaults.reset`, `view.textSmoothing`, `object.saveEmbedded`; 690 `CommandSpec::new` sites give 688 unique literals, minus 4 test fixtures plus 2 ids by constant |
| Catalog coverage | **517 / 529 (97.7%)** | 12 missing rows / 11 distinct ids, listed below; live `parity` |
| CLI subcommands | **11** | `apps/wordcraft-cli/src/args.rs` `Command` |
| CLI flags | **25** (`-h/--help`, `-V/--version` extra) | includes `--include-stories`, `--flatten-radio-controls`, `--headless`, `--when-closed`; `--connect` accepted but deprecated and ignored |
| MCP tools | **19** on desktop (18 in the web build) | includes `agent_folders` (`crates/mcp/src/tools.rs`) |
| Control-channel methods | **29** | includes `ui.quit`; the agent link adds the challenge handshake and `agent-connection.json` around the same channel (`docs/control-protocol.md`) |
| Interface languages | **30** | `crates/ui-egui/src/i18n.rs` |
| Proofing-menu languages | **17** | `crates/ui-egui/src/ribbon/language.rs`; Hindi proofing unverified |
| Default shortcuts | **144** commands with a shortcut on macOS, **164** on Windows and Linux | all unique |
| Open / save extensions | **23 / 16** literals | `.doc` also reads Word 6.0/95 (`crates/engine/src/io.rs`) |
| Dialog names | **107** | includes `designSetDefault`, `resetDefaults`, `reclaimBackups` (`crates/ui-egui/src/dialogs.rs`) |
| Validate rules | **60** | `crates/validate/src/grades.rs` `RULES` (59) plus `XML-DOCTYPE` |

Do not quote the repo's command counts: `README.md` says "422 commands" and `docs/mcp.md` "over 270" for `list_commands`. Count with `wordcraft-cli commands --json` on the build you drive. Dialog names drift too: `docs/gaps.md` gap 7 counts 106 routes, while the `route` table in `crates/ui-egui/src/dialogs.rs` answers to **107** names. Shortcuts also drift: gap 24 says 140 (macOS) / 158 (Linux/Windows), and the live macOS build reports **144**. The source's `.key(` occurrences under `crates/engine/src/cmd/` are not a binding count: some pass computed arguments or are unrelated helpers, and only 122 pass a shortcut literal.

### Editing, formatting, document features

- Writing: typing/IME, AutoCorrect, list autoformat, selections, clipboard with formatting (HTML/RTF from other programs) and images, undo/redo including an undo-history list (`edit.undoTo`, `edit.undoHistory`), regex find & replace with capture-group expansion, matching across paragraph boundaries; typing behaviour is pinned to Word's by `crates/engine/src/tests/typing.rs`. `text.deleteSentenceBack` deletes to the sentence start and never crosses a paragraph or cell boundary. `edit.replaceAll` covers the body, headers, footers, footnotes, endnotes and text boxes. It refuses unknown options, and changes nothing if one story needs over 100,000 replacements.
- **Default font is Inter**, bundled in every build (`crates/doc/src/styles.rs` `BODY_FONT`/`HEADING_FONT`; `assets/fonts/`). New documents name Inter; documents that name Aptos are drawn in Inter where Aptos is missing and are still flagged, so their line breaks and page counts can differ from Word's (`docs/adr/0002-inter-default-font.md`). A DOCX that names no font anywhere opens in Times New Roman, as in Word.
- **Set As Default and the Normal template**: `format.setDefault`, `para.setDefault`, `layout.setDefault`, `styles.setDefault`, `design.setDefault` and `defaults.reset` save font/paragraph/page/style/theme defaults into `<settings>/Normal.dotx` (≤ 8 MiB, read with the same DOCX reader; `crates/engine/src/normal_template.rs`, `crates/engine/src/cmd/defaults.rs`). They take `"scope": "document" | "new"` (default `new`). **Headless sessions have no template store**, so `scope: "new"` and `defaults.reset` fail there; pass `scope: "document"` for a one-document change.
- **Markdown Source view** (`view.markdownSource` / `view.markdownSourceText`): a Markdown document's source as editable text (≤ 2 MB). Entering writes the document out as text; leaving reads a changed text back as one Undo step. While it is open the text *is* the document: editing commands are refused, read-style commands apply the text first (`crates/engine/src/cmd/md_source.rs`).
- **Paragraph tools** (`crates/engine/src/cmd/para/tools.rs`): convert line breaks to paragraphs, insert blank paragraphs, separate paragraphs, delete blank paragraphs, remove leading spaces, remove extra spaces, spaces to indent and back, remove line breaks. Each works on the selection or `{"scope": "all"}`, is one undo step, respects Track Changes, and refuses more than 10,000 paragraphs.
- Formatting, paragraphs, styles/themes/style sets, lists, tables (styles, band sizes, merge/split, sort, formulas, Convert to Text), pages/sections (margins, columns, headers/footers, watermark, line numbers, hyphenation, drop caps, page borders), objects (pictures with crop/recolour/background removal, shapes, text boxes, groups, drawing canvases, wrap, free rotation), references (TOC, footnotes/endnotes, citations APA/MLA/Chicago/IEEE, captions, table of figures, index, cross-references, Zotero), review (spelling/grammar, comments, track changes including moves and formatting revisions, accept/reject, compare, restrict editing), mail merge, Draw-tab ink, Read Aloud, Print/Web/Draft/Read/Focus/Full Screen views (`crates/engine/src/cmd/`).
- **Format Painter** follows Word's paragraph-selection rules: a partial source selection copies character formatting; a whole paragraph (mark included) copies paragraph formatting too; tested against Word for Mac 16.114.4 (`docs/format-painter-reference.md`).
- Tables: Table Sort refuses vertically merged cells before moving rows and rejects invalid explicit column selectors; nested tables in older-mode documents keep their cell edge; a table copied with inline pictures pastes into the destination grid; tracked cell-merge authors survive a paste (`crates/engine/src/cmd/table.rs`, `crates/engine/src/tests/table_sort.rs`; release notes #5535/#5443/#9901/#9867).
- Fonts: `font.missing` reports the fonts a document asks for that are not installed, the family each is drawn in and whether that substitute measures the same (`metricCompatible`) (`crates/engine/src/cmd/font.rs`). Emphasis marks are a real text property (`format.emphasisMark`).
- **Embedded files**: `object.saveEmbedded {"path"}` writes the file that the selected embedded object holds. List drawings with `arrange.selectionPane`, then pick one with `select.objects {"index": n}`. It refuses linked objects, older OLE-storage objects, objects in an OpenDocument file, and an open document's path (`crates/engine/src/cmd/objects/specs.rs`). In the window, double-clicking the object asks to open or save the file.
- Content controls (`w:sdt`), move tracking (`w:moveFrom`/`w:moveTo`), formatting revisions and glossary/building blocks round-trip. `insert_table` / `insert.spreadsheet` fills a table in one call (1–1000 rows × 1–63 cells a row, rectangular; `crates/engine/src/cmd/tools/actions.rs`).

### Import / open (by extension, `crates/engine/src/io.rs` `OPEN_EXTS`, 23 literals)

- `.docx` / `.docm` / `.dotx` / `.dotm` (Word package; Strict Open XML read via namespace mapping, including shapes, text boxes, groups and canvases), `.doc` / `.dot` (Word 97-2003 binary reader plus **Word 6.0/95** text, paragraphs, fields, tables, paragraph styles and basic character/paragraph formatting; no character styles, sections, headers/footers, notes, pictures, borders, shading or tabs from 6/95; password-protected and East Asian double-byte 6/95 files are refused — `crates/docbin/src/lib.rs`, `docs/file-format-parity.md`), `.txt`, `.md`, `.markdown`, `.html`/`.htm`, `.rtf`, `.odt`/`.ott`/`.fodt`, `.mht`/`.mhtml` (**read only**), `.tex`/`.latex`/`.ltx`, `.xml` (Word XML Document / Flat OPC or Word 2003 XML), `.json` (WordCraft's native document model), and `*.wcraft.json`.
- Extensionless or unknown-extension files open **by content** when they are Word/RTF/XML/HTML/text, with encoding detection.
- Passwords: `.docx` opens and saves with a password — **agile** (Word 2010+) and **Standard** (Word 2007-era AES) (`crates/docx/src/lib.rs` re-exporting `craft_docx`; `docs/file-format-parity.md`); `.odt`/`.ott` open and save with a password (AES-256-CBC; `crates/formats/src/odt.rs`); `.doc` protected with XOR/RC4/RC4 CryptoAPI opens (`crates/docbin/src/lib.rs`), untested on Word-written files; an AES `.doc` is refused (`docs/gaps.md` gap 9).
- Pictures: PNG, JPEG, GIF, WebP, BMP, TIFF, plus Windows/Enhanced Metafile `.wmf`/`.emf` at their frame size. Not SVG, ICO, HEIC (`crates/engine/src/cmd/insert/objects.rs` `image_ext`).
- Pictures a DOCX names but cannot bring in (missing part, external target, link-only with no embedded copy) are recorded beside the document and reported by strict export, never fetched.

### Save / native format / export (`crates/engine/src/io.rs` `SAVE_EXTS`, 16 literals)

- Native-lossless: `.docx`/`.docm`/`.dotx`/`.dotm` via `crates/docx`, Word XML Document (Flat OPC) and Word 2003 XML `.xml`, and `.json` for agents. A file opened with a password is saved with it again.
- **A save that would drop the password is refused** when the target cannot carry one (anything but `.docx`, `.docm`, `.dotx`, `.dotm`, `.odt`, `.ott`): `file.save`/`file.saveAs` return a parameter error. Pass `"copy": true` to write a plain copy (`crates/engine/src/cmd/file.rs` `check_keeps_password`). The CLI's `convert` and `run --save` set `copy` automatically for such targets, so `convert locked.docx out.pdf --password …` works. `mailings.finish` with a `path` encrypts the merge of a protected document, and refuses a format that cannot keep the password.
- `.odt`/`.ott`/`.fodt` are read and written nearly whole (repo self-estimate ~90%, `docs/file-format-parity.md`); a document saved without edits keeps what WordCraft does not model. A password-protected `.odt`/`.ott` saves encrypted.
- Copies/export: `.pdf` (krilla through the pinned `craft-pdf`), `.png` page images, `.txt`, `.md`, `.html`, `.rtf`, `.tex` (partial fidelity), `.json`, `.xml`. PDF/PNG follow the Numeral setting for digit shapes.
- `file.save` additionally takes **`ifUnchanged: true`** (refuse if another program changed or removed the document's own file since it was opened or saved here; AutoSave uses it) and **`metricFontNotices: true`** (a PDF save reports `[core family, drawn family]` pairs for fonts whose substitute measures differently).
- **Strict export**: add `"strict": true` to `file.save`, `file.saveAs`, `file.exportPdf` or `file.exportPng` (a `.pdf` or `.png` target only; any other target is a parameter error). Nothing is written if the output would draw a character no installed face can draw or drop a picture (missing or undecodable); `file.strictReport {"markup"?, "page"?}` returns the schema-1 report without writing (`crates/engine/src/strict.rs`). In the CLI, `convert --strict` and `render --strict` exit **1** with `error: strict:` lines and one JSON report line on stderr. There is no exit 3.
- Plain text writes page breaks as form feeds and column breaks as U+000E. It keeps footnotes and endnotes as bracketed marks with the note text on its own line (`crates/formats/src/txt.rs`).
- **Radio groups from ODT** stay editable only in ODT. Word, `.xml` and `.rtf` outputs are refused. For a Word copy with locked labels, pass `--flatten-radio-controls` to `convert` or `run`, or `copy: true` with `flattenRadioControls: true` to `file.save`/`file.saveAs`.
- Print Markup (`--markup` / `markup: true`): comments and tracked changes in PDF/PNG, a comment list in HTML/Markdown/text. `.doc` cannot be written; saves are atomic-by-design (temp file + replace; a failed save keeps the original bytes; `crates/engine/src/io/safe_save.rs`). One exception: on a network share that refuses replacement, the desktop app may write in place after keeping a recovery backup. Headless CLI and MCP saves never do (`docs/adr/0002-in-place-save-fallback.md`).

### Personal templates

- `file.listTemplates {"dir"?}` lists `.dotx`/`.dotm` in the user templates folder (top level plus one subfolder level as categories, ≤500 templates, ≤64 categories; network folders and relative paths refused; the automation read root applies). Without `dir` it uses the folder saved in File ▸ Options and **errors if none is saved** — always pass `dir` headlessly.
- `file.newFromTemplate {"path", "data"?, "password"?, "replaceBlank"?}` opens the file as a new, untitled, **dirty** document attached to that template (no extension check). `file.saveTemplate {"path"}` **appends `.dotx` unless the path already ends `.dotx` or `.dotm` (any case)** — `out.docx` becomes `out.docx.dotx`. The GUI path is `ui.saveAsTemplate` (system dialog) — unusable headlessly. ODT templates are not listed.
- A Word template (`.dotx`, `.dotm`, `.dot`) opened from the platform (the system's "Open with") starts a new document based on it and is never written over; `file.open` opens the template itself for editing (`crates/ui-egui/src/documents.rs`).

### Automation surfaces (all drive the same commands)

- **CLI**: `wordcraft-cli convert|info|text|inspect|render|run|commands|parity|validate|mcp|zotero` with flags `--markup`, `--strict`, `--update-fields`, `--include-stories`, `--flatten-radio-controls`, `--format wordml2003|flatopc`, `--page`, `--scale`, `--file`, `--template`, `--cmd 'id={json}'`, `--save`, `--print`, `--author`, `--password`, `--password-file`, `--script FILE|-`, `--json`, `--markdown`, `--automation-read-root`, `--automation-write-root`, `--headless`, `--when-closed`, and Zotero's `--trace`, `--port` (`apps/wordcraft-cli/src/args.rs` and each subcommand's `--help` are authoritative; 25 flags). `--connect HOST:PORT` is accepted but prints a deprecation note and is ignored.
- **Save confirmations on stdout**: `wrote <path>` goes to **stdout**, not stderr, for `convert`, `run --save` and `zotero --save` (`apps/wordcraft-cli/src/commands.rs`). `run --print` writes `id: <JSON>` records on the same stream; without `--print`, a command's `warning` goes to stderr.
- **`validate`**: `wordcraft-cli validate FILE [--json]` reads a `.docx` package as bytes and reports provable structural problems (OPC/content types, relationships, XML well-formedness and prefixes, comment/bookmark/note/style id spaces, field/table/markup structure, media magic). 60 stable rule ids (`crates/validate/src/grades.rs`). Verdicts are PASS, FAIL or INCOMPLETE: PASS exits 0; FAIL, INCOMPLETE or an unreadable file exits 1; a usage error exits 2. Read the first line, or `verdict` in `--json`. A password-protected `.docx` is INCOMPLETE. It never panics and never modifies the file. It does not validate `.doc`, `.odt`, `.rtf` or Word 2003 XML.
- **`parity`**: `wordcraft-cli parity [--markdown]` prints the catalog coverage above and the headless-reach summary (RFC-0052): every live catalog feature is `headless: yes`; the 12 missing ones carry `no` with reach `window` (3), `os` (8) or `engine-gap` (1), from `HEADLESS` in `crates/engine/src/catalog.rs`.
- **`run --script`**: a JSON job file or stdin — `{"file"?, "template"?, "commands": […], "save"?: […]}` — runs the commands, then saves to each output, format by extension. Relative `file`/`save` paths resolve against the script's folder; capped at 4 MiB, 100,000 commands, 64 outputs (`apps/wordcraft-cli/src/script.rs`). A failing command stops the run with `command N (id): …` and exit 1 before any output is written. A save that fails later leaves the earlier outputs in place. `--print` echoes each command's `id: <json>` result. Repeated `--save` writes every listed output in order.
- **MCP server** over stdio. **19 tools**: `list_commands`, `execute`, `insert_table`, `batch`, `new_document`, `open_document`, `save_document`, `type_text`, `select_text`, `get_text`, `inspect_document`, `render_page`, `list_documents`, `parity`, `agent_folders`, and app-only `screenshot`, `click`, `key`, `ui_inspect` (`crates/mcp/src/tools.rs`). `agent_folders` returns the session's read/write folders. Protocol revision `2025-06-18`; resources `wordcraft://document` and `wordcraft://commands` (`crates/mcp/src/server.rs`).
- **MCP modes**: by default `wordcraft-cli mcp` needs **both** `--automation-read-root DIR` and `--automation-write-root DIR`, and exits 2 without them. With `--headless` it is a windowless session in those roots. Without `--headless`, calls go to the open window only when File › Options › Agents › Let AI agents use this window is on and the roots are the window's agent folders (default `Documents/ArtCraft/Agents/WordCraft`). The setting is off by default and only the person can turn it on. `mcp` reads it at start, so restart `mcp` after turning it on. Other roots give a headless session and a note on stderr. With the suite's `AI-MCP` flag (`ArtCraft/flags.toml`), the ArtCraft Launcher switch decides instead, and `mcp` without roots reaches the window. `--when-closed launch|headless|error` overrides the File ▸ Options ▸ Agents choice while WordCraft is closed (default `launch`, waiting up to 45 s). `--author` names a headless session's tracked changes. `--connect` is deprecated and ignored (`apps/wordcraft-cli/src/commands.rs` `mcp_plan`, `crates/mcp/src/live.rs`, `docs/mcp.md`).
- **MCP delivery semantics**: a bridged mutation whose delivery or reply is unknown returns `outcome unknown` and is never replayed; only `document.inspect`, `engine.commands`, `ui.inspect`, `ui.parity` and path-less `ui.render`/`ui.screenshot` retry (`crates/mcp/src/backend/remote.rs`). Inspect the document before repeating an operation yourself. An extra top-level `tools/call` argument the schema does not declare is ignored (the call runs); declared arguments are still type/required checked (`crates/mcp/src/server.rs`).
- **Control channel**: app started with `--control <port>`, JSON lines over `127.0.0.1` (File ▸ Options ▸ Agents ▸ Allow Agent Control off refuses the server). **Authenticate once per connection** either with `{"id":1,"method":"auth","params":{"token":"…"}}` or with the challenge handshake (`auth.challenge` → `auth` proof); later requests carry no token. The legacy per-request `"key"` field is refused (`apps/wordcraft/src/control_server.rs` tests). The token comes from `--control-token`/`--control-token-file` (or `WORDCRAFT_CONTROL_TOKEN`/`WORDCRAFT_CONTROL_TOKEN_FILE`); otherwise the app writes a random token to `<settings>/control-key.<instance>` (mode 0600, removed on exit). **29 documented methods** (`docs/control-protocol.md`): `engine.execute`, `engine.commands`, `document.inspect`, `ui.inspect`, `ui.click`, `ui.clickText`, `ui.move`, `ui.drag`, `ui.release`, `ui.wheel`, `ui.key`, `ui.type`, `ui.ime`, `ui.capsLock`, `ui.drop`, `ui.screenshot`, `ui.render`, `ui.parity`, `ui.resize`, `ui.focus`, `ui.accessTree`, `ui.dialog.set`, `ui.dialog.confirm`, `ui.dialog.cancel`, `ui.closeWindow`, `ui.clipboard`, `ui.replayAt`, `app.quit`, **`ui.quit`**. Any other method name is treated as a command id.
- **The agent link**: while agents are let in (see MCP modes), the window serves the same channel for agents without `--control`; the token lives in `<settings>/agent-control.token` (owner-only, kept across launches), the location in `<settings>/agent-connection.json` (no secret), and clients sign in with the nonce/HMAC challenge above. Everything arriving through the link is confined to the **agent folders** — `Documents/ArtCraft/Agents/WordCraft` by default, or File ▸ Options ▸ Agents — including commands, saved screenshots and the input frames that replay clicks and keys (`crates/ui-egui/src/agents.rs`). The person's own work is not confined. A `--control` server is **not** confined.
- **Control limits**: a line over 1 MiB gets an error and the connection closes; a connection must authenticate within 10 s; an idle connection closes after 30 s; at most 16 connections are served at once. A request still queued when it times out is cancelled and can never run; one that had started reports an unknown outcome. Pointer defaults: `ui.click`, `ui.wheel` and `ui.drag` default `x`/`y` to `0` (window or page top-left), while `ui.release`/`ui.drop` use the current pointer when coordinates are omitted.
- **`ui.inspect`** reports `agentLink` (`port`, `launchFlags`, `error`, `mcpFlag`, `launcher`) alongside the window, dialogs and documents state.
- **Macros**: `tools.recordMacro` / `tools.macros` record and replay command sequences.
- **Headless UI screenshots**: `cargo run -p wordcraft-ui-egui --example ui_shot -- script.jsonl` — JSON lines of control requests plus `{"shot": "<path>.png"}`, `{"steps": n}`, `{"wait": ms}`, `{"empty": true}`, `{"width": w}`, `{"height": h}`, `{"ppp": s}` (`crates/ui-egui/examples/ui_shot.rs`).
- **DOCX corpus harness**: `cargo xtask docx-corpus --dir corpus/docx` opens, inspects, renders, saves and reopens every `.docx` in child `wordcraft-cli` processes, writing a JSON report and a Markdown summary (`xtask/src/docx_corpus.rs`).

### Platform

- WebAssembly web build exists and is CI-checked: `apps/wordcraft-web`. `window.wordcraft` exposes `request`, `execute`, `commands`, `docInspect`, `uiInspect` and `screenshot` as promises over the same control requests (`apps/wordcraft-web/src/api.rs`); there is no TCP control channel in the browser. `?host=parent` embeds it, and `data-host="page"` serves a page's own document over DOM `CustomEvent`s (`apps/wordcraft-web/src/host.rs`). The page helper's screenshot `data` flag is accepted and normalised (`apps/wordcraft-web/src/page_params.rs`).
- Local recovery of unsaved work (desktop only), **per document**, covers new drafts and edits; snapshots at most every ten seconds; password-protected documents get no plaintext recovery copies; headless/CLI/web sessions create none (`crates/engine/src/recovery/desktop.rs`).
- Native printing through craft-libs' `craft::print`: `ui.printSettings`, `ui.printPage`, `ui.printSubmit`/`ui.print`, `ui.printCancel`, and `file.printPdf` (also takes `paper` and `pagesPerSheet`: 1|2|4|6|9|16|`"booklet"`|`"bookletReverse"`; `crates/engine/src/cmd/file.rs`). A print job with no CUPS destinations answers `noPrinters` (`crates/ui-egui/src/printing.rs`). On Windows, the Print page can also open the printer's own Properties dialog for one job.
- Zotero integration (`crates/zotero`, `docs/zotero.md`) — needs the Zotero desktop app running; loopback-only client. In-app: `ui.zotero.*`; from a terminal: `wordcraft-cli zotero <command> <file>` (`addEditCitation`, `addEditBibliography`, `addNote`, `refresh`, `removeCodes`, `setDocPrefs`).
- Language packs: `proof.packs`, `proof.installPack {"locale"}`, `proof.removePack {"locale"}` install spelling/hyphenation from the suite's font store (language-packs-2, 75 languages). Installation requires the person's download consent; an agent can never turn it on (`docs/mcp.md`).
- Startup update prompt with direct self-updating (craft-update); Windows installs per-user by default. A Nightly build (`craft-nightly`, version suffix `-nightly.…`) is a separate channel, **refuses a control server**, and takes no agents (`apps/wordcraft/src/main.rs`, `docs/mcp.md`).

## Known limitations and not-implemented

Ranked shortfalls are in **docs/gaps.md** — read it before promising anything. The blocking (beta) list:

1. **DOCX has no real-world corpus test**: no corpus of files from Word, Google Docs, LibreOffice and Pages is committed; `crates/docx/tests` are synthetic fixtures. The opt-in `cargo xtask docx-corpus` harness exists, but nothing is checked in and there is no Word comparison. Treat fidelity on files you did not create as unverified and round-trip the user's file.
2. **Word's native ink is not drawn from its strokes** (its picture fallback shows) and **OLE objects show only their picture** (`object.saveEmbedded` can save the embedded file, but nothing edits it); ink, canvases, groups, charts and SmartArt are preserved and written back with all parts.
3. **Field crashes remain open**: a startup crash on Intel UHD Graphics (#170) and a macOS 12.7.6 Intel crash (#979) (`docs/gaps.md` gap 3).
4. **Pagination differs from Word**: no metric-matched Aptos, and the default **Inter is wider** than Aptos, so new documents and Aptos documents drawn in Inter may wrap earlier and grow page counts (`docs/adr/0002-inter-default-font.md`); legacy compatibility options are partial and there is no page-by-page comparison harness.
5. Still missing from the review/data model: drag-and-drop moves (no text drag), custom-XML binding evaluation (opaque backing stores survive saves).
6. Print dialog depth: no driver tray/options in WordCraft's own Print page (on Windows, use the printer's Properties dialog); n-up and booklets exist.
7. Dialog depth: the Paragraph and Page Setup dialogs have no **Set As Default** button, and the **Break** dialog is missing (`docs/gaps.md` gap 7).

Catalog features with **no command** (12 rows, 11 distinct; `insert.inkEquation` is listed twice): `tools.dictate`, `insert.onlinePicture`, `insert.model3d`, `insert.screenshot`, `addins.get`, `insert.video`, `insert.inkEquation`, `draw.inkToMath`, `review.translate`, `review.blockAuthors`, `view.readLayout` (`crates/engine/src/catalog.rs`).

Other gaps:
- **Strict export is not a completeness proof**: it checks drawn characters and pictures only. It depends on the fonts installed on the host, reports pictures dropped on DOCX open for DOCX input only, and a PNG of any page is refused for a missing or undecodable picture anywhere in the document. It does not detect dropped tables, fields, styles or formatting.
- **`validate` is DOCX-only** and proves structural integrity, not fidelity: a clean verdict does not mean Word opens the file identically.
- **Charts/SmartArt from Word are read-only** (no embedded-workbook editing); no combo/3D/stock charts.
- **`.doc` is read-only** — WordCraft never writes Word 97-2003. Word 6.0/95 files open but without character styles, sections, headers/footers, notes, pictures, borders, shading or tabs; password-protected and East Asian double-byte 6/95 files are refused. Word 6/95 is read from observed layouts, not a published specification. No PDF Reflow, no Works/WordPerfect. **MHT opens but cannot be saved.**
- **No VBA execution** (macros in `.docm` are preserved, never run), no Office add-ins, no cloud storage, no real-time co-authoring.
- **Proofing**: built-in rules cover English variants, Polish, Portuguese (Brazil), Italian, Croatian, Turkish, Russian, Czech, Indonesian and Spanish; every other language needs a Language pack (75 pinned) and none has full grammar rules (`docs/gaps.md` gap 8). Hindi is one of the 30 interface languages, but `docs/localization-parity.md` says Hindi proofing is not included while `PROOFING_LANGUAGES` lists `hi-IN` — treat Hindi proofing as unverified.
- **Writing fidelity is partial for non-Word formats**: ODT ~90% (repo self-estimate), RTF ~50%, HTML ~65%, MHT ~60%, Word 2003 XML ~55% and lossy (never opened in Word), Flat OPC ~65% (`docs/file-format-parity.md`).
- **RTL/East Asian depth** is incomplete: kashida; RTL in HTML/RTF (ODT RTL paragraphs are read and written; the Arabic interface's dialogs mirror).
- Mail merge sources: CSV/TSV/TXT and `.xlsx/.xlsm/.xls/.ods` only; no Outlook/Access/database sources, no email merge (`crates/formats/src/sheet.rs`).
- No in-app AI assistant (agent control is external, over CLI/MCP/control channel).
- Default shortcuts: **144** commands carry one on macOS and **164** on Windows and Linux, against Word's ~250 (live `commands --json`). `docs/gaps.md` gap 24 says 140 (macOS) / 158 (Linux/Windows), so both numbers trail the build.
- Screen-reader access is exposed through AccessKit and `ui.accessTree` but has not been tested with real NVDA/VoiceOver/Orca sessions.
- **Personal templates are narrow**: `.dotx`/`.dotm` only, one subfolder level, ≤500 entries, network folders refused, and the GUI picker needs a saved folder.
- **Headless sessions cannot change the Normal template**: `format.setDefault`/`para.setDefault`/`layout.setDefault`/`styles.setDefault`/`design.setDefault` with the default `scope: "new"` and `defaults.reset` fail with "this session has no Normal template"; use `scope: "document"` or drive the running app.
- **The two automation paths differ in confinement**: a `--control` server is not confined to folders; the agent link and headless MCP are (agent folders or the roots you pass). `mcp --connect` does not bridge — it is deprecated and ignored. `mcp` reaches the window only with the person's consent (see MCP modes); otherwise it is headless.
- **Saving a password-protected document to another format is refused** unless the call is a copy (`copy: true`, or the CLI's `convert`/`run --save`).
- Interface translations come from `storytold/craft-i18n`; without the `CRAFT_I18N_DIR` checkout the build is English only. 30 interface languages ship; Indonesian (`id`), European Portuguese (`pt-PT`) and Hebrew are missing (`crates/ui-egui/src/i18n.rs`).
- The View ▸ Window commands are **desktop-only**; in the web, CLI and a headless MCP session they are disabled.
- A **Nightly** window refuses `--control` (exit 2) and takes no agents, so do not script a Nightly install.

## How to operate

<!-- os:macos -->
Launch (macOS):
- App: `open -a WordCraft` or `open -a WordCraft --args <file.docx>`. Binary inside the bundle: `WordCraft.app/Contents/MacOS/WordCraft`. Bundle id `ai.storyteller.wordcraft`.
<!-- os:end -->
<!-- os:linux -->
Launch (Linux):
- App: `wordcraft` or `wordcraft <file.docx>` (`/usr/bin/wordcraft` from the `.deb` or `.rpm`, `bin/wordcraft` in the tarball). The AppImage starts the same app, and so does `flatpak run ai.storyteller.wordcraft`.
<!-- os:end -->
<!-- os:windows -->
Launch (Windows PowerShell):
- App: `Start-Process wordcraft` for an installed copy (the MSI registers `wordcraft.exe` under App Paths, `packaging/windows/wordcraft.wxs`). To open a file: `Start-Process wordcraft -ArgumentList '"C:\path to\file.docx"'`. The binary is `$env:LOCALAPPDATA\Programs\ArtCraft\WordCraft\wordcraft.exe` (installed for one account) or `$env:ProgramFiles\ArtCraft\WordCraft\wordcraft.exe` (for everyone). Start a portable copy by the full path of its `wordcraft.exe`.
<!-- os:end -->
- App flags: `wordcraft [--sample] [--control PORT] [--control-token TOKEN | --control-token-file PATH] [FILE…]`; `--version`, `-h|--help` (`apps/wordcraft/src/main.rs` usage). A bad `--control` port (0, non-numeric, out of range) or a missing option value exits with status 2.
- Environment variables that matter to agents: `WORDCRAFT_CONTROL_PORT`, `WORDCRAFT_CONTROL_TOKEN`, `WORDCRAFT_CONTROL_TOKEN_FILE`, `WORDCRAFT_PROFILE_DIR` (isolated profile incl. recovery/keys), `WORDCRAFT_NO_PREFS`, `WORDCRAFT_REGION=en-US`, `WORDCRAFT_LANGUAGE`, `RUST_LOG`. `WORDCRAFT_PASSWORD` is read by `wordcraft-cli` only, not by the app.

### Getting the CLI

<!-- os:macos -->
The macOS app bundle ships the CLI: `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli` (`packaging/macos/package.sh` copies and signs it). The ArtCraft Launcher does **not** put it on `PATH`, so find it in this order:

1. **In the bundle** — `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version`. Use this exact path, or add `Contents/MacOS` to `PATH` for the shell that scripts it. This is the copy that matches the app.
2. **On `PATH`** — `command -v wordcraft-cli`. A different version means the CLI and app have drifted: re-check the command set with `wordcraft-cli commands --json` before trusting ids.
3. **Install the release asset** — user-local, no `sudo`:

```sh
APP_VER=0.22.0
REL="https://github.com/storytold/wordcraft/releases/download/v$APP_VER"
ASSET="wordcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/wordcraft-cli" && cd "$HOME/Downloads/wordcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "wordcraft-cli-$APP_VER-macos-universal/wordcraft-cli" "$HOME/.local/bin/wordcraft-cli"
"$HOME/.local/bin/wordcraft-cli" --version
```

`~/.local/bin` must be on `PATH`. Never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `wordcraft-cli` of another version without telling the user. Releases also ship `aarch64` and `x86_64` CLI zips; the `universal` one above runs on both.
<!-- os:end -->
<!-- os:linux -->
**Linux.** The `.deb` and `.rpm` packages and the tarball ship `wordcraft-cli` beside the app (`packaging/linux/package.sh`). Releases name the CPU `x86_64` or `aarch64`. Find the CLI in this order:

1. **Installed package**: `command -v wordcraft-cli` (`/usr/bin/wordcraft-cli`).
2. **Flatpak**: `flatpak run --command=wordcraft-cli ai.storyteller.wordcraft --version` (`packaging/linux/flatpak-bundle.sh`). The Flatpak's file access to your home covers your Documents and Pictures folders (`packaging/linux/flatpak/`).
3. **AppImage**: it holds `wordcraft-cli` but starts only the app. Use the tarball for the CLI.
4. **Release tarball**, user-local, no `sudo`:

```sh
V=0.22.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="wordcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/wordcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/wordcraft-cli" && cd "$HOME/Downloads/wordcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name wordcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

The recipes below write `wordcraft-cli`. From the tarball, run `export PATH="$(dirname "$CLI"):$PATH"` first. Never replace an existing `wordcraft-cli` of another version without telling the user.
<!-- os:end -->
<!-- os:windows -->
**Windows.** The official MSI and the `-portable.zip` both contain `wordcraft-cli.exe` beside the app (`packaging/windows/wordcraft.wxs`, `packaging/windows/package.ps1`). Releases ship x64 and arm64 builds. The MSI does not add the CLI to `PATH`, so look for an installed copy first:

- Installed for one account (the default): `$env:LOCALAPPDATA\Programs\ArtCraft\WordCraft\wordcraft-cli.exe`
- Installed for everyone: `$env:ProgramFiles\ArtCraft\WordCraft\wordcraft-cli.exe`

If neither exists, use the x64 portable zip (Windows PowerShell 5.1, no administrator rights):

```powershell
$v = '0.22.0'; $a = "wordcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/wordcraft/releases/download/v$v"
$dir = "$HOME\Downloads\wordcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter wordcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The recipes below write `wordcraft-cli`. On Windows, set `$cli` to the path you found and call `& $cli`, or run `Set-Alias wordcraft-cli $cli` once so the recipes work as written. Windows PowerShell 5.1 drops the double quotes inside inline JSON passed to an `.exe`. Put commands in a `run --script job.json` file instead of `--cmd 'id={json}'`. Save that file as UTF-8 without a BOM: `[IO.File]::WriteAllText` writes none. `-Encoding utf8` in 5.1 adds one, and the reader rejects it.
<!-- os:end -->

Building from source (`cargo install --path apps/wordcraft-cli --locked`) is a developer path only.

Document and window model: **several documents at once, each in a native window**, and a document can have several windows (`crates/ui-egui/src/windows.rs`). `file.new` opens a document in a new window; `view.newWindow` adds a window on the same document; `view.switchWindows {id?|window?}` lists documents and switches either; `file.closeDocument {id, force?}` closes a document (all its windows). Automation targets a document with `doc` (engine commands name it `id`), and a window with the key `ui.inspect` → `windows`. Recovery is per document.

Core commands (exact ids, from `crates/engine/src/cmd/file.rs`, `crates/engine/src/cmd/defaults.rs`, `crates/engine/src/cmd/tools/specs.rs`, `crates/engine/src/cmd/user_templates.rs`, `crates/engine/src/cmd/view.rs`, `crates/engine/src/cmd/font.rs`, `crates/engine/src/cmd/objects/specs.rs`): `file.new {"template": "blank|sample|letter|resume|report"}` (an unrecognised name silently yields a blank document), `file.open {"path", "data"?, "password"?}`, `file.save {"path"?, "password"?, "markup"?, "format"?, "strict"?, "copy"?, "ifUnchanged"?, "metricFontNotices"?}`, `file.saveAs`, `file.encrypt {"password": string | null}`, `file.rename {"name"}`, `file.exportPdf {"path", "markup"?, "strict"?}`, `file.exportPng {"path", "page"?, "scale"?, "strict"?}`, `file.strictReport {"markup"?, "page"?}`, `file.printPdf`, `object.saveEmbedded {"path"?}`, `select.objects {"index"?}`, `edit.replaceAll {"text", "with"}`, `mailings.finish {"path"?}`, `file.close {"save"?, "force"?}` / `file.closeDocument {id, force?}`, `file.setAuthor {"name"}`, `file.properties`, `file.info`, `document.inspect`, `document.text`, `font.missing {}`, `review.trackChanges {"value": true}`, `review.restrict {"mode"?|"stop": true}`, `references.updateFields`, `file.listTemplates {"dir"?}`, `file.newFromTemplate`, `file.saveTemplate`, `format.setDefault {"props": CharProps, "scope"?}`, `para.setDefault`, `layout.setDefault {"scope"?}`, `styles.setDefault {"style", "scope"?}`, `design.setDefault`, `defaults.reset {}`, `view.textSmoothing {"value": "system|grayscale|subpixel"}`, `mailings.first|last|goToRecord|printDocuments`, `view.switchWindows`, `view.stylesPaneDock`, `view.paperColor`.

Positions in command params and `document.inspect` are `{"story": "body" | {"part": n}, "path": [block, row, cell, block, …], "off": byteOffset}` (`docs/control-protocol.md`).

CLI recipes:
```
wordcraft-cli convert report.docx report.pdf        # docx, doc [read], pdf, odt, rtf, html, md, tex, txt, json, png, xml
wordcraft-cli convert report.docx report.pdf --strict   # exit 1 and no file if a character or picture would be lost
wordcraft-cli render report.docx out.png --page 2 --scale 2 --strict
wordcraft-cli convert report.docx out.xml --format wordml2003   # or flatopc (the default Word XML Document)
wordcraft-cli convert report.odt report.docx        # ODT is read and written; .ott/.fodt are save targets too
wordcraft-cli text report.docx                      # body as plain text, list labels kept
wordcraft-cli text report.docx --include-stories    # also headers, footers, their text boxes, and comments
wordcraft-cli info report.docx                      # pages, words, paragraphs, properties (JSON)
wordcraft-cli inspect report.docx                   # structure as JSON
wordcraft-cli validate report.docx --json           # structural .docx check: exit 0 PASS, 1 FAIL/INCOMPLETE/unreadable
wordcraft-cli run --script job.json                 # commands + saves from a JSON file (- = stdin)
wordcraft-cli run --file in.docx --cmd 'file.strictReport={}' --print   # report, writes nothing
wordcraft-cli convert locked.docx out.pdf --password '…'      # or --password-file / WORDCRAFT_PASSWORD; writes a plain copy
wordcraft-cli commands --json                       # every command id, label, params, shortcut
wordcraft-cli mcp --headless --automation-read-root project --automation-write-root project/out
wordcraft-cli zotero refresh paper.docx --save paper.docx
```

<!-- os:macos linux -->
Commands given on the command line:
```sh
wordcraft-cli run --template sample --cmd 'select.text={"text":"Membership"}' \
  --cmd format.bold --save out.docx                 # prints "wrote out.docx" on stdout
```
<!-- os:end -->
<!-- os:windows -->
Commands with parameters, through a job file (PowerShell):
```powershell
$job = @'
{"template": "sample",
 "commands": [{"command": "select.text", "params": {"text": "Membership"}}, "format.bold"],
 "save": ["out.docx"]}
'@
[IO.File]::WriteAllText("$PWD\job.json", $job)
& $cli run --script job.json                        # prints "wrote ...out.docx" on stdout
```
<!-- os:end -->

Exit status: 0 on success; **1** when a command fails, including a strict refusal and a `validate` verdict other than PASS; **2** for a usage error. There is no exit 3. An unknown `--template`, an empty `--cmd` id or non-object `--cmd` params is a usage error. A failing command in `run` writes nothing; `wrote <path>` goes to **stdout** only after a successful save. Through `run`, MCP or the control channel a strict refusal is an ordinary command error (`strict: …`).

Personal templates headlessly (no `file.new` template name exists for these; `listTemplates` demands a full path):
<!-- os:macos linux -->
```sh
T="$PWD/templates"
wordcraft-cli run --cmd "file.listTemplates={\"dir\":\"$T\"}" --print   # discovery
wordcraft-cli run --cmd "file.newFromTemplate={\"path\":\"$T/Contract.dotx\"}" \
  --cmd 'select.text={"text":"[Client]"}' --cmd 'text.insert={"text":"Acme Ltd"}' --save out.docx
```
<!-- os:end -->
<!-- os:windows -->
```powershell
$T = "$PWD\templates"
$job = @{ commands = @(@{ command = 'file.listTemplates'; params = @{ dir = $T } }) } | ConvertTo-Json -Depth 5
[IO.File]::WriteAllText("$PWD\list.json", $job)
& $cli run --script list.json --print               # discovery
$job = @{
  commands = @(
    @{ command = 'file.newFromTemplate'; params = @{ path = "$T\Contract.dotx" } },
    @{ command = 'select.text'; params = @{ text = '[Client]' } },
    @{ command = 'text.insert'; params = @{ text = 'Acme Ltd' } })
  save = @('out.docx')
} | ConvertTo-Json -Depth 5
[IO.File]::WriteAllText("$PWD\new.json", $job)
& $cli run --script new.json
```
<!-- os:end -->
`file.newFromTemplate` leaves the document untitled and dirty; save it outside the templates folder. Pass `replaceBlank: true` only when an untouched blank document is active.

MCP, headless (agent's world is the two roots):
<!-- os:macos linux -->
```sh
wordcraft-cli mcp --headless \
  --automation-read-root "$PWD/project" --automation-write-root "$PWD/project/out"
```
<!-- os:end -->
<!-- os:windows -->
```powershell
& $cli mcp --headless --automation-read-root "$PWD\project" --automation-write-root "$PWD\project\out"
```
<!-- os:end -->
To work in the open window, the person first turns on File › Options › Agents › Let AI agents use this window. Then pass the agent folder as both roots:
<!-- os:macos linux -->
```sh
A="$HOME/Documents/ArtCraft/Agents/WordCraft"
wordcraft-cli mcp --automation-read-root "$A" --automation-write-root "$A"
```
<!-- os:end -->
<!-- os:windows -->
```powershell
$A = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'ArtCraft\Agents\WordCraft'
& $cli mcp --automation-read-root $A --automation-write-root $A
```
In an MCP client configuration, give the full path of `wordcraft-cli.exe` as the command.
<!-- os:end -->
The `agent_folders` tool reports the folders. Use `--when-closed launch|headless|error` to override the closed-app choice.

Driving the running app (control channel):
<!-- os:macos -->
```sh
open -a WordCraft --args --control 7981
# The app writes control-key.local-7981 (mode 0600) beside its settings. Give a client the path,
# never a copy of the value: WORDCRAFT_CONTROL_TOKEN_FILE="$HOME/Library/Application Support/WordCraft/control-key.local-7981".
# Prefer plain `wordcraft-cli mcp` (the agent link) or that env var; the raw channel below is the
# last resort, and a key read for it belongs in no log, commit or message:
cat "$HOME/Library/Application Support/WordCraft/control-key.local-7981"
# then one JSON object per line to 127.0.0.1:7981, authenticating once per connection:
```
<!-- os:end -->
<!-- os:linux -->
```sh
wordcraft --control 7981 &
# The app writes control-key.local-7981 (mode 0600) beside its settings. Give a client the path,
# never a copy of the value:
export WORDCRAFT_CONTROL_TOKEN_FILE="${XDG_CONFIG_HOME:-$HOME/.config}/wordcraft/control-key.local-7981"
# A Flatpak window names the file control-key.<instance-id> and keeps it in its own folders.
# Prefer plain `wordcraft-cli mcp` (the agent link) or that variable; the raw channel below is the
# last resort. A key read for it belongs in no output, log, commit or message.
# Run this in bash once the window is up. It does not print the key:
T=$(cat "$WORDCRAFT_CONTROL_TOKEN_FILE")
exec 3<>/dev/tcp/127.0.0.1/7981
printf '{"id":1,"method":"auth","params":{"token":"%s"}}\n' "$T" >&3; read -r reply <&3; echo "$reply"
printf '%s\n' '{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}' >&3; read -r reply <&3; echo "$reply"
exec 3>&-
```
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process wordcraft -ArgumentList '--control','7981'
# The app writes control-key.local-7981 beside its settings, in %APPDATA%\WordCraft. Give a client the path,
# never a copy of the value:
$env:WORDCRAFT_CONTROL_TOKEN_FILE = "$env:APPDATA\WordCraft\control-key.local-7981"
# Prefer plain `wordcraft-cli mcp` (the agent link) or that variable; the raw channel below is the
# last resort. A key read for it belongs in no output, log, commit or message. Run it once the window is up:
$tcp = [Net.Sockets.TcpClient]::new('127.0.0.1', 7981)
$writer = [IO.StreamWriter]::new($tcp.GetStream()); $writer.NewLine = "`n"; $writer.AutoFlush = $true
$reader = [IO.StreamReader]::new($tcp.GetStream())
$token = [IO.File]::ReadAllText($env:WORDCRAFT_CONTROL_TOKEN_FILE).Trim()   # never print it
$writer.WriteLine((@{ id = 1; method = 'auth'; params = @{ token = $token } } | ConvertTo-Json -Compress)); $reader.ReadLine()
$writer.WriteLine('{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}'); $reader.ReadLine()
$tcp.Close()
```
<!-- os:end -->
The wire format is one JSON object per line to `127.0.0.1:7981`, authenticating once per connection:
```
{"id":1,"method":"auth","params":{"token":"<token>"}}
{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}
{"id":3,"method":"engine.execute","params":{"command":"document.inspect","doc":1}}
{"id":4,"method":"ui.accessTree"}
{"id":5,"method":"ui.click","params":{"label":"Bold"}}
{"id":6,"method":"ui.screenshot","params":{"path":"shot.png"}}
{"id":7,"method":"ui.quit","params":{"force":true}}
```
A first line that is not `auth`, or a wrong token, gets `authentication required` and the connection closes; a second `auth` gets `already authenticated`; a line over 1 MiB closes the connection. `ui.screenshot` captures the root viewport; select a secondary window first (`view.switchWindows {"window": <key>}`). `file.close {save: true}` writes then closes, and `file.close`/`file.closeDocument` refuse unsaved changes unless `force: true`. `ui.quit` has the same unsaved-work guard as `app.quit`. Input methods (`ui.click`, `ui.move`, `ui.drag`, `ui.key`, `ui.type`, `ui.ime`, `ui.capsLock`, `ui.drop`, `ui.focus`) defer their successful reply, and `ui.clickText` replies *before* the click is processed — check the resulting document/widget state before a dependent step rather than replaying an edit that merely looks late.

Reading the app's own diagnostics: `<settings>/logs/wordcraft.log` (rotated, 16 MiB cap; `WORDCRAFT_NO_PREFS` logs to stderr only). Unreadable `.docx` parts, pictures/fonts a PDF export left out, and recovered panics land there.
<!-- os:macos -->
The macOS settings folder is `~/Library/Application Support/WordCraft`.
<!-- os:end -->
<!-- os:linux -->
The Linux settings folder is `~/.config/wordcraft`, or `$XDG_CONFIG_HOME/wordcraft` (`crates/control-key/src/lib.rs`).
<!-- os:end -->
<!-- os:windows -->
The Windows settings folder is `%APPDATA%\WordCraft`.
<!-- os:end -->

## Working with an AI agent

Legitimate, reliable agent work with WordCraft:
- **Do document work headlessly.** `wordcraft-cli mcp --headless`, `wordcraft-cli run` (flags or `--script`) and `wordcraft-cli validate` need no window, no focus and no GUI driving. Verify your own work with `inspect_document` / `get_text` / `render_page` instead of screenshots.
- **Or use the live window deliberately.** With File › Options › Agents › Let AI agents use this window on, run `wordcraft-cli mcp` with the agent folders as both roots. The person sees each change, and `screenshot`, `click`, `key` and `ui_inspect` work, confined to those folders. Other roots, or `--headless`, give a session without the window.
- **Prove a PDF or PNG is complete.** Run `file.strictReport {}` (or the CLI's `--strict`) before delivering: the report says `"strict": "failed"` and names the code points and picture parts that would be missing (the CLI exits 1). This is the one check WordCraft offers against silent render loss; it covers glyphs and pictures, not layout or semantic loss.
- **Prove a `.docx` is structurally sound** with `wordcraft-cli validate` before handing it to another program. A pass says the package is internally consistent, not that Word renders it identically.
- **Work across documents**: open several with `open_document`/`file.new`, address each with `"doc"` (`list_documents` enumerates), close with `file.closeDocument {id, force?}`. A second window on one document is a desktop-only view, not a second document.
- **Clean up text with the paragraph tools** instead of retyping: `para.removeExtraSpaces`, `para.removeBlank`, `para.convertBreaks`, `para.spacesToIndent` and the rest take `{"scope": "all"}` and run as one undo step, preserving tracked changes.
- **Prepare inputs**: write Markdown/HTML/CSV/text in the shell and bring them in (`open_document`, `insert.textFromFile`, `mailings.recipients` for `.csv/.tsv/.txt` with encoding detection and `.xlsx/.xlsm/.xls/.ods`, `insert.picture` with a path or base64 bytes).
- **Produce deliverables**: convert/export to PDF/ODT/RTF/HTML/MD/tex/txt/PNG from the CLI (docx and pdf in one `run --script`), insert a filled table in one MCP call with `insert_table`, impose n-up sheets or booklets with `pagesPerSheet`, and hand the `.docx` on for Word.
- **Attribute your edits**: pass `--author "Claude (copyedit)"` (or `file.setAuthor`) and turn tracking on explicitly with `review.trackChanges {"value": true}`. Under Restrict Editing the author cannot be changed and most `file.*` commands are refused.
- **Confine yourself**: `mcp` requires `--automation-read-root`/`--automation-write-root`, and the roots must exist (only the `AI-MCP` flag lets live `mcp` run without them). The live window is confined by the app to its agent folders. The `--control` channel is **not** confined.
- **Repair/interpret native projects**: the native format is `.docx` itself; `.json` is the engine's own model (media bytes and opaque parts included as base64). Recovery snapshots are per-document versioned JSON under `recovery/`, taken at most every ten seconds; the newest edits can be lost.
- **Check fonts before blaming layout**: `font.missing {}` lists the fonts the document asks for that are not installed; a `metricCompatible` substitute keeps line breaks, anything else can move pages. New documents ask for **Inter**, which every build bundles; a DOCX that names Aptos is drawn in Inter where Aptos is missing but still flagged. The same fonts decide what a strict export can draw.
- **Drive the GUI by names, not pixels, when you must**: `ui.inspect` reports the open dialogs (`id`, `parent`, `key`, `fields`) and `ui.accessTree` gives every control's id, role and name; open a dialog with `engine.execute {"command":"ui.dialog","params":{"name":"…"}}` and answer it with `ui.dialog.set` / `ui.dialog.confirm` / `ui.dialog.cancel`.
- **Do not**: drive the GUI blind by clicking at guessed coordinates — prefer commands or `ui.accessTree` nodes; assume SVG/ICO/HEIC images load (they don't); assume `.doc` can be written (it can't); assume Word 6/95 `.doc` keeps its headers, notes or pictures (it doesn't); assume MHT can be saved (it can't); assume charts, SmartArt, OLE or native ink *from Word* can be edited (they are preserved through saves, not editable); assume `.docx` fidelity on real-world files (gap #1); assume a headless session writes recovery copies or changes the Normal template (it does neither); call `ui.saveAsTemplate` headlessly (it opens a system dialog); expect `view.arrangeAll`/`view.sideBySide`/`view.syncScroll` to work headlessly.
- **Watch these footguns**: `file.saveTemplate` appends `.dotx` (`out.docx` → `out.docx.dotx`); `file.new {"template": "MyTemplate"}` silently gives a blank document — use `file.newFromTemplate {"path"}`; `file.listTemplates` without `dir` errors when no folder is saved; `review.trackChanges` without `value` *toggles*; `format.highlight` without `color` toggles; `file.close`/`file.closeDocument` error on unsaved changes unless `{"force": true}`; a save to a non-encryptable format while the document has a password is refused unless `copy: true` (use `convert` or `run --save`); property commands (`format.set`, `para.set`, `styles.modify`, table-style `para`, the `setDefault` props) reject unknown field names; `run` and headless MCP sessions start with AutoCorrect on, so send `tools.autocorrect={"enabled":false}` before typing text that must keep its spelling and case; `wrote <path>` is on **stdout**; `mcp --connect` is accepted but ignored; `mcp` without both roots exits 2 unless the `AI-MCP` flag is on; strict refusals and failed validation exit 1; after an `outcome unknown` from the control channel, re-running a mutation may apply it twice; `strict` on any target other than PDF/PNG is a parameter error; a Nightly build refuses `--control` and agents.

## Verification protocol

Alpha software, unproven on files it did not make: trust nothing you did not re-open. Engine command ids such as `file.strictReport` are documented in Capabilities.

<!-- os:macos -->
1. **Check the installed version first**: `wordcraft-cli --version` prints `wordcraft-cli 0.22.0` on the build this skill matches. Use `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli` on macOS. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If another copy is on `PATH`, use the path inside the app install so CLI and app cannot drift.
<!-- os:end -->
<!-- os:linux -->
1. **Check the installed version first**: `wordcraft-cli --version` prints `wordcraft-cli 0.22.0` on the build this skill matches. On Linux, use `/usr/bin/wordcraft-cli` from the package, or the path under Getting the CLI. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If another copy is on `PATH`, use the path inside the app install so CLI and app cannot drift.
<!-- os:end -->
<!-- os:windows -->
1. **Check the installed version first**: `wordcraft-cli --version` prints `wordcraft-cli 0.22.0` on the build this skill matches. On Windows, use the `wordcraft-cli.exe` path under Getting the CLI. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If another copy is on `PATH`, use the path inside the app install so CLI and app cannot drift.
<!-- os:end -->
<!-- os:macos linux -->
2. **Throwaway round-trip first**: new → type/format → save `.docx` → reopen → export `.pdf`, all in a scratch directory (`wordcraft-cli run --template blank --cmd 'text.insert={"text":"Verification round"}' --save t.docx`, then `wordcraft-cli info t.docx`, `wordcraft-cli inspect t.docx`, `wordcraft-cli convert t.docx t.pdf`). Repeat the round trip in `.odt` when ODT is the deliverable — its fidelity is self-estimated, not measured.
<!-- os:end -->
<!-- os:windows -->
2. **Throwaway round-trip first**: new → type/format → save `.docx` → reopen → export `.pdf`, all in a scratch directory. Repeat the round trip in `.odt` when ODT is the deliverable, because its fidelity is self-estimated.
```powershell
$job = '{"template":"blank","commands":[{"command":"text.insert","params":{"text":"Verification round"}}],"save":["t.docx"]}'
[IO.File]::WriteAllText("$PWD\t.json", $job)
& $cli run --script t.json
& $cli info t.docx
& $cli inspect t.docx
& $cli convert t.docx t.pdf
```
<!-- os:end -->
3. **Never trust a silent export**: the CLI prints `wrote <path>` on stdout only after the command returned Ok, and a failing command writes nothing; still check that the file exists, is non-zero and re-reads. For PDF/PNG deliverables run `--strict` (exit 1) or `file.strictReport` and act on the report; a pass covers glyphs and pictures, not layout. A PDF conversion may also print a metric-font note on stderr when a font is drawn in a differently measuring face.
4. **Validate the package**: `wordcraft-cli validate out.docx` before shipping a `.docx` to Word, LibreOffice or an ATS. Exit 0 is a structural pass. Exit 1 is FAIL, INCOMPLETE or an unreadable file: read the verdict before acting. Exit 2 is a usage error.
5. **Compare structure, not just text**: `inspect`/`document.inspect` shows styles, tables and sections — use it to catch silent loss (content dropped without a warning is the known failure mode; gap #1).
6. **Keep the user's original and a backup**: work on a copy; WordCraft's save replaces the file in place (atomically, but in place). Recovery copies exist for the desktop app only, are unencrypted, and the newest edits before a crash can be lost. Update the app only between projects and re-check the command set you script against with `wordcraft-cli commands --json`.
