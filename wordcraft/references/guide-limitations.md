# wordcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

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
