# cadcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Launch.** The GUI binary is CADCraft.app's `Contents/MacOS/CADCraft`; launch with `open -a "CADCraft"`. CADCraft's MCP `--launch` runs `open -a CADCraft --args --control PORT`.
<!-- os:end -->
<!-- os:windows -->
**Launch.** Start CADCraft from the Start menu, or run `cadcraft.exe` from its install folder: `& "$env:LOCALAPPDATA\Programs\ArtCraft\CADCraft\cadcraft.exe"`. It is a GUI program, so a console may not show its output. The `--connect … --launch` option cannot start it here: start `cadcraft.exe --control PORT` yourself.
<!-- os:end -->
<!-- os:linux -->
**Launch.** Start CADCraft from the desktop menu, or run `cadcraft` (deb, rpm), `bin/cadcraft` in the unpacked tarball, the AppImage file, or `flatpak run ai.storyteller.cadcraft`. The `--connect … --launch` option cannot start it here: start `cadcraft --control PORT` yourself.
<!-- os:end -->

Start flags: `--control <port>` (or `CADCRAFT_CONTROL_PORT`), `--sample`, `--new-window` (Windows: force a new window), `--version`/`-V`/`-h`, positional drawing paths; an unknown flag is a usage error (exit 2); `--dwg-worker` is internal (a copy of the binary started for one DWG — never call it yourself). CADCraft need not be running for `cadcraft-cli` or headless MCP.

Environment variables that matter: `CADCRAFT_CONTROL_PORT`, `CADCRAFT_CONFIG_DIR` (empty = no settings folder), `CADCRAFT_LOCALE`, `CADCRAFT_SYSTEM_CURSOR=1`, `CADCRAFT_STENCIL` (`0` = no stencil buffer for old drivers that show a black window; `1` = keep it on every attempt; unset drops it if a start can't draw), `CADCRAFT_X11=1` (XWayland instead of native Wayland), `CADCRAFT_TITLEBAR=app|system` (GNOME Wayland title bar, also **Options ▸ Display ▸ Use system title bar**), `CADCRAFT_FONTALT`/`CADCRAFT_FONTFALLBACK`, `CADCRAFT_CAP_HEIGHT`, `CADCRAFT_SHXPATH`, `CADCRAFT_MAX_DXF_TAGS`, `CADCRAFT_VSYNC`, `CADCRAFT_NO_NATIVE_MENU`, `WGPU_BACKEND`, `RUST_LOG`. CLI-only: `CADCRAFT_CORPUS_DIR`, `CADCRAFT_CORPUS_STRICT=1` for `roundtrip`.

<!-- os:macos -->
**Settings/state.** The settings folder is `~/Library/Application Support/CADCraft/`.
<!-- os:end -->
<!-- os:windows -->
**Settings/state.** The settings folder is `%APPDATA%\CADCraft\`. The portable zip ships a `portable.txt` beside `cadcraft.exe`, so that copy uses `CADCraftData` beside the executable.
<!-- os:end -->
<!-- os:linux -->
**Settings/state.** The settings folder is `$XDG_CONFIG_HOME/cadcraft/`, by default `~/.config/cadcraft/`. A Flatpak keeps its own copy under `~/.var/app/ai.storyteller.cadcraft`.
<!-- os:end -->

That folder holds `logs/cadcraft.log` (rotated, 16 MiB cap), `autosave/` (`.sv$` DXF copies plus per-instance `.lock`), `support/` (AutoLISP startup files), `crash-reports/`, `plotstyles/` (JSON plot style tables), `workspace.json`, and while the Launcher's AI agents switch is on `agent-connection.json`, `agent-control.token`, `agent-settings.json`. The user profile — profile variables, **ALIASEDIT aliases/alias file**, right-click settings, colours, interface scale, **block-library list**, **`saveVersion`** — is `cadcraft.profile`; interface prefs, including **shortcuts**, are `cadcraft.prefs`. The `--control` token file lives outside it.

**Document model.** One window, many drawings: each has a file tab and model/paper spaces; `document.switch {index}` switches, `close {index}`/`closeall` close, Window ▸ Next/Previous Drawing (`document.next`/`document.prev`, Ctrl+Tab/Ctrl+Shift+Tab) cycle. Tool Sets, Layers, Properties and External References dock and float as OS windows; QuickCalc is a floating palette (Cmd+8); layout tabs stay stable when Tool Sets toggle. OPTIONS has seven tabs: Display, Open and Save, Drafting, Selection, User Preferences, Profiles, AI Agents (a hint until the Launcher's AI agents switch is available).

**Keyboard shortcuts (from source — do not invent others).** Engine `.key()` values and `builtin_shortcuts` (`crates/ui-egui/src/menus.rs`): Cmd+N new, Cmd+O open, Cmd+S save, Cmd+Shift+S save as, Cmd+W close, Cmd+P plot, Cmd+Z/Cmd+Shift+Z undo/redo, Cmd+Y redo, Cmd+C/V/X clipboard, Cmd+Shift+C copy with base point, Cmd+Shift+V paste as block, Cmd+A select all, Cmd+Shift+A PICKSTYLE, Delete clear selection, Ctrl+Tab/Ctrl+Shift+Tab next/previous drawing, F3 osnap, F5 (or Cmd+E) isoplane, F7 grid, F8 ortho, F9 snap, F10 polar, F11 object snap tracking, F12 dynamic input. UI-only: Cmd+1 Properties, Cmd+3 Tool Sets, Cmd+8 QuickCalc, Cmd+9 command line, Cmd+F Find and Replace, F1 command reference, F2 command history, Cmd+Q quit, and Ctrl+= / Ctrl++ / Ctrl+- (Cmd on macOS) step the interface scale by a tenth while Ctrl+0 resets it. **Tools ▸ Customize ▸ Keyboard Shortcuts...** edits the map: any command can take one, a user shortcut beats the built-in one, conflicts are reassigned and reported, clipboard keys/Delete/Cmd+Q are fixed, and the JSON form is `engine.execute {"command":"ui.shortcuts","params":{"set":{"line":"Cmd+L"}}}` (running app, desktop or web; not headless; `reset` clears the user map).
<!-- os:windows linux -->

Read `Cmd` in this skill as `Ctrl` on this system, and `Option` as `Alt` (`crates/ui-egui/src/menus.rs` `shortcut_label`). The engine and `ui.shortcuts` still spell it `Cmd`.
<!-- os:end -->

**Right-click.** While a command runs, a quick right-click is Enter and holding it (default 250 ms) opens the shortcut menu; Options ▸ User Preferences ▸ **Right-Click Customization** sets hold time (100–2000 ms) and Default/Edit/Command modes. Profile keys: `rightClickDuration`, `rightClickDefault`, `rightClickEdit`, `rightClickCommand` (`menu`, `repeat`, `enter`, `menuWithOptions`). Options ▸ **Reset** restores the interface arrangement.

**Open/save/export flow.** Open filters DWG/DXF/DWT, SVG/SVGZ **and PDF** (PDF page 1 becomes a new drawing); Save offers DXF, DWG, DWT, SVG, PNG, PDF. On macOS dialogs are **sheets**: the answer arrives later, one at a time (a second request is refused), applied to the asking drawing (or refused with a status message if closed). QSAVE/SAVE of an opened file writes its own format/version and first keeps the previous file as `.bak`; **File ▸ Default Save Format (`saveVersion`, 2000–2018, default 2018) sets the version Save As and Export write, for opened drawings too**; SAVEAS `{path, version?, binary?, portableFonts?, overwrite?}` (`portableFonts` reports missing Windows styles in `nonPortableFonts`) and QSAVE `{path?, overwrite?}` refuse to overwrite a file changed on disk since opened/last saved unless `overwrite: true`, and refuse while REFEDIT is active (finish with REFCLOSE); the save panel cannot pick a version per file. `document.bytes {format, version, binary, portableFonts?}` returns base64 without touching a file. EXPORT writes dxf|dwg|svg|png|pdf; **PLOT takes format from path extension** and refuses an unknown one; PNG/SVG hold one sheet; EXPORTPDF always writes PDF; PUBLISH one PDF per sheet; PDFBOOK builds ISO A-series books from frame polylines. Web saves are downloads unless a host page or the file-provider bridge takes them.

### Getting the CLI (ships with the app; not on PATH by default)

<!-- os:macos -->
#### macOS

`CADCraft.app` holds `cadcraft-cli` beside `CADCraft` at `/Applications/CADCraft.app/Contents/MacOS/cadcraft-cli` but does not put it on `PATH`. The GitHub release also publishes `cadcraft-cli-0.22.1-macos-universal.zip` (checksummed in its `SHA256SUMS.txt`) at `https://github.com/storytold/cadcraft/releases/download/v0.22.1/cadcraft-cli-0.22.1-macos-universal.zip`; *command not found* means "not on PATH yet".

1. **On `PATH`** — `command -v cadcraft-cli`; `cadcraft-cli --version` must report 0.22.1 (every subcommand takes `--version`). A different version is CLI drift: re-check ids with `cadcraft-cli commands`.
2. **Bundle copy** — `/Applications/CADCraft.app/Contents/MacOS/cadcraft-cli --version` must report `cadcraft-cli 0.22.1 (<hash>)`; use full path or link it user-locally:

```sh
BUNDLED="/Applications/CADCraft.app/Contents/MacOS/cadcraft-cli"
mkdir -p "$HOME/.local/bin" && ln -sf "$BUNDLED" "$HOME/.local/bin/cadcraft-cli"
export PATH="$HOME/.local/bin:$PATH"   # add to your shell profile to keep it
```

3. **Install from the release** — only when the app is missing: download the zip and `SHA256SUMS.txt`, verify `shasum -a 256`, unzip, `install -m 0755` the `cadcraft-cli` into `~/.local/bin`. Never `sudo` into `/usr/local`, never unzip into `/Applications`, never replace a different-version `cadcraft-cli` without telling the user. Linux/Windows packages ship the CLI inside the app package.

This is the "app not installed, or you want the release CLI" route:

```sh
APP_VER=0.22.1; A="cadcraft-cli-$APP_VER-macos-universal.zip"
REL="https://github.com/storytold/cadcraft/releases/download/v$APP_VER"
mkdir -p "$HOME/Downloads/cadcraft-cli" "$HOME/.local/bin" && cd "$HOME/Downloads/cadcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1); got=$(shasum -a 256 "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
unzip -oq "$A"
mkdir -p "$HOME/.local/bin" && install -m 0755 "cadcraft-cli-$APP_VER-macos-universal/cadcraft-cli" "$HOME/.local/bin/cadcraft-cli"
"$HOME/.local/bin/cadcraft-cli" --version
```
<!-- os:end -->
<!-- os:windows -->
#### Windows

The MSI installer and portable zip hold `cadcraft-cli.exe` beside `cadcraft.exe`. The release
publishes no separate Windows CLI zip. The installer does not add its folder to `PATH`, so
*command not found* means "not on PATH yet".

1. **On `PATH`**: `Get-Command cadcraft-cli.exe`, then `--version` must report 0.22.1. A different
   version is CLI drift: re-check ids with `cadcraft-cli commands`.
2. **Installed copy**: the installer defaults to the current account and also offers an install for
   everyone.

   ```powershell
   $cli = "$env:LOCALAPPDATA\Programs\ArtCraft\CADCraft\cadcraft-cli.exe"
   if (-not (Test-Path $cli)) { $cli = "$env:ProgramFiles\ArtCraft\CADCraft\cadcraft-cli.exe" }
   & $cli --version
   $env:Path = "$(Split-Path $cli);$env:Path"   # this session only
   ```

3. **Download the portable zip** when the app is missing, in Windows PowerShell:

```powershell
$v = '0.22.1'; $a = "cadcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/cadcraft/releases/download/v$v"
$dir = "$HOME\Downloads\cadcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter cadcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

Then run `$env:Path = "$(Split-Path $cli);$env:Path"` so the examples below find it. Never unzip
into `C:\Program Files`, and never replace a different-version `cadcraft-cli.exe` without telling
the user. The project README lists the installers and executables as code-signed.
<!-- os:end -->
<!-- os:linux -->
#### Linux

The deb, rpm, Flatpak, Arch and tarball packages hold `cadcraft-cli`. The release publishes no
separate Linux CLI archive.

1. **On `PATH`**: `command -v cadcraft-cli`, then `--version` must report 0.22.1. A deb or rpm
   install puts it at `/usr/bin/cadcraft-cli`. A different version is CLI drift: re-check ids with
   `cadcraft-cli commands`.
2. **Flatpak**: `flatpak run --command=cadcraft-cli ai.storyteller.cadcraft --version`. The sandbox
   limits which files it can reach.
3. **AppImage**: it starts the desktop app only. Use step 4 for the CLI.
4. **Download the tarball** when the app is missing:

```sh
V=0.22.1; ARCH=$(uname -m)   # x86_64 or aarch64
A="cadcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/cadcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/cadcraft-cli" && cd "$HOME/Downloads/cadcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name cadcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

To call it by name, link it: `mkdir -p ~/.local/bin && ln -s "$CLI" ~/.local/bin/cadcraft-cli`,
with `~/.local/bin` on `PATH`. Never `sudo` into `/usr/local`, and never replace a different-version
`cadcraft-cli` without telling the user.
<!-- os:end -->
