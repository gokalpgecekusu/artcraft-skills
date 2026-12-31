# lightcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Getting the CLI

<!-- os:macos -->
The ArtCraft Launcher installs `LightCraft.app`, and that bundle carries a CLI of its own beside the app
executable — `LightCraft.app/Contents/MacOS/lightcraft-cli`, which reports the app's version. The app's GitHub
release also publishes the CLI on its own, `lightcraft-cli-0.24.0-macos-universal.zip` (**177,166,072 bytes ≈
169.0 MB**, SHA-256 `86146f61052007796b433d8e8e06a5de44379bbfa70c9699af7afe283fcfad53`; single-architecture
`-macos-aarch64.zip` and `-macos-x86_64.zip` also ship), which is what you want for a `lightcraft-cli` on `PATH`
without the app.

Find it, in this order:

1. **On `PATH`** — `command -v lightcraft-cli`. If it answers, `lightcraft-cli --version` must report
   0.24.0. A different version means the CLI and the app have drifted: re-read the pin at the top
   before trusting ids.
2. **Beside the app** — `/Applications/LightCraft.app/Contents/MacOS/lightcraft-cli`. Prefer this over the
   release asset when the app is installed: it is the build that shipped with it. Symlink or `install` it into
   `~/.local/bin` if you want it on `PATH`:
   `ln -sf "/Applications/LightCraft.app/Contents/MacOS/lightcraft-cli" "$HOME/.local/bin/lightcraft-cli"`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.24.0
REL="https://github.com/storytold/lightcraft/releases/download/v$APP_VER"
ASSET="lightcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/lightcraft-cli" && cd "$HOME/Downloads/lightcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "lightcraft-cli-$APP_VER-macos-universal/lightcraft-cli" "$HOME/.local/bin/lightcraft-cli"
"$HOME/.local/bin/lightcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing
`lightcraft-cli` of a different version without telling the user.
<!-- os:end -->
<!-- os:windows -->
The MSI and the portable zip both put `lightcraft-cli.exe` beside `lightcraft.exe`. Neither adds it to `PATH`.

Find it, in this order:

1. **Installed copy (primary):** `%LOCALAPPDATA%\Programs\ArtCraft\LightCraft\lightcraft-cli.exe` by default, or `C:\Program Files\ArtCraft\LightCraft\lightcraft-cli.exe` for an all-users install. For a custom folder, read `InstallDir` under `Software\LightCraft` in `HKCU` or `HKLM`.
2. **On `PATH`:** `Get-Command lightcraft-cli -ErrorAction SilentlyContinue`. It must report 0.24.0. A different version means the CLI and the app have drifted: re-read the pin at the top before trusting ids.
3. **Portable zip:** `lightcraft-0.24.0-windows-x64-portable.zip` (174,732,312 bytes, SHA-256 `c5e574d2b5740d30c55ae7b29ebeb6f2adaf0d97d76cd411c7b24b4f3256158b`; `lightcraft-0.24.0-windows-arm64-portable.zip` ships for ARM).

```powershell
$v = '0.24.0'; $a = "lightcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/lightcraft/releases/download/v$v"
$dir = "$HOME\Downloads\lightcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter lightcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The commands in this file call `lightcraft-cli` by name. In each new PowerShell session, point that name at your copy:

```powershell
$cli = "$env:LOCALAPPDATA\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"   # or the path of the portable copy
Set-Alias lightcraft-cli $cli
lightcraft-cli --version
```

The portable zip ships `portable.txt`, so a copy run from it keeps settings (and cache) in `LightCraftData\` beside the executables when writable, else `%APPDATA%\LightCraft` (`LIGHTCRAFT_CONFIG_DIR` overrides). Never replace an installed `lightcraft-cli.exe` of a different version without telling the user.
<!-- os:end -->
<!-- os:linux -->
The Linux packages ship `lightcraft-cli` beside `lightcraft`. Find it, in this order:

1. **Installed package (primary):** the deb and rpm install `/usr/bin/lightcraft-cli`. `command -v lightcraft-cli` finds it, and `lightcraft-cli --version` must report 0.24.0. A different version means the CLI and the app have drifted: re-read the pin at the top before trusting ids.
2. **Flatpak:** run it inside the sandbox with `flatpak run --command=lightcraft-cli ai.storyteller.lightcraft --version`. Use this CLI for a Flatpak app, because the app keeps its data in its own folder. The sandbox may not reach every folder.
3. **Tarball:** `lightcraft-0.24.0-linux-x86_64.tar.gz` (174,132,499 bytes, SHA-256 `d350154b80d9f28b03f3f7df3d3d252c425a5934005fcee23aed6d1609739f87`); `lightcraft-0.24.0-linux-aarch64.tar.gz` ships for ARM. The snippet also picks the `aarch64` tarball on an ARM machine.

The AppImage starts the app only, so use the tarball for a CLI on an AppImage system.

```sh
V=0.24.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="lightcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/lightcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/lightcraft-cli" && cd "$HOME/Downloads/lightcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name lightcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/lightcraft-cli"
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"`. If `ln` reports an existing file, check its `--version` and ask the user before replacing it. Never `sudo`; installing a deb or rpm is the user's step.
<!-- os:end -->

Building from source (`cargo install --path apps/lightcraft-cli --locked`) is a developer path only — full Rust toolchain, minutes of compiling; prefer the installed or released binary.

Use the CLI and the app from the same release (`docs/mcp.md` "From an installed release").

**Window/document model.** One process = one open library; a main window (grid or Detail) plus an optional second window (`⌘F11`). There are no per-photo documents and no tabs. Switching libraries is File ▸ Open Library… (`app.openLibrary`, `⌘O`) or File ▸ New Library… (`app.newLibrary`); if a library cannot be opened, the app starts an empty session and asks (`ui.inspect` → `libraryProblem`). Pointing Open Library at a Lightroom catalog folder (or a `Backups` folder) offers the importer instead (`docs/control-protocol.md`; `docs/lightroom-catalog-import.md`).

**Keyboard (do not invent others).** Views: `G` grid, `D` detail, `N` survey, `⇧C` compare, `⇧R` reference, `⌘⌥3` map, `F` full-screen preview, `⇧L` Lights Out, `⇧F` filter bar, `/` filmstrip, `F6`/`F7`/`F8` filmstrip/left/right panel, `⇧Tab` Hide All Panels, `\` Filter Bar in grids (Show Original in Detail), `Space` opens the active photo from a grid (in Detail it toggles zoom). Panels/tools: `⌘1`–`⌘6` open Light, Color, Effects, Detail, Optics and **Lens Blur** edit sections; `E` Edit, `C` Crop & Rotate, `M` Masking, `H` Remove, `I` Info, `K` Keywords, `⌘K` Add Keywords (Map view: Lock Markers), `⇧P` Presets, `⇧V` Versions, `B`/`L`/`R`/`W` brush/linear/radial/WB picker, `A` aspect lock (crop) / Visualize Spots, `S` soft proof (in grids `S` toggles the stack), `Shift+S` stack set-top. View aids: `Z` zoom, `J` clipping, `Shift+O` crop overlay, `⇧H` tool overlay, `⌘J` View Options, `⌘I` info overlay, `⌥F` focus point, `Y`/`⇧Y`/`⌥Y` before/after. Rating: `0`–`5`, `6`–`9` labels (pressing the same label key again clears it), `P` pick, `X` reject, `U` unflag, `` ` `` cycle flag, `[`/`]` step rating, `⌘↑`/`⌘↓` flag up/down, `⇧0-9/P/X/U` apply-and-advance. Keywords: `⌥1`–`⌥9` apply a set member, `⌥0`/`⌥⇧0` next/previous set. Albums: `⌘⇧←`/`⌘⇧→` Move Earlier/Later in Custom Order. Misc: `Enter` open/done, `Esc` back, `⌘Z` undo, `⌘L` Enable Filters, `Alt+Shift+A` Auto Fix, `⌘⌥⇧C`/`⌘⌥⇧V` copy/paste metadata, `⌘⇧I` import, `⌘⇧E` Edit in PhotoCraft, `⌘⌥E` Edit in Other Editor, `⌘P` print, `⌘⌥↵` slideshow. **All keys are user-remappable** (`app.setShortcut`); `⌘,` and `⌘Q` are reserved (`docs/ui-parity.md` "Shortcuts"). On Windows and Linux, `⌘` (`Cmd`) is `Ctrl` and `⌥` (`Option`) is `Alt`.

**Open / save / export.** Import with File ▸ Import Photos… (`⌘⇧I`, `file.addPhotos`), Import from Folder… (`file.addFolder`), or by passing paths on the command line; files dropped on the window go through the import review (`ui.dropFiles` reproduces that headlessly). There is nothing to "save": each command persists; `⌘S` (`photo.saveMetadataToFile`) writes sidecars, and File ▸ Automatically Write Changes into XMP (`library.toggleAutoWriteXmp`) drives `library.xmpPreferences`. Export with File ▸ Export… (`dialog.export`), Photo ▸ Edit In (`⌘⇧E` / `⌘⌥E`), File ▸ Contact Sheet PDF…, File ▸ Print… (`⌘P`; writes a colour-managed PDF), View ▸ Export Slideshow…, or the equivalent commands. The photo export itself is always `app.export` with the options above (`crates/engine/src/export.rs`).
