# pdfcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

The repo's ranked shortfall list is `docs/gaps.md`; read it before promising anything.

- **Rendering is borrowed and fidelity is unmeasured against Acrobat.** Pages come from vendored `hayro` 0.7.x; the replacement renderer is incomplete. README claims about kerning, colour emoji, blend modes and script coverage are **claimed but unverified** here.
- **Existing-text editing is partial, not general.** `text_replace` works inside editable paragraphs; rotated text, CJK/RTL replacement, lists, superscript/subscript, structure-tag retention and arrange/align remain missing or fragile. `text_replace` can make a longer replacement overlap what follows, unreported; `text_prepare` refuses unsafe transparency, tags or malformed content.
- **Office import exists but is partial and path-dependent.** It needs an installed LibreOffice and desktop builds; `doc_open` does not convert Office files, and the GUI's Combine, Insert Pages and Create Multiple refuse them on the frame thread. There is no HTML, web-page, PostScript or EPS import. Office export is lossy (no `.xlsx`; text/layout fidelity limited).
- **`doc_create` text is not arbitrary Unicode.** It handles WinAnsi plus Latin/Greek/Cyrillic via the bundled Inter face; CJK, Arabic, Hebrew and Indic text is refused. `page_add_text` adds Arabic/Hebrew/Thai when the build has those craft-fonts faces.
- **Headless OCR is English-only.** The tool's `language` enum offers `en` (from `crates/ocr/src/ocrs.rs::LANGUAGES`), so no accents, Cyrillic, Greek, CJK, Arabic, Hebrew or Indic recognition through the CLI or MCP path; the optional Tesseract engine names allow-listed codes in `crates/ocr/src/tesseract.rs` but no surface passes them. Editable-text OCR output exists, but it fails without the models (or, for Tesseract, that binary).
- **Prepress is partial, not Preflight.** Hairlines, device-space colour conversion, printer marks (both `doc_printer_marks` and `doc_print marks`) are in; there is no Preflight panel, no ICC profile or output intent, no separations/overprint/ink manager/flattener preview, no output preview, and PDF/A remains 2b/3b structural only. No PDF/X or PDF/UA verification.
- **Signatures:** no PKCS #11/smart cards on macOS/Linux, no timestamp-server setting, no online OCSP/CRL fetching, no OS trust store, no signing in the browser.
- **Attachments are one-way:** `attachment_add`/`attachment_delete`/`attachment_edit` exist, the panel opens/saves them, and page insert/combine carry them across documents, but no tool extracts an attachment's bytes.
- **Copy/paste is split:** `content_copy` pastes *added* text boxes/images only; `object_copy`/`object_paste` handle page objects and their resources. Neither is a general system clipboard, and `object_copy` refuses text used as a clipping path.
- **Forms:** the wider Acrobat JavaScript object model is incomplete; form submission, barcode fields and rich-text values are missing; only `Open`/`WillSave`/`WillPrint` document actions run; XFA flattening is partial. `form_calculation_order` can report a `cycle` but **cannot fix it**.
- **Compare** has Text/Visual filters but no image/annotation/formatting filters, no page ranges through a tool (the engine has page-scoped calls), and no scanned-document support.
- **No scanners, no GPU page rasterization, no pen pressure, no Read Out Loud.**
- **Preferences are sparse**; the remaining print-production tools (output preview, separations, ink manager, flattener preview, colour management) are absent.
- **Performance:** the whole file is held in memory; file-backed lazy input is blocked on the renderer. Hostile files are bounded, not fast (page-image export is worker-threaded).
- **UI precision:** moving selected objects across pages, grids/guides and multiple windows are missing; rulers and split view exist.
- **No AI/cloud features**; a local/opt-in provider is planned. Portfolio support is a viewer: the file list and `/D` document are read, but no tool creates or reorganizes a portfolio's collection, and attachments cannot be extracted headlessly.
- **Other PDF gaps:** no certificate encryption, no linearized save, no `.xdp` as a document, no `.sequ` action files; JPEG 2000 and Separation images cannot be exported as images; `model_render` draws PRC only, not U3D.
- **Copy- and print-protected documents:** extraction, copy, compare and OCR text output honour permissions; never bypass.
- **View-only settings do not save:** page gaps, layer visibility and reading colours change the view, not the file.
- **The All tools catalogue is a plan, not a promise, in both directions.**
- **Repo docs lag the code:** `docs/target-app-parity.md` and `docs/ui-parity.md` still say 141 automation tools / 184 commands (real: **217** / **235**); `README.md` still says there is no Office-to-PDF; `docs/gaps.md` gap 18 still lists colour conversion and fix hairlines as missing. Trust the code and `pdfcraft-cli tools`.
