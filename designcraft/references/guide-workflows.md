# designcraft — Working with an AI agent

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Working with an AI agent

**Legitimate and productive**
1. **Prepare inputs.** Convert to formats `crates/images` reads (PNG, JPEG, GIF, WebP, TIFF, BMP, PSD composite), author SVG or single-page PDF for vector/print art, write `.docx`/`.rtf`/`.txt`/`.md` (UTF-8 or UTF-16) for copy, and CSV/TSV/XLSX for Data Merge. Generate a test document with `file.newSample`.
2. **Drive it through commands, not pixels.** Prefer `designcraft-cli run --cmd`, `script` with `$N.path` wiring, MCP `batch`, or the control channel. Gesture paths exist (`ui.pointer`, `key`, `text`, `ime`, `dialog_*`), but commands are deterministic and return JSON.
3. **Look at the result.** `render_page`/`export_png`/`ui.render` return or write PNGs — read the image after layout work; `ui.screenshot` gives the whole window.
4. **Inspect programmatically.** `document.inspect` (pages incl. `columnRects`/`customColumns`, items, stories with `overset`, styles, swatches, selection incl. `guides`), `story.get`, `links.list`, `font.list`, `preflight.run {minPpi?}`, `document.preferences`; view state is UI-only (`ui.inspect`). `designcraft-cli describe` gives exact parameter names.
5. **Set up geometry programmatically.** `guide.add`/`guide.move`/`guide.moveBy`, read back with `guide.list`; move column gutters with `layout.moveColumnGuide` after `view.lockColumnGuides {on:false}`, then verify `columnRects`.
6. **Type work.** `story.options` for story-wide hanging punctuation, `list.bullets`/`list.numbers` for list buttons, `note.*` (incl. `note.split`) for notes, `variables.convertToText` when a client wants the running headers flattened, `style.exportTag`/`document.epubSplit` before an EPUB deliverable, and set `type.char {language}` to Croatian/Danish/Dutch/Estonian/French/German 2006/Greek/Italian/Norwegian/Portuguese/Spanish — or Hindi/Marathi/Bengali/Assamese/Gujarati/Punjabi/Odia/Tamil/Telugu/Kannada/Malayalam for Indic scripts, where a split word takes no hyphen — to get hyphenation (23 languages in all, English included).
7. **Address tables by id.** Use `table.insert`/`table.get`'s `table` (plus `story` when ambiguous) rather than selecting cells with pointer gestures; verify with `table.get` after structural edits.
8. **Repair and analyse native files.** A `.designcraft` is a zip: unzip, read `document.json`, `meta.json` and `assets/`. **Re-zipping by hand is risky**: the reader requires `document.json`, honours `meta.json`'s version (above 5 is refused), and runs `Document::check()` plus asset wiring on load. Prefer open → re-save through a command.
<!-- os:windows -->
   On Windows, `tar -xf brochure.designcraft` extracts the package into the current folder. `tar -xf` opens an EPUB the same way.
<!-- os:end -->
9. **Verify exports.** `designcraft-cli validate-pdf out.pdf`, `preflight.run` (including `whiteOverprint`), `story.get` for overset text, `links.list` for missing images, every export's `warnings`, and an EPUB content-file count after `document.epubSplit`.
10. **Check an IDML handoff before writing it.** `file.idmlLosses {}` reports the editorial notes and endnotes an IDML save would lose; pass `allowLoss` only when the client has accepted the loss, and re-open the written `.idml` to confirm it loads.
11. **Work on throwaway copies.** Copy the project file before a session; isolate a run with `DESIGNCRAFT_CONFIG_DIR` pointed at a scratch folder.

**Do not attempt**
- Do not assume parity: check `docs/gaps.md` and `designcraft-cli describe`. ExtendScript, UXP, `.joboptions` presets, plug-ins and Adobe cloud features do not exist (gaps 9, 22, 23).
- Do not promise layer-aware output for IDML/PSD layer options: only placed-**PDF** layer choices render and export; retained IDML graphic-layer settings warn instead.
- Do not promise PDF font repair: unembedded fonts in placed PDFs are detected and named, not fixed (gap 28).
- Do not claim an IDML save is lossless: editorial notes are dropped and endnotes flattened, and the engine refuses such a save unless you pass `allowLoss`. Use `.designcraft` when the document must stay complete.
<!-- os:macos -->
- Do not assume a separate CLI install is needed: on macOS the app bundle carries `designcraft-cli` in `Contents/MacOS/`. Use that path (or a separately installed CLI), and say which one you used.
<!-- os:end -->
<!-- os:linux -->
- Do not assume a separate CLI install is needed: the Linux `.deb`, `.rpm` and tarball carry `designcraft-cli` beside the app. Use that path, and say which one you used.
<!-- os:end -->
<!-- os:windows -->
- Do not assume a separate CLI install is needed: the Windows MSI and portable zip carry `designcraft-cli.exe` beside the app. Use that path, and say which one you used.
<!-- os:end -->
- Do not run `file.close` or the control method `app.quit` on a dirty document — both discard unsaved work and recovery data. The `app.quit` command (and the UI) asks first.
- Do not expect the shortcut importer to read `.indk`, apply non-Default contexts, or handle macOS Control-key chords; check `changed` and test a shortcut after importing.
- Do not move column guides on a locked document; unlock first and re-lock. Do not interpret EPS/PostScript or expect `.indd`/`.indt` fidelity, INDB/INDL, or QuarkXPress import.
- Do not feed a GREP style subroutine calls (`\g<…>`) or expect a pattern that matches empty at every character to return every position; the engine refuses or budgets those.
- Do not generate an unbounded script: nesting stops at 8, steps at 100 000 and interpolated/referenced text at 16/64 MiB. Split the work or write intermediate files instead.
- Do not point `file.open`/`file.place` at a device or FIFO, and do not drive the GUI blind (no screenshot/inspect feedback). Never run `--control` on a port you do not control: the channel has no authentication (`docs/control-protocol.md`).
