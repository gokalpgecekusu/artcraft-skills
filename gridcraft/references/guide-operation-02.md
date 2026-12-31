# gridcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### MCP
<!-- os:macos linux -->
```sh
claude mcp add gridcraft -- gridcraft-cli mcp                     # headless in-process session
claude mcp add gridcraft-app -- gridcraft-cli mcp --connect 7979 # drive the visible app (loopback only)
claude mcp remove gridcraft      # undo a registration — gridcraft-app likewise; the app and its files stay
```
<!-- os:end -->
<!-- os:windows -->
Register the CLI by its full path. `$cli` holds it (see *Getting the CLI*).

```powershell
claude mcp add gridcraft '--' $cli mcp                        # headless in-process session
claude mcp add gridcraft-app '--' $cli mcp --connect 7979     # drive the visible app (loopback only)
claude mcp remove gridcraft      # undo a registration (gridcraft-app likewise); the app and its files stay
```
<!-- os:end -->
<!-- os:linux -->
With a Flatpak, register `flatpak run --command=gridcraft-cli ai.storyteller.gridcraft mcp` as the command.
<!-- os:end -->
Results are one text block holding pretty JSON; failures set `isError: true`. Unknown tools and missing/wrong arguments are JSON-RPC `-32602`; malformed JSON `-32700`; unknown methods `-32601`; a message over 16 MB is `-32600` and dropped. `--connect` refuses a non-loopback address (`PermissionDenied`) because the token travels in plain TCP. The remote backend uses a 30 s socket timeout: after a timeout, re-read the state instead of retrying blind. `list_windows` enumerates open workbook windows.

### Control channel (drive the running app)
<!-- os:macos -->
```sh
GridCraft --sample sales --control 7979
# stderr prints the token file path (or use --control-token / GRIDCRAFT_CONTROL_TOKEN)
```
<!-- os:end -->
<!-- os:linux -->
```sh
gridcraft --sample sales --control 7979
# stderr prints the token file path (or use --control-token / GRIDCRAFT_CONTROL_TOKEN)
```
<!-- os:end -->
<!-- os:windows -->
```powershell
& "$env:LOCALAPPDATA\Programs\ArtCraft\GridCraft\gridcraft.exe" --sample sales --control 7979
# The app writes the token to %USERPROFILE%\.gridcraft\control-7979.token. Do not print it.
gridcraft-cli send 7979 ui.screenshot '{\"path\":\"shot.png\"}'   # send signs in by itself
```
<!-- os:end -->

A raw client sends newline-delimited JSON to 127.0.0.1:7979. The **first line must authenticate** with the token:

```json
{"id":0,"method":"auth","params":{"token":"<token>"}}
{"id":1,"method":"engine.execute","params":{"command":"cell.set","params":{"cell":"B2","input":"=SUM(A1:A9)"}}}
{"id":2,"method":"engine.execute","params":{"command":"insert.wordArt","params":{"text":"Q4","at":"D2"}}}
{"id":3,"method":"ui.screenshot","params":{"path":"shot.png"}}
```
- **Authentication is required**: a connection that does not authenticate first is closed, as is one that later sends a malformed line. The first line must arrive within 10 s and be at most 4 KiB; at most 16 connections may wait to authenticate; later lines are capped at 64 MiB. `gridcraft-cli send` reads the token file automatically.
- Run `ui.inspect` first (ribbon tab, editor, dialog, Backstage page, message, grid rect, scroll, perf, windows) and act on what it shows; `ui.screenshot` needs a presented frame. `ui.window.*` and `ui.selectionMode` are UI-only commands (desktop).
- Limits: 10,000 queued synthetic pointer events and 8 MiB of synthetic input (pointer, key, text, move share the budget; text alone 1 MiB); the server waits 60 s for the UI, then reports a timeout. A request the client abandoned is dropped unrun; one already started may finish — read the cell/state before retrying.
- The port binds localhost only and is token-authenticated; do not expose it. `ui.dialog.confirm` sends exactly what the dialog's OK sends.

### Document model and save/export flow
- **One native window per workbook window**: `view.newWindow` shares the workbook, `view.arrangeAll` tiles, `window.list`/`window.close` manage windows, `view.switchWindows`/`window.activate` switch workbooks. Sheet tabs at the bottom. File opens the Backstage with **9 pages**: home, new (three samples), open (recents), info, saveAs, print, export, options, account.
- Save (`file.save`, `file.saveAs`, ⌘S, ⇧⌘S): the extension picks the format — `.xlsx` (default), `.csv`, `.tsv`, `.json`, `.html`, `.pdf`; a `.pdf` save exports the sheet and leaves the document dirty. `file.saveBytes {format}` returns base64 without writing.
- Exports: `file.exportPdf`, `file.exportCsv`, `file.exportHtml`, `file.printPreview`, and on the desktop `ui.printSettings` / `ui.printSubmit` (native jobs via `craft-print`).
- Opening a `.xls`/`.xlsb`/`.ods` produces `<name> (imported).xlsx` with no save path; a `.slk` keeps its name and path, so a later Save is refused — **Save As `.xlsx` first**. Opening an already-open path switches to it; a password-decrypted workbook also has no save path.

### Keyboard essentials
<!-- os:windows linux -->
On Windows and Linux read `⌘` and `⌃` as `Ctrl`, `⌥` as `Alt` and `⇧` as `Shift`.
<!-- os:end -->
- **72 shortcut bindings on command specs** (F3 Paste Names, Ctrl+8 Show Outline Symbols, Ctrl+Shift+U formula bar, Ctrl+. next corner), plus **5 macOS-only overrides**, plus a wider keymap table for number formats, borders, F-keys and Alt/Option combinations (`crates/ui-egui/src/keymap.rs`). The keymap is layout-aware: digits go by position (Ctrl+Shift+4 = currency) and punctuation by the character typed.
- Essentials: ⌘S save, ⇧⌘S Save As, ⌘O open, ⌘N new, ⌘W close, ⌘Z undo, ⌘Y redo; ⌘B/⌘I/⌘U; ⌘1 Format Cells; ⌘D fill down, ⌘R fill right; ⌃E Flash Fill; ⌘T table; ⌘K link; Ctrl+Shift+L filter; F2 edit; F3 Paste Name; Ctrl+Shift+4 currency; Ctrl+Shift+7 outline border; Ctrl+` show formulas; F9 calculate; Ctrl+[ / Ctrl+] precedents/dependents; Ctrl+6 hide/show objects; Ctrl+8 outline symbols; Ctrl+. next corner; Ctrl+Shift+U formula bar.
- **Quick Analysis and selection modes:** Ctrl+Q (Control+Q on macOS) opens Quick Analysis; **F8** extends the selection, **Shift+F8** adds to it.
- Key tips: F10 (or left Alt on Windows/Linux/BSD), then sequence letters; **413 sequences** cover every ribbon tab, including the Excel 2003 menu paths.
