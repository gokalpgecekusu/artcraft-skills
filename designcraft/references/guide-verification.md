# designcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

DesignCraft is pre-alpha: treat every export as unverified until you have looked at it.

<!-- os:macos -->
1. **Print the installed version first.** `"/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" --version` must print `designcraft-cli 0.23.0` (on `PATH`: `command -v designcraft-cli && designcraft-cli --version`). A different version means drift: the installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this skill, and say which copy you used. The bundled CLI updates with the app; a separately installed one does not.
<!-- os:end -->
<!-- os:linux -->
1. **Print the installed version first.** `designcraft-cli --version` must print `designcraft-cli 0.23.0` (`command -v designcraft-cli` shows which copy answers). A different version means drift: the installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this skill, and say which copy you used. A tarball copy does not update with an installed app.
<!-- os:end -->
<!-- os:windows -->
1. **Print the installed version first.** `& $cli --version`, with `$cli` set as under Getting the CLI, must print `designcraft-cli 0.23.0`. A different version means drift: the installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this skill, and say which copy you used. A portable zip copy does not update with an installed app.
<!-- os:end -->
2. **Throwaway round-trip.** `designcraft-cli run --sample --export scratch.designcraft`, then `designcraft-cli run --in scratch.designcraft --export page.png --export page.pdf`; look at the PNG (step 3 proves the PDF standard). If a step fails or geometry moved, stop and report — a failed *step* in a non-`--keep-going` script still leaves earlier steps applied in the live app, so re-inspect before retrying. Isolate runs with `DESIGNCRAFT_CONFIG_DIR` at a scratch folder, `DESIGNCRAFT_NO_PREFS`, and `--automation-read-root`/`--automation-write-root` for MCP.
<!-- os:macos -->
3. **Prove the PDF.** `designcraft-cli run --sample --pdf-options '{"standard":"x4"}' --export press.pdf` (or `--in yourfile.designcraft`), then `designcraft-cli validate-pdf press.pdf`: a valid file prints `"valid": true` and `"issues": []`. A plain `--export` writes an ordinary PDF that *fails* PDF/X-4 checks — expected, not a bug. Command results (`file.exportPdf`, MCP `execute`) carry `bytes`, `pages` and `warnings`; `run` prints `wrote … (N pages, bytes)` to stderr. Read the warnings and confirm the file exists and is non-empty.
<!-- os:end -->
<!-- os:linux -->
3. **Prove the PDF.** `designcraft-cli run --sample --pdf-options '{"standard":"x4"}' --export press.pdf` (or `--in yourfile.designcraft`), then `designcraft-cli validate-pdf press.pdf`: a valid file prints `"valid": true` and `"issues": []`. A plain `--export` writes an ordinary PDF that *fails* PDF/X-4 checks — expected, not a bug. Command results (`file.exportPdf`, MCP `execute`) carry `bytes`, `pages` and `warnings`; `run` prints `wrote … (N pages, bytes)` to stderr. Read the warnings and confirm the file exists and is non-empty.
<!-- os:end -->
<!-- os:windows -->
3. **Prove the PDF.** `& $cli run --sample --pdf-options '{\"standard\":\"x4\"}' --export press.pdf` (or `--in yourfile.designcraft`), then `& $cli validate-pdf press.pdf`: a valid file prints `"valid": true` and `"issues": []`. A plain `--export` writes an ordinary PDF that *fails* PDF/X-4 checks — expected, not a bug. Command results (`file.exportPdf`, MCP `execute`) carry `bytes`, `pages` and `warnings`; `run` prints `wrote … (N pages, bytes)` to stderr. Read the warnings and confirm the file exists and is non-empty.
<!-- os:end -->
4. **Reopen the native file instead of hand-editing it.** The reader validates and upgrades on load, so save → reopen is the cheapest proof that an edit produced a valid document. `meta.json` records the format level the file declares (a plain sample written by 0.23.0 reports `"version": 2`), while the reader accepts up to capability 5. Keep a copy at the start of a session; to deliver files to someone on an older build, round-trip one file on that build first.
5. **Verify geometry and settings, not just "no error".** After guide or column edits read `guide.list` and `document.inspect`'s `columnRects`/`customColumns`; after `story.options` re-read `type.selectionAttrs.storyOptions`; after `document.epubSplit` unzip the EPUB, count `OEBPS/content*.xhtml` and follow one cross-file link. Run `preflight.run` and read the `whiteOverprint` issues — a white object set to overprint looks fine on screen and vanishes on press. Read-back works headless via `designcraft-cli run --cmd`; only `ui.inspect`, window and screenshot tools need the running app — GUI-only.
6. **Check counts and handoffs.** `file.exportBatch` returns `files` (use `dryRun` first); `layout.pages.delete`/`applyParent` return `deleted`/`applied` — compare with the request. Before an IDML handoff run `file.idmlLosses`; after writing the `.idml`, reopen it (`--in handoff.idml`) and check page count, stories and links — IDML round-trip is not proven on real files.
7. **Verify a placed-PDF layer choice in the output.** Export PDF, then check the exported file's optional content (or the warnings) — a choice that could not be applied is an error, and external-only IDML export refuses active choices.
