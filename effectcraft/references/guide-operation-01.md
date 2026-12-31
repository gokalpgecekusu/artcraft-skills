# effectcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

### Launch

<!-- os:macos -->
On macOS:

```sh
open -a EffectCraft                                  # empty Untitled Project (not the demo)
open -a EffectCraft Project.ecproj                   # open a project
open -a EffectCraft --args --control 9877 --demo     # agent-driven window + demo project
EffectCraft.app/Contents/MacOS/EffectCraft --control 9877 --demo   # the binary inside the bundle
```
<!-- os:end -->
<!-- os:windows -->
On Windows (PowerShell), with an MSI install for the current user. An install for everyone is in `%ProgramFiles%\ArtCraft\EffectCraft`:

```powershell
$app = "$env:LOCALAPPDATA\Programs\ArtCraft\EffectCraft\effectcraft.exe"
& $app                                 # empty Untitled Project (not the demo)
& $app Project.ecproj                  # open a project
& $app --control 9877 --demo           # agent-driven window + demo project
```
<!-- os:end -->
<!-- os:linux -->
On Linux, with the `.deb` or `.rpm`. A tarball copy starts as `bin/effectcraft` inside the unpacked folder:

```sh
effectcraft                                   # empty Untitled Project (not the demo)
effectcraft Project.ecproj                    # open a project
effectcraft --control 9877 --demo             # agent-driven window + demo project
flatpak run ai.storyteller.effectcraft        # a Flatpak install
```
<!-- os:end -->

Flags: `--control <1-65535>` (or `EFFECTCRAFT_CONTROL_PORT`), `--demo`, `--empty`, `--home`, `--version`; after `--` every argument is a file. An unknown option or a bad port exits before the window opens (`apps/effectcraft/src/main.rs`). The app starts **empty** by default, unlike most one-shot CLI commands, which start with the demo. The Launcher may pass `--launch-profile nightly-v1 --profile-root DIR` before `--`; a stable build refuses that pair.

### Getting the CLI

<!-- os:macos -->
#### macOS

The CLI ships with the app: `EffectCraft.app/Contents/MacOS/effectcraft-cli`. That folder is not on `PATH` by default, so *command not found* means "look in the app", not "not supported". The CLI is also published as `effectcraft-cli-0.27.0-macos-universal.zip` on the app's GitHub release (`-aarch64` and `-x86_64` zips exist too).

Find it, in this order:

1. **On `PATH`**: `command -v effectcraft-cli`. If it answers, `effectcraft-cli --version` must report the version this skill matches. A different version means the CLI and the app have drifted: re-check `effectcraft-cli commands` before trusting ids.
2. **Bundle copy**: `"/Applications/EffectCraft.app/Contents/MacOS/effectcraft-cli" --version`. Check `~/Applications` too.
3. **Install it from the release**, user-local, no `sudo`:

```sh
APP_VER=0.27.0
REL="https://github.com/storytold/effectcraft/releases/download/v$APP_VER"
ASSET="effectcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/effectcraft-cli" && cd "$HOME/Downloads/effectcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "effectcraft-cli-$APP_VER-macos-universal/effectcraft-cli" "$HOME/.local/bin/effectcraft-cli"
"$HOME/.local/bin/effectcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `effectcraft-cli` of a different version without telling the user.
<!-- os:end -->
<!-- os:windows -->
#### Windows

The CLI ships with the app: `effectcraft-cli.exe` sits beside `effectcraft.exe`. That folder is not on `PATH` by default, so *command not found* means "look in the app folder", not "not supported".

The MSI installs for the current user by default, or for everyone if chosen. Look there first:

```powershell
$dir = (Get-ItemProperty HKCU:\Software\EffectCraft, HKLM:\Software\EffectCraft -ErrorAction SilentlyContinue).InstallDir | Select-Object -First 1
if ($dir) { $cli = Join-Path $dir 'effectcraft-cli.exe'; & $cli --version }
```

The default folders are `%LOCALAPPDATA%\Programs\ArtCraft\EffectCraft` (current user) and `%ProgramFiles%\ArtCraft\EffectCraft` (everyone). Then try `PATH` with `Get-Command effectcraft-cli -ErrorAction SilentlyContinue`. With neither, unpack the portable zip:

```powershell
$v = '0.27.0'; $a = "effectcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/effectcraft/releases/download/v$v"
$dir = "$HOME\Downloads\effectcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter effectcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The portable zip holds a `portable.txt` marker. Its CLI keeps settings in `EffectCraftData` beside the exe, not in `%APPDATA%\EffectCraft`. So it cannot find an installed app's agent link or control token. To drive an installed window, use the CLI beside that app.

The rest of this skill writes `effectcraft-cli`. In the same PowerShell session, run `Set-Alias effectcraft-cli $cli` first.

Rules: never unzip into `Program Files`, and never replace an existing `effectcraft-cli.exe` of a different version without telling the user.
<!-- os:end -->
<!-- os:linux -->
#### Linux

The CLI ships with the app. Find it, in this order:

1. **Installed package or `PATH`**: `command -v effectcraft-cli`. The `.deb` and `.rpm` install `/usr/bin/effectcraft-cli`. `effectcraft-cli --version` must report the version this skill matches. A different version means the CLI and this skill have drifted: re-check `effectcraft-cli commands` before trusting ids.
2. **Flatpak**: `flatpak run --command=effectcraft-cli ai.storyteller.effectcraft --version`. The Flatpak sandbox reaches only your Pictures, Videos and Documents folders, so keep projects and media there. The AppImage starts only the app, so use the tarball with it.
3. **Unpack the release tarball**, user-local, no `sudo`. The binaries need glibc 2.35 or newer:

```sh
V=0.27.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="effectcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/effectcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/effectcraft-cli" && cd "$HOME/Downloads/effectcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name effectcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
export PATH="$(dirname "$CLI"):$PATH"   # for this shell, so `effectcraft-cli` works below
```

Rules: never unpack into `/usr`, and never replace an existing `effectcraft-cli` of a different version without telling the user.
<!-- os:end -->

Building from source (`cargo install --path apps/effectcraft-cli --locked`) is a developer path only, with a full Rust toolchain and minutes of compiling; prefer the release binary above.

### CLI

`<comp>` is an id, name or `-` (active comp); `<layer>` is an id, `#n` or name; values are JSON or bare strings.

| Subcommand | What it does |
|---|---|
| `info` | version, mode (headless/bridge), command and effect counts, project and active comp |
| `commands` / `exec --list` | list engine commands; `--filter TEXT`, `--enabled`, `--schemas` |
| `exec <id> [json]` | run one command |
| `run <id> [json] …` | run several in order, stopping at the first error; `--args-file F`, `--commands FILE\|-` |
| `props <comp> <layer>` | property tree with paths; `--flat`, `--time S`, `--depth N`; an enum prints its label beside the number |
| `get` / `set <comp> <layer> <path> [value]` | read/write one property (`--time`, `--expression`) |
| `render-frame` | PNG frame; `--time/--frame`, `--max-side/--scale`, `--transparent`, `--template/--values` |
| `render` | one comp (`--comp`, `--out`, codec flags, `--exr-compression`, `--exr-depth`, `--template/--values`) or the project queue (`--queue`); `--progress`; `--json` adds `timing`/`timingSummary`; `--allow-missing`, `--allow-missing-effects` |
| `bench` | render timings, GPU vs CPU, `--ops` everyday-operation timings, `--roto` tracker quality |
| `script FILE.jsx` | run AE-style JavaScript; `--eval CODE` |
| `replay SCRIPT.jsonl` | run a repro script headless; `--keep-going`; exits 1 on the first failure |
| `mcp` | MCP server on stdio; `--headless`, `--when-closed launch\|headless\|error`, `--autosave`, `--automation-read-root`, `--automation-write-root`, deprecated `--bridge PORT` |

- **Most commands open the demo project** unless you pass `--project F.ecproj`, a positional `*.ecproj`, or `--empty`. `commands`, `script` and `mcp` start empty; `replay` builds its session from the script's `start` line (`new`, `demo` or a project path) and refuses a competing `--project`/`--demo`/`--empty`/`--bridge`.
- `--save` writes back to the opened project, `--save-as F` writes a copy, and two concurrent `--save` runs over one project serialise on an OS lock file next to the project (`apps/effectcraft-cli/src/project_lock.rs`). `--gpu` attaches the GPU compositor; CPU is the default.
- `render` needs `--out` (or `--queue`); `render --comp …` renders exactly one item; `--progress` prints queue-wide progress lines on piped stderr.
- `render` fails an item whose footage is missing or unreadable (`--allow-missing` renders it anyway). It also exits 1 when an enabled effect is not installed (`--allow-missing-effects`). `render-frame` and `exec renderQueue.render` do not check effects. `EFFECTCRAFT_HELPERS=1` starts helper effects first.
- `mcp --automation-read-root DIR` / `--automation-write-root DIR` confine agent file access. Read roots repeat; plain `mcp` takes one write root, `--headless` several.
- `--bridge PORT` signs in with the token in the settings folder (`control/PORT.token`); run it as the same user as the app.
- `--launch-profile` and `--profile-root` are **refused** by the CLI (they belong to the desktop Nightly flavor).
