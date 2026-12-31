# vectorcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Launch (macOS):**
```sh
open -a VectorCraft                                  # agent mode: Preferences › AI Integrations publishes the connection file
open -a VectorCraft --args --control 7979 --control-token-file "$HOME/.vectorcraft-control-token"
open -a VectorCraft --args --control 7979 --control-token <64-hex> --automation-read-root DIR --automation-write-root DIR
open -a VectorCraft --args --safe-mode --new-instance FILE
```
<!-- os:end -->
<!-- os:windows -->
**Launch (Windows, PowerShell):**
```powershell
$app = "$env:LOCALAPPDATA\Programs\ArtCraft\VectorCraft\vectorcraft.exe"   # all users: "$env:ProgramFiles\ArtCraft\VectorCraft\vectorcraft.exe"
& $app                                               # agent mode: Preferences › AI Integrations publishes the connection file
& $app --control 7979 --control-token-file "$HOME\.vectorcraft-control-token"
& $app --control 7979 --control-token-file "$HOME\.vectorcraft-control-token" --automation-read-root DIR --automation-write-root DIR
& $app --safe-mode --new-instance FILE
```
`vectorcraft.exe` is a window program, so the prompt returns at once. Pass a token file: do not rely on a token printed to stderr.
<!-- os:end -->
<!-- os:linux -->
**Launch (Linux):**
```sh
vectorcraft                                          # agent mode: Preferences › AI Integrations publishes the connection file
vectorcraft --control 7979 --control-token-file "$HOME/.vectorcraft-control-token"
vectorcraft --control 7979 --control-token-file "$HOME/.vectorcraft-control-token" --automation-read-root DIR --automation-write-root DIR
vectorcraft --safe-mode --new-instance FILE
flatpak run ai.storyteller.vectorcraft               # Flatpak install
./vectorcraft-0.27.0-linux-x86_64.AppImage           # AppImage
```
<!-- os:end -->

Desktop flags (`apps/vectorcraft/src/main.rs`; `apps/vectorcraft/src/automation_args.rs`): `--control <port>` (0 picks a free port; or `VECTORCRAFT_CONTROL_PORT`), `--control-token <64hex>` / `--control-token-file <file>` (or `VECTORCRAFT_CONTROL_TOKEN`/`_FILE`; a missing token file is created for you; omit both and a token is generated and printed to stderr), repeatable `--automation-read-root <dir>` / `--automation-write-root <dir>` (confine agent reads/writes; ignored with a warning without `--control`), `--in-window-menus`, `--safe-mode`, `--new-instance`, `--present-mode fifo|autovsync|novsync` / `--frame-latency 1..3` (`VECTORCRAFT_PRESENT_MODE`, `VECTORCRAFT_FRAME_LATENCY`), `--version`, `-h/--help`; extra arguments are files to open. Env: `VECTORCRAFT_CONFIG_DIR` (isolated profile — use this for agent runs), `VECTORCRAFT_NO_PREFS`, `WGPU_POWER_PREF` / `WGPU_ADAPTER_NAME`. With **no** `--control`, an open window serves agents when *Preferences › AI Integrations* has **Let AI agents use this window** and **Allow Agent Control** on (or the Launcher's *Settings › AI agents* switch with `AI-MCP`); that is controlled in Preferences, not by flags.
<!-- os:macos linux -->
The app creates a missing token file with mode `0600`.
<!-- os:end -->

### Getting the CLI

The CLI reads most fonts from its `fonts` folder and falls back to other fonts without it. **Do not separate the CLI from that folder.** `VECTORCRAFT_FONTS_DIR` points it at another folder.
<!-- os:macos windows -->
That folder sits beside the CLI.
<!-- os:end -->
<!-- os:linux -->
On Linux that folder is `share/vectorcraft/fonts`, next to the `bin` folder that holds the CLI (`crates/text/src/font_folder.rs`).
<!-- os:end -->

<!-- os:macos -->
#### macOS

The ArtCraft Launcher installs `VectorCraft.app`, and **the macOS bundle ships `vectorcraft-cli` at `/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli`** (`vectorcraft-cli 0.27.0`), so a launcher install already has a matching CLI — no separate download and nothing on `PATH`. The standalone release asset is the fallback for a missing or broken bundle: `vectorcraft-cli-0.27.0-macos-universal.zip` (175.1 MB / 175,116,377 bytes, SHA-256 `b9ec8f70eeb06ce7f3cab01f6018d52cab72d0b0c2f3839ab284138ab82b3329`).

Find it, in this order:

1. **Bundle copy (primary)** — `/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli --version` must report 0.27.0. Use the full path or add it to `PATH` for the session.
2. **On `PATH`** — `command -v vectorcraft-cli`; a different version means the CLI and app have drifted: re-read the version pin at the top of this skill before trusting ids.
3. **Install from the release** — user-local, no `sudo`:

```sh
APP_VER=0.27.0
REL="https://github.com/storytold/vectorcraft/releases/download/v$APP_VER"
ASSET="vectorcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/vectorcraft-cli" && cd "$HOME/Downloads/vectorcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
mkdir -p "$HOME/.local/share"
cp -R "vectorcraft-cli-$APP_VER-macos-universal" "$HOME/.local/share/"   # binary + fonts/
ln -s "$HOME/.local/share/vectorcraft-cli-$APP_VER-macos-universal/vectorcraft-cli" "$HOME/.local/bin/vectorcraft-cli"
"$HOME/.local/bin/vectorcraft-cli" --version
```
Expected SHA-256 (`SHA256SUMS.txt`): `b9ec8f70eeb06ce7f3cab01f6018d52cab72d0b0c2f3839ab284138ab82b3329  vectorcraft-cli-0.27.0-macos-universal.zip`. `~/.local/bin` must be on `PATH`: `export PATH="$HOME/.local/bin:$PATH"`.

**Do not copy the binary alone.** Keep it with its `fonts` folder, and link to the binary instead of moving it. If `ln` reports an existing file, check its `--version` and ask the user before replacing it.

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, never replace an existing `vectorcraft-cli` of a different version without telling the user.
<!-- os:end -->

<!-- os:windows -->
#### Windows

The MSI and the `-portable.zip` both put `vectorcraft-cli.exe` beside the app, with its `fonts` folder (`packaging/windows/package.ps1`). Nothing goes on `PATH`.

1. **MSI install (primary):** `%LOCALAPPDATA%\Programs\ArtCraft\VectorCraft\vectorcraft-cli.exe` by default, or `C:\Program Files\ArtCraft\VectorCraft\vectorcraft-cli.exe` for an all-users install. For a custom folder, read `InstallDir` under `Software\VectorCraft` in `HKCU` or `HKLM`.
2. **On `PATH`:** `Get-Command vectorcraft-cli -ErrorAction SilentlyContinue`. A different version means the CLI and app have drifted: re-read the version pin at the top of this skill before trusting ids.
3. **Portable zip:** `vectorcraft-0.27.0-windows-x64-portable.zip` (266,568,577 bytes, SHA-256 `266fddfe5984af7d2d67183237dae39714e0439e0dcc752afadce85b6728f1e3`). An `arm64` zip also ships.

```powershell
$v = '0.27.0'; $a = "vectorcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/vectorcraft/releases/download/v$v"
$dir = "$HOME\Downloads\vectorcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter vectorcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

A portable copy keeps its settings in `VectorCraftData\` beside its executables because `portable.txt` sits there. Its first run copies an existing `%APPDATA%\VectorCraft` into that folder (`apps/vectorcraft/src/profile.rs`). The portable CLI therefore does not see an installed window's `agent-connection.json`: drive an MSI-installed app with the MSI's CLI.

Leave `vectorcraft-cli.exe` in its folder, beside `fonts`, and call it by full path. Never replace an existing `vectorcraft-cli.exe` of a different version without telling the user.

The commands in this file call `vectorcraft-cli` by name. In each new PowerShell session, point that name at your copy:

```powershell
$cli = "$env:LOCALAPPDATA\Programs\ArtCraft\VectorCraft\vectorcraft-cli.exe"   # or the path of the portable copy
Set-Alias vectorcraft-cli $cli
vectorcraft-cli --version
```
<!-- os:end -->
<!-- os:linux -->
#### Linux

The Linux packages ship `vectorcraft-cli` with the app and its fonts. Find it, in this order:

1. **Installed package (primary):** the deb and rpm install `/usr/bin/vectorcraft-cli`, with fonts in `/usr/share/vectorcraft/fonts`. `command -v vectorcraft-cli` finds it, and it must report 0.27.0. A different version means the CLI and app have drifted: re-read the version pin at the top of this skill before trusting ids.
2. **Flatpak:** `flatpak run --command=vectorcraft-cli ai.storyteller.vectorcraft --version`. The sandbox sees Pictures and a few read-only folders, not the home folder. Ask the user to grant any other folder the work needs.
3. **AppImage:** `./vectorcraft-0.27.0-linux-x86_64.AppImage --cli --version`. A symlink to the AppImage named `vectorcraft-cli` also starts the CLI.
4. **Tarball:** `vectorcraft-0.27.0-linux-x86_64.tar.gz` (257,403,200 bytes, SHA-256 `1d1beaa36fb701c503a2b4973bd9d9a402f355779b6b688e3755a8483a2e18f7`). The snippet also picks the `aarch64` tarball on an ARM machine.

```sh
V=0.27.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="vectorcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/vectorcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/vectorcraft-cli" && cd "$HOME/Downloads/vectorcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name vectorcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/vectorcraft-cli"
```

**Do not copy the binary alone.** Keep the unpacked folder whole and link to the binary. `~/.local/bin` must be on `PATH`: `export PATH="$HOME/.local/bin:$PATH"`. If `ln` reports an existing file, check its `--version` and ask the user before replacing it. Never `sudo`; installing a deb or rpm is the user's step.
<!-- os:end -->

Building from source is a developer path only: set `VECTORCRAFT_EMBED_FONTS=1` for `cargo install --path apps/vectorcraft-cli --locked`, or the CLI reads fonts from the checkout's build folder (`docs/mcp.md` › From a checkout).

**Core workflow concepts:** one document per tab or floating window (`ui.inspect` lists `documents`/`activeDocument`); each has artboards, layers and stable-id objects (layer/sublayer objects addressable as `object/{lid}` over MCP); units are points, y down, origin at first artboard top-left; new document is 612 × 792 (`docs/mcp.md`). Selection plus a key object drive most commands; most accept `ids`. Artboards take options via `artboard.setProps`; ruler guides are objects (`guide.add`, `view.guides.*`). Workspaces override Stroke/Type units; Smart Connectors bind ends to shape/symbol ports; Repeaters fill a boundary with copies in a grid or another layout; Create Font maps character-named artboards (`A`/`U+0041`) to glyphs.

**Open → edit → save/export:** open via File › Open / `app.open` / `open_file` (any `OPEN_EXTS`, 65 extensions); save via Save/Save As (`SAVE_FORMATS`; native saves write `version` 5 by default and accept `compress`, `version` 5..1, `preview` ≤1024 px (default on), `precision: 0..9`, `separateArtboards`) — a document opened from or saved as SVG/PDF keeps that format on Save, and `warnings` report losses. Export with `document.export` (PDF/`.ai` one page per artboard; SVG/SVGZ/EPS one file per chosen artboard; rasters one artboard unless `useArtboards`, optional `rect` crops). **Always read `warnings`** — PDF `scaled_down`/`too_large` and contour-gradient flattening appear there. In the open window, an export over existing files can return `{"pending": "replaceFiles"}`: ask the user, then use `ui.dialog.confirm` or `ui.dialog.cancel` (`docs/control-protocol.md`).

**Scripts:** put `.js`/`.mjs`/`.jsx` files in the `Scripts` folder beside the preferences (File › Scripts lists them) or call `script.run {path}` / `{source}`. In the app a run returns `{running: true, name}` and reports later through `ui.inspect`'s `scriptReport`; headless it returns the full report (`ok`, `changed`, `written`, `log`, `fuelUsed`, `hostCalls`, `slowestCommands`, `console`, `dialogs`). `script.stop` rolls the documents back. Read `script.check`'s report before running an unfamiliar `.jsx`.

**Keyboard shortcuts:** never guess them. The command catalogue carries each command's shortcut: `vectorcraft-cli commands`, MCP `list_commands`, control `engine.commands`. Shortcut sets import/export as `.kys` (`shortcutset` commands). In shortcut strings, `Cmd` is Ctrl and `Option` is Alt on Windows and Linux. Note ⌘0 (Ctrl+0) is **Fit Artboard in Window** (the canvas view's own Fit on Screen does not take that chord).

<!-- os:macos -->
**Settings folder (macOS):** `Application Support/VectorCraft/` under home.
<!-- os:end -->
<!-- os:windows -->
**Settings folder (Windows):** `%APPDATA%\VectorCraft\`, or `VectorCraftData\` beside a portable copy.
<!-- os:end -->
<!-- os:linux -->
**Settings folder (Linux):** `$XDG_CONFIG_HOME/vectorcraft/`, or `~/.config/vectorcraft/` when that variable is unset. A Flatpak install keeps it at `~/.var/app/ai.storyteller.vectorcraft/config/vectorcraft/`.
<!-- os:end -->

**Preferences / agent-visible folders:** the settings folder holds `config.toml`, legacy `ui.json` imported, `agents.json`, plus Swatches, Graphic Styles, Fonts, Plug-ins, Scripts, Startup Scripts, PDF Presets, Proof Setups, Color Profiles, `Custom Dictionary.txt`, Data Recovery, logs and `Script Grants.json`. Agent mode adds `agent-connection.json` (port, pid, token file, app version) and owner-only `agent-control.token`; edit/remove only while VectorCraft is closed (`apps/vectorcraft/src/{prefs_dir,agent_settings}.rs`; `crates/mcp/src/agents.rs`).
