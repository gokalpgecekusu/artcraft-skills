# stencilcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

### Launch and settings

<!-- os:macos -->
**Launch.** `open -a "StencilCraft"` (binary `/Applications/StencilCraft.app/Contents/MacOS/StencilCraft`); `--version` must print `StencilCraft 0.1.1`. `--control PORT`
starts the control socket; a positional `.stencilcraft` opens it. The bundle has no `stencilcraft-cli` (get it below). Settings/data: `~/Library/Application Support/StencilCraft`.
<!-- os:end -->
<!-- os:windows -->
**Launch.** Start StencilCraft from the Start menu or run `"$env:ProgramFiles\StencilCraft\stencilcraft.exe"`; `--version` must print `StencilCraft 0.1.1`. `--control PORT` starts the socket; a positional `.stencilcraft` opens it. `stencilcraft-cli.exe` sits beside the app; settings: `%APPDATA%\StencilCraft` (portable zip uses `StencilCraftData` beside the exe). Set `STENCILCRAFT_NO_STARTUP_DIALOG=1` to keep Windows startup errors on stderr.
<!-- os:end -->
<!-- os:linux -->
**Launch.** Desktop menu or `stencilcraft` (deb/rpm), the AppImage, or `flatpak run ai.storyteller.stencilcraft`; `--version` must print `StencilCraft 0.1.1`. `--control PORT` starts the socket; a positional `.stencilcraft` opens it. Settings: `$XDG_CONFIG_HOME/stencilcraft` (default `~/.config/stencilcraft`); Flatpak keeps its own under
`~/.var/app/ai.storyteller.stencilcraft`.
<!-- os:end -->

Desktop flags: `--control PORT`, `--help`/`-h`, `--version`/`-V`, optional document path (unknown flags are treated as a path; check `--help`). `STENCILCRAFT_CONFIG_DIR`
relocates user state (empty disables it). Library, recovery and logs live under the settings root.

### Getting the CLI

`stencilcraft-cli --version` must print `stencilcraft-cli 0.1.1`; if it differs, the installed build wins — re-check counts/ids. Never install the CLI system-wide or with elevated/admin rights, and never replace a different-version CLI without telling the user.

<!-- os:macos -->
#### macOS

The app bundle does **not** contain `stencilcraft-cli`. Install from the release (`stencilcraft-cli-0.1.1-macos-aarch64.zip`, `-x86_64.zip` or `-universal.zip`,
checksummed in `SHA256SUMS.txt`), user-local:

```sh
V=0.1.1; ARCH=universal   # or aarch64 / x86_64, matching the download name
A="stencilcraft-cli-$V-macos-$ARCH.zip"
REL="https://github.com/storytold/stencilcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/stencilcraft-cli" "$HOME/.local/bin" && cd "$HOME/Downloads/stencilcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(shasum -a 256 "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
unzip -oq "$A"
install -m 0755 "stencilcraft-cli-$V-macos-$ARCH/stencilcraft-cli" "$HOME/.local/bin/stencilcraft-cli"
"$HOME/.local/bin/stencilcraft-cli" --version
```

Keep `~/.local/bin` on `PATH` (`export PATH="$HOME/.local/bin:$PATH"`); if `command -v stencilcraft-cli` already answers, check its version first.
<!-- os:end -->
<!-- os:windows -->
#### Windows

The MSI and portable zip include `stencilcraft-cli.exe` beside `stencilcraft.exe`; there is no separate Windows CLI zip. Try the installed copy first
(`"$env:ProgramFiles\StencilCraft\stencilcraft-cli.exe"`, or `Get-Command stencilcraft-cli.exe` if on PATH), then verify `--version`. With no install, download the
portable zip (`stencilcraft-0.1.1-windows-x64-portable.zip`; `arm64` also exists), verify its SHA-256 against `SHA256SUMS.txt`, and extract under Downloads:

```powershell
$v = '0.1.1'; $a = "stencilcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/stencilcraft/releases/download/v$v"
$dir = "$HOME\Downloads\stencilcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter 'stencilcraft-cli.exe' | Select-Object -First 1).FullName
& $cli --version
$env:Path = "$(Split-Path $cli);$env:Path"   # this session only
```

Windows PowerShell 5.1 strips embedded double quotes from arguments to an `.exe`; when passing `--command '<json>'`, escape each inner `"` as `\"` or use `pwsh`.
<!-- os:end -->
<!-- os:linux -->
#### Linux

The deb/rpm install `/usr/bin/stencilcraft-cli`; the tarball `stencilcraft-0.1.1-linux-x86_64.tar.gz` contains `stencilcraft-0.1.1-linux-x86_64/bin/stencilcraft-cli` (one wrapper folder, `bin/` not `usr/bin/`); the Flatpak puts it at
`/app/bin/stencilcraft-cli` (`flatpak run --command=stencilcraft-cli ai.storyteller.stencilcraft --version`). With no installed copy, unpack the tarball and verify it
against `SHA256SUMS.txt`:

```sh
V=0.1.1; ARCH=$(uname -m)   # x86_64 at this release
A="stencilcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/stencilcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/stencilcraft-cli" "$HOME/.local/bin" && cd "$HOME/Downloads/stencilcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
tar -xzf "$A"
CLI="$PWD/stencilcraft-$V-linux-$ARCH/bin/stencilcraft-cli"   # the tarball wraps everything in one folder; the .deb/.rpm put it in /usr/bin
install -m 0755 "$CLI" "$HOME/.local/bin/stencilcraft-cli"
"$HOME/.local/bin/stencilcraft-cli" --version
```

Keep `~/.local/bin` on `PATH`.
<!-- os:end -->

### Headless examples and workflow

Pipeline: **load → optional `--command`s → kerf → optional tile → export**; nothing is saved back to the source unless you write a file. Run in a scratch directory.

<!-- os:macos linux -->
```sh
stencilcraft-cli run --in examples/starter.stencilcraft --export out.svg
stencilcraft-cli run --in examples/starter.stencilcraft --apply-kerf 0.2 --kerf-join round --export out.dxf
stencilcraft-cli run --in examples/starter.stencilcraft --command '{"command":"shapes.replicate-fill","params":{"ids":[1],"gap_mm":3}}' --export out.gcode --preview
stencilcraft-cli run --in examples/starter.stencilcraft --tile-sheet 400x600 --overlap 10 --tile-marks --tile-prefix tiles/sheet --export ignored.svg
stencilcraft-cli tile-preview --in examples/poster.stencilcraft --sheet 400x600 --overlap 10 --marks --out tiles.svg
stencilcraft-cli import --in art.svg --out art.stencilcraft
stencilcraft-cli trace --in photo.png --out photo.stencilcraft --threshold 45 --mode detach
stencilcraft-cli cut --in examples/starter.stencilcraft --model cameo-4-pro --media vinyl --bbox
stencilcraft-cli machines --json
stencilcraft-cli mcp
stencilcraft-cli mcp --control 7979
```
<!-- os:end -->
<!-- os:windows -->
```powershell
stencilcraft-cli.exe run --in examples\starter.stencilcraft --export out.svg
stencilcraft-cli.exe run --in examples\starter.stencilcraft --apply-kerf 0.2 --kerf-join round --export out.dxf
stencilcraft-cli.exe run --in examples\starter.stencilcraft --export out.gcode --preview
stencilcraft-cli.exe run --in examples\starter.stencilcraft --tile-sheet 400x600 --overlap 10 --tile-marks --tile-prefix tiles\sheet --export ignored.svg
stencilcraft-cli.exe tile-preview --in examples\poster.stencilcraft --sheet 400x600 --overlap 10 --marks --out tiles.svg
stencilcraft-cli.exe import --in art.svg --out art.stencilcraft
stencilcraft-cli.exe trace --in photo.png --out photo.stencilcraft --threshold 45 --mode detach
stencilcraft-cli.exe cut --in examples\starter.stencilcraft --model cameo-4-pro --media vinyl --bbox
stencilcraft-cli.exe machines --json
stencilcraft-cli.exe mcp
stencilcraft-cli.exe mcp --control 7979
```
<!-- os:end -->

- **Kerf/tiling**: `--apply-kerf MM` overrides the document kerf for that run; exports apply stored kerf when `apply_to_exports` is on or a Cut operation sets `kerf_mm`.
  `--tile-sheet` writes `PREFIX-00.svg` (uses `--tile-prefix`, else the export path) and warns when artwork extends past the page in `page` scope; `--tile-bounds artwork`
  tiles artwork bounds instead.
- **G-code**: `--feed` (mm/min), `--power`/`--engrave-power` (0–1000), `--passes` (1–10), `--ramp`, `--laser-mode dynamic|constant`; per-operation power/speed/passes
  override export defaults when set. Warnings (skipped operations, clamped passes) go to stderr and appear in MCP/control results. `--preview` only summarizes a single
  `.gcode` export.
- **MCP/control**: register `stencilcraft-cli mcp` in an MCP client, or start `stencilcraft --control 7979` and run `stencilcraft-cli mcp --control 7979` to edit the open
  document. Typical flow: `doc_summary`, `kerf_apply {width_mm}`, `command_execute` or a dedicated tool, `tile_run`/`tile_preview`, `export_*`, `export_print_sheet`,
  `doc_save {path}`. Raw legacy connection: send `{"id":1,"method":"doc.summary"}\n` and read one JSON line (no token in 0.1.1).
- **Mechanical basics**: `.stencilcraft` is plain JSON with the version header; validate generated files by reopening. SVG is the most interoperable export; DXF is R2000
  ASCII with line segments; G-code is plain `G21`/`G90` with `M3`/`M4` power control. Keep jobs within the machine's documented area/force/speed — `cut` and
  `machine.dry_run` reject out-of-range values.
