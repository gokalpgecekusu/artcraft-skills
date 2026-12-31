# figcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Launch.** Installed app: `/Applications/FigCraft.app` (bundle `ai.storyteller.figcraft`);
`open -a FigCraft [file.figcraft]` opens a file. The bundle declares the `figcraft` document type,
SVG, Sketch, `.fig`/`.jam` and image types, and the `figcraft://` URL scheme
(`packaging/macos/Info.plist.in`). To pass flags, run the binary inside the bundle:

```sh
"/Applications/FigCraft.app/Contents/MacOS/FigCraft" --control 7979 WORK/project/app.figcraft
"/Applications/FigCraft.app/Contents/MacOS/FigCraft" --control 7979 \
    --automation-read-root WORK/project --automation-write-root WORK/project/out
"/Applications/FigCraft.app/Contents/MacOS/FigCraft" --fresh
```
<!-- os:end -->
<!-- os:linux -->
**Launch.** Installed app (Linux): `figcraft` (`/usr/bin/figcraft` from the `.deb` or `.rpm`;
`bin/figcraft` in the tarball). `figcraft file.figcraft` opens a file. The AppImage and the Flatpak
(`flatpak run ai.storyteller.figcraft`) start the same app. To pass flags:

```sh
figcraft --control 7979 WORK/project/app.figcraft &
figcraft --control 7979 --automation-read-root WORK/project --automation-write-root WORK/project/out &
figcraft --fresh &
```

The settings folder (`<settings folder>` below) is `~/.config/FigCraft`, or
`$XDG_CONFIG_HOME/FigCraft`; `FIGCRAFT_CONFIG_DIR` names another. The control token file is
`<settings folder>/control/<port>.token` (`apps/figcraft/src/services.rs`).
<!-- os:end -->
<!-- os:windows -->
**Launch.** Installed app (Windows): `%LOCALAPPDATA%\Programs\ArtCraft\FigCraft\figcraft.exe`
(installed for one account, the default) or `C:\Program Files\ArtCraft\FigCraft\figcraft.exe` (for
everyone). `Start-Process figcraft` opens an installed copy (the MSI registers `figcraft.exe` under
App Paths), and `Start-Process figcraft -ArgumentList '"C:\path to\file.figcraft"'` opens a file.
The MSI registers the `.figcraft` document type and adds FigCraft to Open with for SVG, Sketch,
`.fig`/`.jam`, PNG and JPEG (`packaging/windows/figcraft.wxs`). To pass flags:

```powershell
Start-Process figcraft -ArgumentList '--control 7979 WORK\project\app.figcraft'
Start-Process figcraft -ArgumentList '--control 7979 --automation-read-root WORK\project --automation-write-root WORK\project\out'
Start-Process figcraft -ArgumentList '--fresh'
```

The settings folder (`<settings folder>` below) is `%APPDATA%\FigCraft`; `FIGCRAFT_CONFIG_DIR` names
another. The control token file is `%APPDATA%\FigCraft\control\<port>.token`
(`apps/figcraft/src/services.rs`).
<!-- os:end -->

`--control <port>` starts the loopback JSON-lines control server (or `FIGCRAFT_CONTROL_PORT`);
its per-launch token is written to the settings folder, and every connection must send it on its
first request. `--automation-read-root` / `--automation-write-root` (repeatable) confine every file
the channel and windows may read or write; `--automation-allow-server <ws://|wss://…>` (repeatable,
requires a root) lets a confined window join, publish to and reconnect on that server. Any unknown
option — including a mistyped root flag — stops the app at startup (`apps/figcraft/src/args.rs`).
`--fresh` (or holding Shift at start on Windows/macOS/X11) skips the last session. A local path or
an invite link (`figcraft://join?…`) opens or joins it.

### Getting the CLI

<!-- os:macos -->
The launcher installs `FigCraft.app`, and the bundle **also ships the CLI** in its `MacOS` folder
(276 MB; `packaging/macos/package.sh`); a pre-0.20 bundle does not, and then the release zip below
is the route. Use it directly:

```sh
CLI="/Applications/FigCraft.app/Contents/MacOS/figcraft-cli"
"$CLI" --version            # figcraft-cli 0.21.0
```

Find it, in this order:

1. **In the bundle** — the `figcraft-cli` in `/Applications/FigCraft.app`'s `MacOS` folder. This
   is the version matched to the app; prefer it.
2. **On `PATH`** — `command -v figcraft-cli`. A different version means the CLI and app have
   drifted; re-read the version pin at the top of this skill before trusting ids.
3. **From the release** — the universal zip is also published as
   `figcraft-cli-0.21.0-macos-universal.zip`, **116.9 MB** (122,560,796 bytes), SHA-256
   `e07575ec28a6d822f2233983c6024c3457c151a453e27b486255443e1289a21f` (`SHA256SUMS.txt`), at
   `https://github.com/storytold/figcraft/releases/download/v0.21.0/figcraft-cli-0.21.0-macos-universal.zip`.
   Verify the checksum, then install to `~/.local/bin` (never `sudo` into `/usr/local`, never
   unzip into `/Applications`).

The same release step, run as a script when the app is not installed or the release CLI is wanted:

```sh
APP_VER=0.21.0; A="figcraft-cli-$APP_VER-macos-universal.zip"
REL="https://github.com/storytold/figcraft/releases/download/v$APP_VER"
mkdir -p "$HOME/Downloads/figcraft-cli" "$HOME/.local/bin" && cd "$HOME/Downloads/figcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1); got=$(shasum -a 256 "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
unzip -oq "$A"
mkdir -p "$HOME/.local/bin" && install -m 0755 "figcraft-cli-$APP_VER-macos-universal/figcraft-cli" "$HOME/.local/bin/figcraft-cli"
"$HOME/.local/bin/figcraft-cli" --version
```

<!-- os:end -->
<!-- os:linux -->
**Linux.** The `.deb`, `.rpm` and tarball ship `figcraft-cli` beside `figcraft`, and the AppImage
bundles it (`packaging/linux/package.sh`, `docs/mcp.md`). Find it, in this order:

1. **Installed package**: `command -v figcraft-cli` (`/usr/bin/figcraft-cli` from the `.deb` or
   `.rpm`). A different version from the pin means the build has drifted; re-read the pin first.
2. **AppImage**: `/path/to/FigCraft.AppImage cli <args>` runs the bundled `figcraft-cli`.
3. **Flatpak**: `flatpak run --command=figcraft-cli ai.storyteller.figcraft --version`
   (`packaging/linux/flatpak-bundle.sh`).
4. **From the release**: the tarball for your CPU, user-local, no `sudo`:

```sh
V=0.21.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="figcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/figcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/figcraft-cli" && cd "$HOME/Downloads/figcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name figcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

The recipes below write `figcraft-cli`. From the tarball, run
`export PATH="$(dirname "$CLI"):$PATH"` first.

For an MCP client, give the full path of `figcraft-cli` as the command and the agent folder as both
roots. The default folder is `~/Documents/ArtCraft/Agents/FigCraft`. With the AppImage, the command
is the AppImage, and `cli` and `mcp` are the first two arguments.
<!-- os:end -->
<!-- os:windows -->
The MSI and the portable zip both put `figcraft-cli.exe` beside `figcraft.exe`
(`packaging/windows/figcraft.wxs`, `packaging/windows/package.ps1`). The MSI does not add it to
`PATH`. Find it, in this order:

1. **Installed for one account** (the default): `$env:LOCALAPPDATA\Programs\ArtCraft\FigCraft\figcraft-cli.exe`
2. **Installed for everyone**: `$env:ProgramFiles\ArtCraft\FigCraft\figcraft-cli.exe`
3. **On `PATH`**: `Get-Command figcraft-cli -ErrorAction SilentlyContinue`. A different version means
   the CLI and app have drifted; re-read the version pin at the top of this skill before trusting ids.
4. **From the release**: the x64 portable zip (Windows PowerShell 5.1, no administrator rights):

```powershell
$v = '0.21.0'; $a = "figcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/figcraft/releases/download/v$v"
$dir = "$HOME\Downloads\figcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter figcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The portable zip carries a `portable` file, so this copy keeps its settings in `config\` beside the
exes (`apps/figcraft-cli/src/live.rs`). Its `mcp` reads the agents switch from there, not from the
installed app. To drive an installed app's window, use the installed `figcraft-cli.exe`.

The recipes below write `figcraft-cli`. Set `$cli` to the path you found and call `& $cli`, or run
`Set-Alias figcraft-cli $cli` once so they work as written. Save script files as UTF-8 without a BOM
(`[IO.File]::WriteAllText`); `-Encoding utf8` in 5.1 adds a BOM and `run` rejects it.

For an MCP client, give the full path of `figcraft-cli.exe` as the command and the agent folder as
both roots. The default folder is `Documents\ArtCraft\Agents\FigCraft`; this prints its path:
`Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'ArtCraft\Agents\FigCraft'`.
<!-- os:end -->

Building from source (`cargo install --path apps/figcraft-cli --locked`) is a developer path only.

**CLI surface** (`apps/figcraft-cli/src/args.rs`, `docs/cli.md`):

```
figcraft-cli info app.figcraft [--json]                 # + missingFonts per file
figcraft-cli diff a.figcraft b.figcraft [--json]        # round-trip check; exit 1 on a count change
figcraft-cli export app.figcraft -o exports/ --scale 2  # one file per top-level frame
figcraft-cli export app.figcraft -o icons/ --layout ios # .imageset folders for an app project
figcraft-cli export app.figcraft -o out.fig --strict    # fail instead of omitting content
figcraft-cli export retro.figcraft -o retro.jam         # board export, experimental
figcraft-cli export app.figcraft -o clip.mp4 --scale 2  # page Motion timeline as H.264 MP4
figcraft-cli convert in.xd out.figcraft [--strict]      # .xd, both ways
figcraft-cli convert screen.json app.figcraft --library kit.figcraft  # relink library instances
figcraft-cli render app.figcraft -o page.png --scale 2  # png, jpg or webp out
figcraft-cli run build.json --in base.figcraft --out result.figcraft
figcraft-cli commands --json [--filter autoLayout]      # live catalog
figcraft-cli mcp --automation-read-root IN --automation-write-root OUT
```

Every subcommand takes `--no-system-fonts`; `FIGCRAFT_FONT_STAND_INS` names custom stand-ins.
Exit codes: bad arguments 2, failures 1, success 0. `--scale` ≤64; `render` fits pages to
16384 px; PDF bleed ≤2 in; `--output-intent` implies `--cmyk`. `--layout` takes a folder, conflicts
with `--format`/`--scale`, ≤1,000 files. `--format` accepts
`png|jpg|svg|webp|pdf|xml|fig|jam|penpot|mp4|webm`; `--strict` covers `fig`, `jam`, `penpot`, XML,
`mp4`, `webm`. `mcp` requires both automation roots except deprecated `--attach`. No colour-profile
or JPG-quality CLI flag: use `file.export {colorProfile, quality}` via `run`/MCP.

**Commands validate, they do not coerce.** Unknown parameter names are refused rather than ignored
(`crates/engine/src/cmd.rs` `refuse_unknown_params`), a fractional `index` or invalid `dashes` is an
error, and a motion value that does not fit its property is refused — read the error instead of
assuming the edit landed.

**Document model.** One process shows several **windows**, each with its own **tabs** (optional
named/coloured/folded tab groups), panels and canvas; a first run opens the **home screen**
(Recents, Online, Templates, project folders/favourites, search). Files are documents with pages and
per-tab unsaved changes. A `.figcraft` carries a **kind**: `design` (default) or `board`
(`crates/doc/src/board.rs` `FileKind`). Boards get a bottom toolbar, no Design panel by default and
a contextual bar above the selection, and refuse prototyping/Developer Mode; design files refuse
`board.*`.

**Round trip.** Open (`.figcraft`/`.json`/`.fig`/`.jam`/`.sketch`/`.penpot`/`.xd`/`.svg`/`.csv`
on a board/image or camera raw; video placed as an image fill) → edit (UI, CLI `run`, control/
agents channel, MCP) → **Save** (`.figcraft`, atomic) → export (PNG/JPG/WebP/SVG/PDF/XML/HTML,
`.fig`, `.jam`, `.csv`, `.md`, `.penpot`, app layouts, Motion GIF/MP4/WebM/CSS/JSON/SVG). Never
save in-place over an imported `.fig`; a refreshed file reloads only in clean tabs (`file.refresh`).

**Keyboard shortcuts**: do not invent them. The machine-readable list is `figcraft-cli commands
--json` (each command's `shortcut`) or MCP `list_commands`, generated from
`crates/engine/src/keymap.rs` — **172 `k(` binding rows in 12 groups** plus **38 gesture rows**.
Users can rebind via the Keyboard shortcuts panel or `pref.shortcut`, and export/import a
`figcraft.shortcuts` file; read the *current* binding from the catalog rather than assuming the
default. `docs/ui-parity.md` tracks the documented rows and drift. Board bindings include Q sticky
(in design files Q selects matching variants), B shapes, X connector, M marker, U highlighter,
E eraser, W washi tape, `` ` `` code block, hold Y for the stamp/emote wheel, Cmd/Ctrl+Enter
mind-map child, Shift+Cmd/Ctrl+Enter sibling/next sticky.
<!-- os:windows -->
On Windows, read `Cmd` as `Ctrl` and `Option` as `Alt`. Some commands have their own Windows keys
(`crates/engine/src/keymap.rs`), so the catalog read on this machine is the list to trust.
<!-- os:end -->
<!-- os:linux -->
On Linux, read `Cmd` as `Ctrl` and `Option` as `Alt`. Some commands have their own keys there
(`crates/engine/src/keymap.rs`), so the catalog read on this machine is the list to trust.
<!-- os:end -->
