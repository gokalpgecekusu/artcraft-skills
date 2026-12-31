# pdfcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### UI control channel (opt-in)
Start the app with a port and a token, then drive it with the CLI:

<!-- os:macos -->
```sh
PdfCraft --control 4777 --control-token-file ~/.pdfcraft-control-token
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token state
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token inspect query="Organize"
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token click label="Organize pages"
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token screenshot --out window.png
```
<!-- os:end -->
<!-- os:linux -->
```sh
pdfcraft --control 4777 --control-token-file ~/.pdfcraft-control-token
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token state
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token inspect query="Organize"
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token click label="Organize pages"
pdfcraft-cli ui --control 4777 --control-token-file ~/.pdfcraft-control-token screenshot --out window.png
```
<!-- os:end -->
<!-- os:windows -->
```powershell
$tok = "$HOME\.pdfcraft-control-token"
& "$env:LOCALAPPDATA\Programs\ArtCraft\PdfCraft\pdfcraft.exe" --control 4777 --control-token-file $tok
pdfcraft-cli ui --control 4777 --control-token-file $tok state
pdfcraft-cli ui --control 4777 --control-token-file $tok inspect query="Organize"
pdfcraft-cli ui --control 4777 --control-token-file $tok click label="Organize pages"
pdfcraft-cli ui --control 4777 --control-token-file $tok screenshot --out window.png
```

The app writes a random token to that file and limits it to you and SYSTEM. Do not create or print it.
<!-- os:end -->

The app listens on `127.0.0.1:<PORT>` only (`0` picks a free port), refuses to start when it cannot listen, and refuses a port with no token. The token comes from `--control-token`, `--control-token-file`, or `PDFCRAFT_CONTROL_TOKEN`/`PDFCRAFT_CONTROL_TOKEN_FILE` (port from `PDFCRAFT_CONTROL_PORT`).
<!-- os:macos linux -->
The CLI refuses a token file that its group or others can read.
<!-- os:end -->
<!-- os:windows -->
The CLI refuses a token file that other users can read, judged by its owner and access list.
<!-- os:end -->
The transport, injected input, screenshot queue and access tree belong to the pinned `craft::automation` framework (`apps/pdfcraft/src/main.rs`, `crates/ui-egui/src/control.rs`).

**25 method names/families**: the app's table answers `ui.state`, `ui.commands`, `ui.command`, `ui.set`, `ui.open`, `ui.inspect`, `ui.screenshot`, `ui.panel`, `ui.dock.apply`, `ui.dock.reset`, `ui.resize`, `ui.quit`; the framework adds `ui.click`, `ui.focus`, `ui.move`, `ui.release`, `ui.wheel`, `ui.key`, `ui.type`, `ui.ime`, `ui.drop`, `ui.capsLock`, `ui.dialog.*`, `ui.pick`, `ui.window`. A drag is `ui.click {hold:true}` → `ui.move` → `ui.release`; there is no `ui.drag`. `ui.state.active` reports `page`, `zoom_percent`, `layout`, `page_gaps`, `selected_pages`, viewport and `pages_on_screen` rectangles for aiming clicks, plus window size; `ui.inspect` returns widgets with id, role, label, value, rect and state; `ui.command` runs a registry command and `ui.commands` lists them with enabled state and shortcut. `ui.set` keys are the launch keys (`page`, `zoom`, `layout`, `select`, `rulers`, `theme`, …). `ui.quit` asks the normal Save/Don't save/Cancel prompt and never discards silently.

### Document model, save and export
- The PDF is the document; there is no sidecar project file. Converted images/text/Office files are new unsaved PDFs.
- Edits stay in memory as undo steps; autosave writes a recovery snapshot every 60 s (`crates/ui-egui/src/persist/recovery.rs`). Encrypted documents stay encrypted on disk.
- Save (`⌘S`) writes an **incremental update appended to the same file**, preserving the original bytes and prior signatures; Save As is a full rewrite; writes are atomic through a staging file (`crates/automation/src/paths.rs`, `craft::atomic`). `doc_save` `full: true` forces the rewrite. If the file cannot be replaced in place, the edit stays unsaved and the reply says to use Save As.
- A full rewrite happens where it must: redaction, PDF/A conversion, password change, sanitize, Save As with garbage collection, or print imposition; signed documents are protected from optimizer rewrites.
- Export formats are chosen by extension: images `.png/.jpg/.tif`; Office/HTML `.docx/.pptx/.html/.htm/.rtf/.md/.markdown`; form/comment data `.xfdf/.fdf/.xml/.xdp/.csv/.txt`; text `.txt`; a print job goes to a printer name or a PDF path. Page-image export defaults to 150 dpi and runs on worker threads.

### Panels and keyboard
Panels: comments, bookmarks, pages (with its Page tools menu), fields, layers, attachments, signatures, accessibility, tags, search, compare.

`⌘K` command palette · `⌘F` find / `⇧⌘F` advanced search · `⇧⌘H` replace · `⌘G` / `⇧⌘G` next/previous match · `⌘Z` / `⇧⌘Z` undo/redo · `⌘S` / `⇧⌘S` save / save as · `⌘O` open · `⌘W` close · `⌘P` print · `⌘D` document properties · `⌘J` JavaScript console · `⌘B` add bookmark · `⌘,` preferences · `⌘L` full screen · `⌃⌘H` Read mode · `⌘3` fit visible · `⌘\` split view · `F8` show/hide toolbars and panels · `⌘R` rulers · `⌘+` / `⌘−` zoom in/out · `⌘0` page level · `⌘1` actual size · `⌘2` fit width · `⌘→` / `⌘←` next/previous page · `⌘⇧↑` / `⌘⇧↓` first/last page · `⌘⇧+` / `⌘⇧−` rotate view · `⌃Tab` next tab · `⌘[` / `⌘]` previous/next view · `⇧⌘N` go to page · `F11` full screen with menu bar (Windows/Linux; unbound on macOS). On Windows/Linux the command modifier is Ctrl. With a comment selected, arrow keys nudge it one screen pixel.
<!-- os:windows linux -->
On Windows and Linux read `⌘` as `Ctrl` and `⇧` as `Shift`. Read mode is `Ctrl+H` and the Comments panel is `Ctrl+M`.
<!-- os:end -->
