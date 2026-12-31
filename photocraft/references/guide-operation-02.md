# photocraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Headless CLI

<!-- os:macos linux -->
```sh
photocraft-cli convert in.pdf out.pcraft [--pdf-dpi 300] [--pdf-pages 2-7] [--pdf-editable]
photocraft-cli convert in.psd out.pcraft [--format <ext>] [--quality 1-100] [--tiff-layers] \
    [--tiff-compression none|lzw|zip] [--tiff-transparency on|off] [--tiff-pyramid] \
    [--jpeg-format baseline|optimized|progressive] [--pcraft-full-composite] \
    [--metadata all|none|scrub] [--no-maximize-compatibility] \
    [--tga-bits 24|32] [--dpx-bits 8|10|12|16] [--dds-compression none|bc1|bc2|bc3] [--dds-mipmaps] \
    [--in-place] [--approve-high-memory] [--gpu|--no-gpu]
photocraft-cli info out.pcraft [--compact] [--detail]   # JSON: size, mode, depth, layer tree, warnings
photocraft-cli run in.png --cmd layer.new.layer --params '{"name":"Ink"}' \
                        --cmd filter.blur.gaussianBlur --params '{"radius":3}' \
                        --out out.psd <same export flags>
photocraft-cli run --new '{"width":800,"height":600,"background":"white"}' --cmd document.inspect --out new.pcraft
photocraft-cli batch --actions actions.json [--action <name>] --in ./raw --out ./graded [--format jpg] [--in-place]
photocraft-cli droplet job.pcdroplet ./images [--out ./done]
photocraft-cli commands [--json] [--filter blur]
photocraft-cli mcp [--headless | --when-closed launch|headless|error] \
                   [--bridge 127.0.0.1:7878] [--control-token <hex> | --control-token-file <path>] \
                   [--automation-read-root <dir>]... [--automation-write-root <dir>]
photocraft-cli serve [--port <port>] [--control-token <hex> | --control-token-file <path>] \
                   [--automation-read-root <dir>]... [--automation-write-root <dir>]
```
<!-- os:end -->
<!-- os:windows -->
Windows PowerShell 5.1 strips plain double quotes from arguments to an `.exe`, so write each one as `\"` inside single quotes.

```powershell
photocraft-cli convert in.pdf out.pcraft [--pdf-dpi 300] [--pdf-pages 2-7] [--pdf-editable]
photocraft-cli convert in.psd out.pcraft [--format <ext>] [--quality 1-100] [--tiff-layers] [--tiff-compression none|lzw|zip] [--tiff-transparency on|off] [--tiff-pyramid] [--jpeg-format baseline|optimized|progressive] [--pcraft-full-composite] [--metadata all|none|scrub] [--no-maximize-compatibility] [--tga-bits 24|32] [--dpx-bits 8|10|12|16] [--dds-compression none|bc1|bc2|bc3] [--dds-mipmaps] [--in-place] [--approve-high-memory] [--gpu|--no-gpu]
photocraft-cli info out.pcraft [--compact] [--detail]   # JSON: size, mode, depth, layer tree, warnings
photocraft-cli run in.png --cmd layer.new.layer --params '{\"name\":\"Ink\"}' --cmd filter.blur.gaussianBlur --params '{\"radius\":3}' --out out.psd <same export flags>
photocraft-cli run --new '{\"width\":800,\"height\":600,\"background\":\"white\"}' --cmd document.inspect --out new.pcraft
photocraft-cli batch --actions actions.json [--action <name>] --in .\raw --out .\graded [--format jpg] [--in-place]
photocraft-cli droplet job.pcdroplet .\images [--out .\done]
photocraft-cli commands [--json] [--filter blur]
photocraft-cli mcp [--headless | --when-closed launch|headless|error] [--bridge 127.0.0.1:7878] [--control-token <hex> | --control-token-file <path>] [--automation-read-root <dir>]... [--automation-write-root <dir>]
photocraft-cli serve [--port <port>] [--control-token <hex> | --control-token-file <path>] [--automation-read-root <dir>]... [--automation-write-root <dir>]
```
<!-- os:end -->

Behaviour that bites: each `--params` belongs to the `--cmd` before it; `run` needs exactly one of `<FILE>` or `--new`, and at least one `--cmd` or `--out`; command results are one JSON line each on stdout while warnings go to stderr; `convert`/`run` refuse an `<OUT>` that is the `<IN>` unless `--in-place`; `batch` refuses an `--out` equal to `--in` and fails the file whose nested action fails; `--quality` sets JPEG and lossy WebP (without it WebP is lossless); `--metadata none` omits XMP and text, `scrub` also drops EXIF and resolution (flat raster output only); `--pdf-dpi` must be a positive finite number, `--pdf-pages` is 1-based, and a range beyond the page count is refused by name; an operation the memory gate refuses needs `--approve-high-memory` here, or `file.approveMemory` over automation. `mcp` without `--headless` prefers the open app when agents are allowed and otherwise obeys When PhotoCraft Is Closed; `--bridge` and `serve --port` refuse automation roots/token flags they cannot honour.

### Document and window model

One window holds the open documents as tabs (the control channel exposes them as `window.document.<index>` in tab order, active one checked); `ui.window.open` adds an extra window. On Windows and Linux a second launch hands its files to the running instance as new tabs; `--new-instance` and any `--control` launch start a separate process (macOS relies on LaunchServices). A PDF opens as one document whose artboards hold the pages side by side, 80 px apart.

### Open / save / export flow

- Open: File › Open (`Cmd+O`), drag-and-drop, the launch commands above, `photocraft-cli`, or `app.open`/`doc.open` over automation. `.pdf` (and PDF-flavoured `.ai`) opens page-by-page as raster artboards; use the CLI for page ranges, DPI and editable import. Save (`Cmd+S`) writes back to the document's own PSD/PSB/`.pcraft`; Save As (`Cmd+Shift+S`) picks the format from the extension — `.pcraft` for lossless native, PSD/PSB for Photoshop handoff, any writable codec extension for flat output, `.pdf` for one flattened page, `.cin`, `.iff`, `.jls`, `.jxl` (lossless), `.dds`. A document opened through a read root outside the write root needs an explicit Save As.
- Over the control channel/MCP use `app.open`/`app.save` (desktop) or `doc.*` (serve/MCP) with paths **relative to the automation roots** (or absolute beneath one); see [the refused ambient commands and confinement limits](guide-limitations.md). Embedded smart objects are the exception that works: `layer.smartObjects.editContents`, `saveContents`, `convertToLayers` run pathless.
- Modal workspaces gate menu invocation: while the RAW Develop workspace (`filter.cameraRaw`), Liquify, Content-Aware Fill, Filter Gallery or Adaptive Wide Angle is open, `ui.menu.invoke` refuses every other item and accepts only that workspace's `{"ui":{…}}` requests — finish with `{"ui":{"commit":true}}` or `{"ui":{"cancel":true}}` first (`docs/control-protocol.md`). `engine.execute` is *not* gated.
- Keyboard shortcuts: authoritative tables are `crates/engine-core/src/shell_commands.rs` (shell + tool defaults) and the menu catalogue. Examples: `Cmd+O`/`Cmd+S`/`Cmd+Shift+S`, `Cmd+Shift+A` RAW Develop Filter, `Cmd+Alt+Shift+W` Export As, `Cmd+F` Search…, `Cmd+J` Layer via Copy, `Cmd+D` Deselect, `F5` Brush Settings, `F6` Color, `F7` Layers. Photoshop `.kys` sets import/export through `edit.keyboardShortcuts`; Edit › Toolbar opens Customize Toolbar. On Windows and Linux, `Cmd` is `Ctrl` and `Option` is `Alt`.

### State on disk

- Settings: the settings folder holds `config.toml`, legacy `preferences.json`, `Presets/` with `.pcbrushes`, `actions.json`, gradient/style presets, `.asl` style libraries and `ui.ron`. Override with `PHOTOCRAFT_CONFIG_DIR`; portable mode (`portable.txt` or `PhotoCraft.portable` beside the executable) keeps everything in `<exe dir>/PhotoCraftData` (`apps/photocraft/src/app_dirs.rs`).
<!-- os:macos -->
- **Settings folder:** `~/Library/Application Support/Photocraft/`.
- **Recovery folder:** `~/Library/Application Support/Photocraft/Recovery/`.
<!-- os:end -->
<!-- os:linux -->
- **Settings folder:** `$XDG_CONFIG_HOME/photocraft/`, or `~/.config/photocraft/` when that variable is unset. A Flatpak install keeps its data under `~/.var/app/ai.storyteller.photocraft/`.
- **Recovery folder:** `$XDG_STATE_HOME/photocraft/Recovery/`, or `~/.local/state/photocraft/Recovery/` when that variable is unset (`apps/photocraft/src/app_dirs.rs`).
<!-- os:end -->
<!-- os:windows -->
- **Settings folder:** `%APPDATA%\Photocraft\`.
- **Recovery folder:** `%LOCALAPPDATA%\Photocraft\Recovery\`.
<!-- os:end -->
- **Agent files**: `agent-control.token` (the control token) and `agent-connection.json` (port + pid, removed when the connection stops) live in the same settings folder when the app serves agents without `--control`.
<!-- os:macos linux -->
- `agent-control.token` has mode 0600.
<!-- os:end -->
- Crash recovery: the recovery folder holds `<key>.pcraft` directory bundles plus `<key>.json` metadata, offered at the next launch and deleted when the document is saved or closed. A portable copy or a `PHOTOCRAFT_CONFIG_DIR` override keeps `Recovery/` with its settings. Autosave interval is preference `fileHandling.autosaveMinutes`, default 10, valid 1–240.
