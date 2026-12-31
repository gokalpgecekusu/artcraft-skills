# DesignCraft — Discovery, pitfalls and newer surfaces

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 11. Live discovery and pitfalls

- `designcraft-cli commands` lists the engine commands and does not list the
  **219** UI commands. In a running app, `engine.commands` (control) / `list_commands` (MCP
  connected) returns both, with UI entries marked `"ui": true`. `describe` works for engine
  commands.
- Counts are code-derived: live engine ids (`cmd!(` extractions give 611 sites including the
  `#[cfg(test)]` `test.nestedFailure`, minus that one plus the two ids registered in multi-line
  spec form), plus 219 `UI_COMMANDS`. MCP has 27 tools; the control surface has 29 arms / 32
  method strings.
<!-- os:macos -->
  The live count is 612 on macOS.
<!-- os:end -->
<!-- os:linux -->
  The live count is 612 on Linux.
<!-- os:end -->
<!-- os:windows -->
  The live count is 611 on Windows: the Unix-only `file.printerMedia` is absent.
<!-- os:end -->
- Plain `designcraft-cli mcp` without both automation roots refuses to start; `--connect` needs
  none but only reaches a window that takes agents (a `--control` window refuses it).
- UI-only commands (`view.*`, `window.*`, `help.*`, `edit.dynamicSpelling`, `app.*` except
  `app.links`) work only in the desktop app; headless MCP errors. This includes
  `window.importShortcuts`, `view.lockGuides`, `view.linkBadge`,
  `view.storyEditorParagraphMarks`, `view.goBack`/`view.goForward`, `app.openRecent`, the paragraph
  dialogs and panel docking.
- `file.close` and control `app.quit` do not ask; the UI Close/Quit and the `app.quit` command do.
  Save first when driving either from an agent.
- A `.designcraft` package's `meta.json` version above 5 is refused. Prefer open → edit → save
  through commands over hand-editing `document.json` and re-zipping.
- Save as IDML is refused while `file.idmlLosses` reports editorial notes or endnotes; pass
  `allowLoss` only after the client accepts the loss, and re-open the written file.
- Placed-PDF layer choices are validated before editing: a rejection leaves the document and undo
  state untouched. Retained IDML graphic-layer options warn instead of rendering — check
  `preflight.run` for `unsupportedGraphicLayers`.
- The control channel has no authentication and only binds loopback; HTTP request lines are
  rejected before running, but do not expose the port.
- Whole-file reads (open, place, import) accept **regular files only, at most 4 GiB**
  (`crates/engine/src/io.rs`); a FIFO or device is an error, not a hang.

## 12. Newer and changed surfaces

| Area | Change | Source |
|---|---|---|
| Save | A `.idml` path writes IDML with images embedded; refused while editorial notes/endnotes would be lost unless `allowLoss` | `crates/engine/src/cmd/file/bytes.rs`, `file/save.rs`, `crates/engine/src/lib.rs` `SaveFormat` |
| Save | `file.idmlLosses` → `{editorialNotes, endnotes}`; the UI asks before a lossy IDML save | `crates/engine/src/cmd/file/registry.rs`, `crates/ui-egui/src/menus/run.rs` |
| Preferences | `saveFormat: designcraft\|idml`; an opened `.idml` becomes the document file under the IDML default | `crates/engine/src/cmd/prefs.rs`, `crates/engine/src/cmd/interchange.rs` |
| Layout | `file.new {binding: leftToRight\|rightToLeft}` (validated); presets report it; `rtlFeatures` shows the RTL controls | `crates/engine/src/cmd/file/new.rs`, `crates/engine/src/cmd/prefs.rs`, `docs/arabic-typography.md` |
| Links | `links.relinkFiles` for named/base64 files; Relink to Folder opens a folder picker and relinks missing graphics, defaulting to each link's own folder | `crates/engine/src/cmd/links.rs`, `crates/ui-egui/src/panels/properties/links.rs`, `docs/linked-artwork.md` |
| Text | Hyphenation reaches 23 languages (Estonian + 11 Indic added; Indic splits take no hyphen); `anchored.insert` takes text frames and refuses cycles; `anchored.select/resize/contentTransform/linkCaption`; one-pass numbering; per-language spelling (`spelling.status/at/ignoreWord`) | `crates/compose/src/hyphen.rs`, `crates/compose/Cargo.toml`, `crates/engine/src/cmd/anchored.rs`, `crates/doc/src/numbering.rs`, `docs/spelling.md` |
| Validation | Hyperlink page destinations outside 1..page_count refused; a stroke that has a colour but 0 pt gets a weight | `crates/engine/src/cmd/interactive.rs`, `crates/engine/src/cmd/object.rs` |
| PDF | Link rectangles in anchored frames; greyscale swatch images compress; non-X-1a presets keep live transparency | `crates/pdf/src/links.rs`, `crates/pdf/src/export/graphics.rs`, `crates/ui-egui/src/state.rs` |
| MCP | `new_document.binding`, `ui_set.linkBadge` + appearance keys; 27 tools; plain `mcp` refuses without both roots, `--connect` drives an agent window (refuses `--control`) | `crates/mcp/src/{tools,agents}.rs`, `docs/mcp.md` |
| Control | `ui.set {linkBadge}` + appearance keys; `ui.objectStyleWitness`; 29 arms / 32 method strings; HTTP request lines rejected before the body runs | `crates/ui-egui/src/control.rs`, `apps/designcraft/src/control_server.rs` |
| CLI | `--launch-profile`/`--profile-root` refused with exit 2; 11 subcommands; `mcp` gains `--headless`/`--when-closed` | `apps/designcraft-cli/src/main.rs`, `src/args.rs` |
| UI | `view.linkBadge`, `view.storyEditorParagraphMarks`; Story Editor ¶ marks; suite-shared appearance (`window.theme/mode/contrast/motion/appearance`), Control bar + History panel + rebuilt workspaces, dialogs in OS windows | `crates/ui-egui/src/menus/ui_commands.rs`, `crates/ui-egui/src/story_editor.rs` |
| Layout/books | `layout.pages.splitSpread`, `layout.pages.moveToDocument/copyFromDocument`, `layout.adjust`; several TOCs + saved TOC styles + Entire Book scope (`toc.*`, `book.refreshToc/move/openDocument/tocFreshness/outsideFolder`) | `crates/engine/src/cmd/layout/`, `crates/engine/src/cmd/book/toc.rs`, `crates/engine/src/cmd/toc/` |
| Export/print | `file.exportPng/Jpeg`, `file.flattenerPreview`, PDF Output conversion (CMYK destination/sRGB), two-sided print + `file.printerOptions` (Unix builds also `file.printerMedia`), booklet `paper/orientation/print`; own-file saves refuse `onDiskChanged` | `crates/engine/src/cmd/export/images.rs`, `crates/engine/src/disk_version.rs`, `crates/pdf/src/color_out.rs` |
