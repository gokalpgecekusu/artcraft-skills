# filmcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Launch (macOS).** `open -a FilmCraft` or `open -a FilmCraft cut.fcproj`. A `.fcproj` argument opens as a project; any other file is imported as media. Binary: `FilmCraft.app/Contents/MacOS/FilmCraft`; app id `ai.storyteller.filmcraft`, documents UTI `ai.storyteller.filmcraft.project`, minimum macOS 11.0.
<!-- os:end -->
<!-- os:windows -->
**Launch (Windows).** `& "$env:LOCALAPPDATA\Programs\ArtCraft\FilmCraft\filmcraft.exe" cut.fcproj`. An MSI install for everyone is in `C:\Program Files\ArtCraft\FilmCraft`. A `.fcproj` argument opens as a project; any other file is imported as media.
<!-- os:end -->
<!-- os:linux -->
**Launch (Linux).** `filmcraft` or `filmcraft cut.fcproj` after a `.deb` or `.rpm` install. A tarball copy starts as `bin/filmcraft`, a Flatpak as `flatpak run ai.storyteller.filmcraft`, and an AppImage by running the file. A `.fcproj` argument opens as a project; any other file is imported as media.
<!-- os:end -->

**Desktop flags** (from the `USAGE` string; an unknown option is an error, not a file name):

```
filmcraft [options] [project.fcproj | media files...]
  --control <port>      localhost JSON-lines control server   (FILMCRAFT_CONTROL_PORT;
                        also needs FILMCRAFT_CONTROL_TOKEN, 64 hex chars)
  --control-input-only  accept widget input only from the control server (needs --control;
                        exits with an error if the server cannot start)
  --demo | --empty      demo project or empty project
  --recover | --no-recover
  --data-dir <dir>      auto-save, crash recovery and logs    (FILMCRAFT_DATA_DIR)
  --graphics <mode>     default | dx12 (Windows) | low-power (Linux) | software (Windows, Linux)
  --version             print version   -h/--help  print help
```

Started with `--control`, the app opens without stealing focus.
<!-- os:macos -->
Cmd+Q routes through `app.quit` so unsaved changes prompt.
<!-- os:end -->
<!-- os:windows -->
Ctrl+Q routes through `app.quit` so unsaved changes prompt. `--version` and `--help` open a message box on Windows.
<!-- os:end -->
<!-- os:linux -->
Ctrl+Q routes through `app.quit` so unsaved changes prompt.
<!-- os:end -->
A **Launcher nightly profile** adds `--launch-profile nightly-v1 --profile-root <dir>`; a stable build refuses a nightly profile and a nightly build refuses to start without one (`apps/filmcraft/src/{launch_profile,build_flavor,profile_root}.rs`).
<!-- os:macos -->
The nightly data dir then moves under `~/Library/Application Support/ArtCraftLauncher/nightly/profiles/filmcraft`.
<!-- os:end -->
<!-- os:windows -->
The nightly data dir then moves to the Launcher's private profile, not `%APPDATA%\FilmCraft`.
<!-- os:end -->
<!-- os:linux -->
The nightly data dir then moves to the Launcher's private profile.
<!-- os:end -->

<!-- os:macos -->
**Data directory (macOS):** `~/Library/Application Support/FilmCraft`.
<!-- os:end -->
<!-- os:windows -->
**Data directory (Windows):** `%APPDATA%\FilmCraft`. The portable zip holds `portable.txt`, so that copy and its CLI use `data` beside `filmcraft.exe` instead. `FILMCRAFT_DATA_DIR` overrides both.
<!-- os:end -->
<!-- os:linux -->
**Data directory (Linux):** `$XDG_DATA_HOME/filmcraft`, else `~/.local/share/filmcraft`. `FILMCRAFT_DATA_DIR` overrides it.
<!-- os:end -->
It holds preferences.json, Auto-Save/, Recovery/, Logs/filmcraft.log, Media Cache/, workspaces.json, `Effect Presets/` (scanned `.prfpset`/`.json` packs), presets.json, user export presets. A **screenshot requested without a path** goes to an owner-only `FilmCraft-<nonce>` folder under the system temp dir (`private_temp_dir`) and the reply names the file; the session log and voice-over recordings fall back to that private folder only when no data directory is configured.

<!-- os:macos -->
### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `FilmCraft.app`; it does not put `filmcraft-cli` on your `PATH`. It ships **no** CLI binary inside the bundle — `Contents/MacOS` holds only `FilmCraft` — so a launcher-only install has no `filmcraft-cli` at all. The CLI is published on the app's GitHub release, **`filmcraft-cli-0.21.1-macos-universal.zip` (103 238 382 bytes, 98.5 MB)**, so `filmcraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v filmcraft-cli`. If it answers, `filmcraft-cli --version` must report **0.21.1**. A different version means the CLI has drifted from this skill: re-check ids with `filmcraft-cli commands` before trusting them.
2. **Bundle copy** — skip it: `find "/Applications/FilmCraft.app" -name 'filmcraft-cli'` finds nothing, so go to step 3.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.21.1
REL="https://github.com/storytold/filmcraft/releases/download/v$APP_VER"
ASSET="filmcraft-cli-$APP_VER-macos-universal.zip"
EXPECTED_SHA="97580c16a9ec5f45ca2748fd5d59d689317f947a4776b17a7e236401db877b75"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/filmcraft-cli" && cd "$HOME/Downloads/filmcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && [ "$actual" = "$EXPECTED_SHA" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "filmcraft-cli-$APP_VER-macos-universal/filmcraft-cli" "$HOME/.local/bin/filmcraft-cli"
"$HOME/.local/bin/filmcraft-cli" --version     # filmcraft-cli 0.21.1
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"`.

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `filmcraft-cli` of a different version without telling the user. Building from source (`cargo install --path apps/filmcraft-cli --locked`) is a developer path only.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI (it ships with the Windows app)

The MSI and the portable zip both put `filmcraft-cli.exe` beside `filmcraft.exe`. Neither adds it to
`PATH`, so *command not found* means "look in the app folder", not "not supported".

Find it, in this order:

1. **Installed copy.** The default folders are `%LOCALAPPDATA%\Programs\ArtCraft\FilmCraft` (current user)
   and `%ProgramFiles%\ArtCraft\FilmCraft` (everyone). The registry names the folder:

```powershell
$dir = (Get-ItemProperty HKCU:\Software\FilmCraft, HKLM:\Software\FilmCraft -ErrorAction SilentlyContinue).InstallDir | Select-Object -First 1
if ($dir) { $cli = Join-Path $dir 'filmcraft-cli.exe'; & $cli --version }
```

2. **On `PATH`**: `Get-Command filmcraft-cli -ErrorAction SilentlyContinue`.
3. **Unpack the portable zip** from the release (122 961 678 bytes):

```powershell
$v = '0.21.1'; $a = "filmcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/filmcraft/releases/download/v$v"
$dir = "$HOME\Downloads\filmcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$pin = 'f30e9b77f48a443ad7a226b2a61e7eae12cb72a7cfa242213a768f46f6a14890'
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $want -ne $pin -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter filmcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version     # filmcraft-cli 0.21.1
```

`filmcraft-cli --version` must report **0.21.1**. A different version means the CLI has drifted from this
skill: re-check ids with `filmcraft-cli commands` before trusting them.

The rest of this skill writes `filmcraft-cli`. In the same PowerShell session, run
`Set-Alias filmcraft-cli $cli` first.

Rules: never unzip into `Program Files`, and never replace an existing `filmcraft-cli.exe` of a different
version without telling the user. Building from source (`cargo install --path apps/filmcraft-cli --locked`)
is a developer path only.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI (it ships with the Linux app)

Find it, in this order:

1. **Installed package or `PATH`**: `command -v filmcraft-cli`. The `.deb` and `.rpm` install
   `/usr/bin/filmcraft-cli`. The tarball's `install.sh` installs `~/.local/bin/filmcraft-cli` by default.
   `filmcraft-cli --version` must report **0.21.1**. A different version means the CLI has drifted from
   this skill: re-check ids with `filmcraft-cli commands`.
2. **Flatpak**: `flatpak run --command=filmcraft-cli ai.storyteller.filmcraft --version`. The Flatpak
   sandbox reaches your home folder, `/media`, `/run/media` and `/mnt`. The AppImage starts only the app,
   so use the tarball with it.
3. **Unpack the release tarball**, user-local, no `sudo`. The binaries need glibc 2.35 or newer:

```sh
V=0.21.1; ARCH=$(uname -m)   # x86_64 or aarch64
A="filmcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/filmcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/filmcraft-cli" && cd "$HOME/Downloads/filmcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name filmcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
export PATH="$(dirname "$CLI"):$PATH"   # for this shell, so `filmcraft-cli` works below
```

Rules: never unpack into `/usr`, and never replace an existing `filmcraft-cli` of a different version
without telling the user. Building from source (`cargo install --path apps/filmcraft-cli --locked`) is a
developer path only.
<!-- os:end -->

**Control channel with authentication.** Both the desktop and any bridge/raw client must share one token in the environment; without it the desktop never listens:

<!-- os:macos -->
On macOS the app is not on `PATH`. Run this first in the same shell, so `filmcraft` works below:
`filmcraft() { "/Applications/FilmCraft.app/Contents/MacOS/FilmCraft" "$@"; }`
<!-- os:end -->

<!-- os:macos linux -->
```sh
export FILMCRAFT_CONTROL_TOKEN="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
filmcraft --control 9886 &
filmcraft-cli mcp --bridge 127.0.0.1:9886      # inherits the token; adds "token" to every line
python3 - <<'PY'
import json, os, socket
s = socket.create_connection(("127.0.0.1", 9886)); f = s.makefile("rw")
f.write(json.dumps({"id":1, "token": os.environ["FILMCRAFT_CONTROL_TOKEN"],
                    "method":"engine.execute", "params":{"command":"sequence.addEdit","params":{"seconds":3}}})+"\n"); f.flush()
print(f.readline())
PY
```
<!-- os:end -->
<!-- os:windows -->
Run these lines in one PowerShell session, so both programs inherit the token.

```powershell
$bytes = New-Object byte[] 32
$rng = [Security.Cryptography.RandomNumberGenerator]::Create(); $rng.GetBytes($bytes); $rng.Dispose()
$env:FILMCRAFT_CONTROL_TOKEN = -join ($bytes | ForEach-Object { $_.ToString('x2') })   # 64 hex chars, never printed
& "$env:LOCALAPPDATA\Programs\ArtCraft\FilmCraft\filmcraft.exe" --control 9886
filmcraft-cli mcp --bridge 127.0.0.1:9886      # inherits the token; adds "token" to every line
```

A raw client, while the app runs:

```powershell
$c = New-Object Net.Sockets.TcpClient('127.0.0.1', 9886); $s = $c.GetStream()
$w = New-Object IO.StreamWriter($s, (New-Object Text.UTF8Encoding $false)); $w.AutoFlush = $true
$r = New-Object IO.StreamReader($s)
$req = @{ id = 1; token = $env:FILMCRAFT_CONTROL_TOKEN; method = 'engine.execute'
          params = @{ command = 'sequence.addEdit'; params = @{ seconds = 3 } } }
$w.Write(($req | ConvertTo-Json -Depth 5 -Compress) + "`n")
$r.ReadLine()
$c.Close()
```
<!-- os:end -->

Do not put the token in arguments, logs, or a checked-in `.mcp.json`. If the listener could not start (port in use, bad token), `ui.inspect` reports `control.error`; a bridge that reaches another program's server says "not a FilmCraft control server". Limits: 4 MiB per line, 16 concurrent connections, 120 s socket timeout, 60 s wait for a UI reply. `ui.click` takes `count` 0–10 and `ui.drag` `steps` 0–1024. `ui.key` needs the chord's modifiers exactly.

**Reference reads.** Before writing a CLI, MCP or control-channel invocation or guessing an id, read `references/cli-and-protocol.md` (every flag, control method, MCP tool, command-family list and build step). Before promising that FilmCraft reads or writes a format, read `references/formats.md` (authoritative codec, container, still, caption and interchange tables). CLI shape:

```sh
filmcraft-cli commands razor                    # find command ids
filmcraft-cli describe timeline.razor           # one command: menu, shortcut, params, enabled now
filmcraft-cli --demo inspect sequence           # project/sequence as JSON, no window
filmcraft-cli --project cut.fcproj --save exec timeline.razor seconds=3.5
filmcraft-cli --project cut.fcproj --save import a.mov a.wav presets.prfpset
filmcraft-cli --project cut.fcproj export out.mp4 --preset "YouTube 1080p Full HD" --start 0 --end 10
filmcraft-cli --project cut.fcproj export mix.mp3 --preset "MP3 48 kHz 320 kbps"
filmcraft-cli export --list-presets prores
filmcraft-cli --project cut.fcproj render --seconds 2.5 --out frame.png
filmcraft-cli --bridge 127.0.0.1:9886 exec window.workspace.color   # needs FILMCRAFT_CONTROL_TOKEN
filmcraft-cli mcp --demo                                            # MCP on stdio, headless
```

<!-- os:windows -->
In Windows PowerShell 5.1, write a quote inside a value as `\"`. Save a `run` script as UTF-8 without a byte order mark, for example with `[IO.File]::WriteAllText`.
<!-- os:end -->

Values parse as JSON when they can, else strings; dotted keys nest (capped at 64 levels). Exit status: 0 success, 1 a command failed or offline media was drawn without `--allow-offline`, 2 usage error.

**Document model.** One project per running app; sequences are the timelines and open in Timeline tabs. Panels dock/float on craft-ui's shared docking; 29 panel kinds; 11 built-in workspaces plus your own saved layouts. Script items are project items, not sequences.

**Moving a project and its media.** A saved project records, beside each media/proxy path it stores relative, that file's absolute location (`project.saved_media_paths`). Copy the `.fcproj` alone into another folder and it still opens online, and saving it there keeps working when it is copied again. Settings ▸ Media ▸ Find media decides which path wins when both name a file — `prefs.set {"key":"media.findMedia","value":"relativeFirst"}` (default: the copy beside the project) or `"savedLocationFirst"` (the original). Files saved before v0.21.1 carry only relative paths: relink once and save to gain the fallback.

**Core workflow.** Import media (⌘I or `file.import`) → build a sequence (`file.newSequence` / `file.newSequenceFromClip`, optional `bin`) → edit on the timeline → save `.fcproj` (⌘S; `file.save` / `file.saveAs` ⇧⌘S / `file.saveCopy` ⌥⌘S) → export (`File ▸ Export ▸ Media…`, `file.exportMedia`, or `export.quick`). Keys: `Cmd+Z`/`Cmd+Shift+Z` undo/redo, `Cmd+K` Add Edit, `Cmd+S` save, `Cmd+O` open, `Cmd+I` import, `Alt+Shift+1..8` workspaces (`Alt+Shift+0` reset), `Alt+[` / `Alt+]` work area In/Out.
<!-- os:windows linux -->
On Windows and Linux read `Cmd` and `⌘` as `Ctrl`, `⌥` as `Alt` and `⇧` as `Shift`.
<!-- os:end -->

**Script workflow.** `script.importText {name, text, bin?}` turns pasted screenplay text into rows; `script.addTake {item, source, startLine, endLine}` binds a media clip across a row range; `script.addMark {item, take, line, sourceTime}` pins a source frame to a row; `script.cueMark` / `script.cueLine` cue the Source monitor. Rows carry scene/page labels (`script.setLabel`), takes carry colours and offscreen rows (`script.setTakeStyle`), setups move horizontally (`script.shiftSlate`).

**Time and display.** Ticks everywhere: 254 016 000 000 per second. Commands accept `ticks`, `seconds`, `frame` or `timecode`. A sequence's **Video Display Format** changes how the monitors and ruler show time — `sequence.settings {videoDisplay: "feet35"|"feet16"|"frames"|"timecode"}`; it is presentation only.

**Work area.** Show it with `sequence.workAreaBar`, set in/out with `sequence.setWorkAreaIn`/`Out` or both with `sequence.setWorkArea {start,end}`; `range: "workArea"` then works. `export.resolve` errors until one exists.

**Effect presets.** `presets.list` / `save` / `apply` / `delete` / `rename` / `export` / `import` / `scan`. Drop `.prfpset` or FilmCraft `.json` packs into `<data dir>/Effect Presets` and run `presets.scan`; `file.import` also accepts them (`crates/engine/src/presets.rs`).
