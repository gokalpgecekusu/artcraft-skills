# gridcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
### macOS launch, flags, environment
- `open -a GridCraft`; `open -a GridCraft book.xlsx` — Finder double-clicks and `open` arrive as Apple events, and dropped files open too.
- The bundle's binary is `Contents/MacOS/GridCraft`.
- Settings/logs: `Library/Application Support/GridCraft/` in the user's home — `ui.json`, `prefs.json`, `logs/gridcraft.log` rotated to `gridcraft.1.log`/`gridcraft.2.log`, 16 MiB cap.
<!-- os:end -->
<!-- os:windows -->
### Windows launch, flags, environment
- Start `gridcraft.exe` from the install folder: `& "$env:LOCALAPPDATA\Programs\ArtCraft\GridCraft\gridcraft.exe" book.xlsx`. An install for everyone is in `C:\Program Files\ArtCraft\GridCraft`. Double-clicked and dropped files open too.
- `gridcraft.exe` is a windowed program. Read the version from `ProductVersion`, not from `--version` output.
- Settings/logs: `%APPDATA%\GridCraft\`, for the portable zip too. It holds `ui.json`, `prefs.json` and `logs\gridcraft.log` rotated to `gridcraft.1.log`/`gridcraft.2.log`, 16 MiB cap.
<!-- os:end -->
<!-- os:linux -->
### Linux launch, flags, environment
- `gridcraft` or `gridcraft book.xlsx` after a `.deb` or `.rpm` install. A tarball copy starts as `bin/gridcraft`, a Flatpak as `flatpak run ai.storyteller.gridcraft`, and an AppImage by running the file.
- Settings/logs: `$XDG_CONFIG_HOME/gridcraft/`, else `~/.config/gridcraft/`. It holds `ui.json`, `prefs.json` and `logs/gridcraft.log` rotated to `gridcraft.1.log`/`gridcraft.2.log`, 16 MiB cap.
<!-- os:end -->

- The app takes only `[--control PORT [--control-token TOKEN]] [--sample budget|sales|grades] [--] [files…]`, plus `--version`/`-V`, which prints `GridCraft 0.20.0` and exits. **`--` ends the options**: everything after it is a file. There is **no `--help`**: any unrecognised flag becomes a file path and starts the GUI, so do not pass one. **Never pass the internal `--sandbox-launch`, `--sandbox-confined`, `--sandbox-probe-child` or `--sandbox-report` flags**, or the Launcher's `--launch-profile`/`--profile-root` (a stable build refuses the nightly profile with exit 2).
- **Nightly builds are a different app** (`GridCraft Nightly`, own profile/icons): they refuse `--control`/`--control-token`, own a separate preference/token folder, and are launched only by the ArtCraft Launcher. Do not expect a nightly to serve a control channel.
- Environment: `GRIDCRAFT_CONTROL_PORT=<port>`, **`GRIDCRAFT_CONTROL_TOKEN=<token>`** (the control channel requires it), `GRIDCRAFT_NO_PREFS=1` (agent test runs: no preferences or log file), `GRIDCRAFT_NO_NATIVE_MENU`, `GRIDCRAFT_SYSTEM_TITLEBAR=1`, `RUST_LOG` (default `warn,gridcraft*=info`).

<!-- os:macos -->
### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `GridCraft.app`; it does not put `gridcraft-cli` on your `PATH`.
It ships **no** CLI binary inside the bundle — the bundle holds only `GridCraft` — so a
launcher-only install has no `gridcraft-cli` at all. The CLI is published on the app's GitHub
release as `gridcraft-cli-0.20.0-macos-universal.zip` at
`https://github.com/storytold/gridcraft/releases/download/v0.20.0/gridcraft-cli-0.20.0-macos-universal.zip`,
so `gridcraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v gridcraft-cli`. If it answers, `gridcraft-cli --version` must report
   the version this skill was written against (0.20.0). A different version means the CLI and the
   app have drifted: re-check `gridcraft-cli commands` before trusting ids.
2. **Bundle copy** — Skip it: `find "/Applications/GridCraft.app" -name 'gridcraft-cli'` finds
   nothing, so go to step 3.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.20.0
REL="https://github.com/storytold/gridcraft/releases/download/v$APP_VER"
ASSET="gridcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/gridcraft-cli" && cd "$HOME/Downloads/gridcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "gridcraft-cli-$APP_VER-macos-universal/gridcraft-cli" "$HOME/.local/bin/gridcraft-cli"
"$HOME/.local/bin/gridcraft-cli" --version
```

The zip holds one folder with the universal (x86_64 + arm64) executable plus licences and
README. `~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `gridcraft-cli` of a different version without telling the user. Building from source
(`cargo install --path apps/gridcraft-cli --locked`) is a developer path only — full Rust toolchain,
minutes of compiling; prefer the release binary above.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI (it ships with the Windows app)

The MSI and the portable zip both put `gridcraft-cli.exe` beside `gridcraft.exe`. Neither adds it to
`PATH`, so *command not found* means "look in the app folder", not "not supported".

Find it, in this order:

1. **Installed copy.** The default folders are `%LOCALAPPDATA%\Programs\ArtCraft\GridCraft` (current user,
   the MSI default) and `%ProgramFiles%\ArtCraft\GridCraft` (everyone). The registry names the folder:

```powershell
$dir = (Get-ItemProperty HKCU:\Software\GridCraft, HKLM:\Software\GridCraft -ErrorAction SilentlyContinue).InstallDir | Select-Object -First 1
if ($dir) { $cli = Join-Path $dir 'gridcraft-cli.exe'; & $cli --version }
```

2. **On `PATH`**: `Get-Command gridcraft-cli -ErrorAction SilentlyContinue`.
3. **Unpack the portable zip** from the release:

```powershell
$v = '0.20.0'; $a = "gridcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/gridcraft/releases/download/v$v"
$dir = "$HOME\Downloads\gridcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter gridcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

`gridcraft-cli --version` must report the version this skill matches (0.20.0). A different version means
the CLI and this skill have drifted: re-check `gridcraft-cli commands` before trusting ids.

The rest of this skill writes `gridcraft-cli`. In the same PowerShell session, run
`Set-Alias gridcraft-cli $cli` first.

Rules: never unzip into `Program Files`, and never replace an existing `gridcraft-cli.exe` of a different
version without telling the user. Building from source (`cargo install --path apps/gridcraft-cli --locked`)
is a developer path only, with a full Rust toolchain and minutes of compiling; prefer the release binary above.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI (it ships with the Linux app)

The `.deb`, `.rpm`, tarball and Flatpak all carry `gridcraft-cli`.

Find it, in this order:

1. **Installed package or `PATH`**: `command -v gridcraft-cli`. The `.deb` and `.rpm` install
   `/usr/bin/gridcraft-cli`. `gridcraft-cli --version` must report the version this skill matches (0.20.0).
   A different version means the CLI and this skill have drifted: re-check `gridcraft-cli commands`.
2. **Flatpak**: `flatpak run --command=gridcraft-cli ai.storyteller.gridcraft --version`. The Flatpak
   sandbox reaches your Documents and Downloads folders, so keep workbooks there. The AppImage starts only
   the app, so use the tarball with it.
3. **Unpack the release tarball**, user-local, no `sudo`. The binaries need glibc 2.35 or newer:

```sh
V=0.20.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="gridcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/gridcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/gridcraft-cli" && cd "$HOME/Downloads/gridcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name gridcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
export PATH="$(dirname "$CLI"):$PATH"   # for this shell, so `gridcraft-cli` works below
```

Rules: never unpack into `/usr`, and never replace an existing `gridcraft-cli` of a different version
without telling the user. Building from source (`cargo install --path apps/gridcraft-cli --locked`) is a
developer path only, with a full Rust toolchain and minutes of compiling; prefer the release binary above.
<!-- os:end -->

### CLI usage

<!-- os:macos linux -->
```sh
gridcraft-cli info book.xlsx [--json]
gridcraft-cli convert in.xls out.xlsx [--sheet Sales]     # input may be .xls/.xlsb/.ods/.slk/CSV/TSV/HTML;
                                                          # output .xlsx/.csv/.tsv/.json/.html/.pdf by extension
gridcraft-cli eval '=XLOOKUP("b",{"a","b"},{1,2})'        # → 2
gridcraft-cli eval '=GETPIVOTDATA("Sum of Sales",Sheet2!A3,"Region","East")' --in book.xlsx
gridcraft-cli cat book.xlsx --range A1:F20 [--formulas|--csv]
gridcraft-cli run --in book.xlsx --cmd 'cell.set={"cell":"D2","input":"=B2*C2"}' \
    --cmd 'analysis.addTotal={"range":"D2:D20"}' --out book.xlsx --print A1:D5
gridcraft-cli check corpus/ --json --tolerance 1e-9       # calc oracle + XLSX round-trip fidelity
gridcraft-cli sandbox-check                               # does this machine confine a helper process?
gridcraft-cli commands --search chart                     # every command and its params doc
gridcraft-cli functions --category statistical            # function list with signatures
gridcraft-cli send 7979 engine.execute '{"command":"home.bold","params":{"range":"A1:C1"}}'
```
<!-- os:end -->
<!-- os:windows -->
Windows PowerShell 5.1 drops the double quotes inside an argument, so write them as `\"`. Put steps in a
script file, saved as UTF-8 without a byte order mark.

```powershell
gridcraft-cli info book.xlsx                              # add --json for JSON
gridcraft-cli convert in.xls out.xlsx --sheet Sales       # input may be .xls/.xlsb/.ods/.slk/CSV/TSV/HTML;
                                                          # output .xlsx/.csv/.tsv/.json/.html/.pdf by extension
gridcraft-cli eval '=XLOOKUP(\"b\",{\"a\",\"b\"},{1,2})'  # → 2
gridcraft-cli --% eval "=GETPIVOTDATA(\"Sum of Sales\",Sheet2!A3,\"Region\",\"East\")" --in book.xlsx
gridcraft-cli cat book.xlsx --range A1:F20                # add --formulas or --csv
$steps = @'
cell.set={"cell":"D2","input":"=B2*C2"}
analysis.addTotal={"range":"D2:D20"}
'@
[IO.File]::WriteAllText((Join-Path $PWD 'steps.jsonl'), $steps)
gridcraft-cli run --in book.xlsx --script steps.jsonl --out book.xlsx --print A1:D5
gridcraft-cli check corpus/ --json --tolerance 1e-9       # calc oracle + XLSX round-trip fidelity
gridcraft-cli sandbox-check                               # exits 2: Windows has no sandbox
gridcraft-cli commands --search chart                     # every command and its params doc
gridcraft-cli functions --category statistical            # function list with signatures
gridcraft-cli send 7979 engine.execute '{\"command\":\"home.bold\",\"params\":{\"range\":\"A1:C1\"}}'
```
<!-- os:end -->

- `run` flags: `--in FILE | --sample NAME`, repeated `--cmd`, `--script FILE`, `--out FILE`, repeated `--print RANGE|used`, `--sheet`, `--quiet`, `--csv`, `--formulas`. A `--cmd` is `id`, `id={json}` or `id {json}`; a script has one step per line as `id={json}` or `{"command":"id","params":{…}}`; blank lines and `#`/`//` comments are skipped; **unknown JSON keys are an error** (a typo once ran a command with no params, #2256). The first failing step stops the run non-zero.
- `convert` refuses an unknown output extension; `.pdf` goes through `file.exportPdf` and reports bytes/pages.
- `check` never writes next to its inputs; `--json` is schema `gridcraft-check/1`.
- `sandbox-check` prints `sandbox: available (…)`/`sandbox: unsupported (…)` first, then one line per attempt; it writes nothing.
- `gridcraft-cli --version` → `gridcraft-cli 0.20.0`; `--help` prints usage; `--launch-profile`/`--profile-root` exit 2.
