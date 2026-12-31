# deckcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

### Getting the CLI

<!-- os:macos -->
The ArtCraft Launcher installs `DeckCraft.app`; it does not put `deckcraft-cli` on your `PATH`.
The bundle **does** ship the CLI beside the app at
`/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli` (signed nested code, the same build as
the app), so a launcher install can use that binary directly. The release also publishes
**arch-specific and universal** CLI zips: `deckcraft-cli-0.21.0-macos-aarch64.zip`,
`deckcraft-cli-0.21.0-macos-x86_64.zip` and `deckcraft-cli-0.21.0-macos-universal.zip` under
`https://github.com/storytold/deckcraft/releases/download/v0.21.0/`, so `deckcraft-cli`
answering *command not found* means "not on `PATH` yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v deckcraft-cli`. If it answers, `deckcraft-cli --version` must report
   0.21.0 to match the pin. A different version means the CLI and the app have drifted: re-check
   `deckcraft-cli commands` before trusting ids.
2. **Bundle copy** — `"/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli" --version`; to
   make it callable as `deckcraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli" ~/.local/bin/deckcraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.21.0
REL="https://github.com/storytold/deckcraft/releases/download/v$APP_VER"
# pick the archive for this Mac (or universal on either): aarch64 on Apple silicon, x86_64 on Intel
[ "$(uname -m)" = "arm64" ] && ARCH=aarch64 || ARCH=x86_64
ASSET="deckcraft-cli-$APP_VER-macos-$ARCH.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/deckcraft-cli" && cd "$HOME/Downloads/deckcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "deckcraft-cli-$APP_VER-macos-$ARCH/deckcraft-cli" "$HOME/.local/bin/deckcraft-cli"
"$HOME/.local/bin/deckcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `deckcraft-cli` of a different version without telling the user. Prefer the bundle copy
(step 2) — it is the same build as the app; a downloaded CLI is only needed on a machine without
the app.
<!-- os:end -->
<!-- os:linux -->
**Linux.** The `.deb`, `.rpm`, tarball and Flatpak bundle ship `deckcraft-cli` beside the app (`packaging/linux/package.sh`, `packaging/linux/flatpak-bundle.sh`). Find it, in this order:

1. **Installed package**: `command -v deckcraft-cli` (`/usr/bin/deckcraft-cli`). It must report 0.21.0.
2. **Flatpak**: `flatpak run --command=deckcraft-cli ai.storyteller.deckcraft --version`.
3. **AppImage**: it starts only the app (`AppRun` runs `deckcraft`). Use the tarball for the CLI.
4. **Release tarball**, user-local, no `sudo`:

```sh
V=0.21.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="deckcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/deckcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/deckcraft-cli" && cd "$HOME/Downloads/deckcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name deckcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

The recipes below write `deckcraft-cli`. From the tarball, run `export PATH="$(dirname "$CLI"):$PATH"` first. Never replace an existing `deckcraft-cli` of a different version without telling the user.
<!-- os:end -->
<!-- os:windows -->
**Windows.** The MSI and the portable zip put `deckcraft-cli.exe` beside `deckcraft.exe` (`packaging/windows/deckcraft.wxs`, `packaging/windows/package.ps1`). The MSI does not add it to `PATH`. Find it, in this order:

1. **Installed for one account** (the default): `$env:LOCALAPPDATA\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe`
2. **Installed for everyone**: `$env:ProgramFiles\ArtCraft\DeckCraft\deckcraft-cli.exe`
3. **On `PATH`**: `Get-Command deckcraft-cli -ErrorAction SilentlyContinue`. It must report 0.21.0.
4. **Release portable zip** (Windows PowerShell 5.1 or PowerShell 7, no administrator rights):

```powershell
$v = '0.21.0'; $a = "deckcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/deckcraft/releases/download/v$v"
$dir = "$HOME\Downloads\deckcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter deckcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

Set `$cli` to the path you found. The PowerShell recipes below call `& $cli`; to type `deckcraft-cli` as written elsewhere, run `Set-Alias deckcraft-cli $cli` once. Windows PowerShell 5.1 drops the double quotes inside inline JSON passed to an `.exe`. For JSON without spaces, write each quote as `\"`. For JSON with spaces, use `--cmd-file`. Never replace an existing `deckcraft-cli` of a different version without telling the user.
<!-- os:end -->

Building from source (`cargo install --path apps/deckcraft-cli --locked`) is a developer path only: it needs the full Rust toolchain and minutes of compiling. Prefer a release binary.

### Launch
<!-- os:macos -->
```sh
open -a DeckCraft                          # normal GUI
open -a DeckCraft --args --sample          # sample deck
open -a DeckCraft talk.pptx                # open a file
open -a DeckCraft --args --control 7990 --control-token-file "$HOME/.local/share/deckcraft-control.token" --sample
```
`-psn_*` is ignored. The app binary prints its version or usage and exits before opening a window: `/Applications/DeckCraft.app/Contents/MacOS/DeckCraft --version` → `deckcraft 0.21.0`; `--help` prints usage, then exits.
<!-- os:end -->
<!-- os:linux -->
```sh
deckcraft &                                # normal GUI
deckcraft --sample &                       # sample deck
deckcraft talk.pptx &                      # open a file
deckcraft --control 7990 --control-token-file ~/.config/deckcraft-control.token --sample &
```
`/usr/bin/deckcraft` comes from the `.deb` or `.rpm`; the tarball holds `bin/deckcraft`, and the Flatpak starts with `flatpak run ai.storyteller.deckcraft`. `deckcraft --version` prints `deckcraft 0.21.0` and exits before opening a window; `--help` prints usage, then exits.
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process deckcraft                                        # normal GUI
Start-Process deckcraft -ArgumentList '--sample'               # sample deck
Start-Process deckcraft -ArgumentList '"C:\path to\talk.pptx"'  # open a file
Start-Process deckcraft -ArgumentList '--control', '7990', '--control-token-file', "$env:APPDATA\DeckCraft\control.token", '--sample'
```
The MSI registers `deckcraft.exe` under App Paths, so `Start-Process` finds it (`packaging/windows/deckcraft.wxs`). The binary is `$env:LOCALAPPDATA\Programs\ArtCraft\DeckCraft\deckcraft.exe` (installed for one account, the default) or `$env:ProgramFiles\ArtCraft\DeckCraft\deckcraft.exe` (for everyone). `deckcraft.exe` is a window-only program and may print nothing in a console (`apps/deckcraft/src/main.rs`), so read the version from `deckcraft-cli.exe --version`.
<!-- os:end -->
GUI flags: `--control PORT`, `--control-token TOKEN`, `--control-token-file PATH`, `--sample`, `--show`, `--help`/`-h`, `--version`/`-V`, and file paths. The port can also come from `DECKCRAFT_CONTROL_PORT`; the token from `DECKCRAFT_CONTROL_TOKEN`/`DECKCRAFT_CONTROL_TOKEN_FILE`. The desktop parser is hand-rolled: an unknown argument is treated as a file path, so a mistyped flag shows up as a failed open, not a usage error.

### CLI
`deckcraft-cli` is the most reliable automation surface; it needs no window.

| Command | What it does |
|---|---|
| `info FILE` | JSON: slides, layouts, theme fonts, sections, slide size (`document.inspect`) |
| `render (FILE \| --sample) [--slide N \| --all] [--scale S] [--edit] [--transparent] OUT` | PNG per slide; `--all` writes `slide-01.png…` in directory OUT; `--slide N` writes the single file OUT (a directory is refused; on macOS and Linux with `Is a directory (os error 21)`); default scale 2; `--slide` 0-based |
| `render-transition FILE --slide N --t T[,T...] [--width PX] OUT.png` | Frames of the transition into slide N |
| `convert IN OUT` | Save in OUT's extension through `file.export`: `.deckcraft`, `.pptx`/`.potx`/`.ppsx`, `.pdf`, `.txt`/`.md`/`.rtf`, `.png`/`.jpg` (first slide), `.gif`; other extensions are refused |
| `run [--in FILE \| --sample] [--cmd ID[=JSON] \| --cmd-file FILE]... [--save OUT] [--export OUT [--export-params JSON]] [--print]` | Run commands, then save as `.deckcraft`/`.pptx`/`.potx`/`.ppsx` (`--save`) or export a copy (`--export`); stops and saves nothing on the first error |
| `commands [FILTER]` / `describe COMMAND` | List ids/params; explain one |
| `app [--port PORT] [--control-token TOKEN \| --control-token-file PATH] COMMAND [JSON]` / `--method METHOD [JSON]` | One authenticated request to a running `deckcraft --control` (default port 7979) |
| `mcp [--headless] [--when-closed launch\|headless\|error] [--sample] [--automation-read-root DIR]... [--automation-write-root DIR]...` | MCP server on stdio: uses the open window while AI agents are allowed, else headless; `--connect PORT` is deprecated and needs `--control-token`/`--control-token-file`; both root flags and both spellings repeatable, and force the headless server |
| `bench (FILE \| --sample) [--runs N] [--json]` | Time open/draw/save/PPTX reopen/PDF export and peak memory |

`--cmd-file FILE` reads one command per line from a UTF-8 file (blank lines and full-line `#` comments skipped, CRLF and a BOM accepted, 16 MiB a line), which avoids shell quoting and command-line length limits; it can repeat and mix with `--cmd` in order.

Examples:
<!-- os:macos -->
```sh
deckcraft-cli commands format.
deckcraft-cli describe shape.insert
deckcraft-cli run --cmd 'slide.new={"layout":"titleOnly","title":"Q3 results"}' \
  --cmd 'shape.insert={"preset":"roundRect","rect":[80,160,320,120],"text":"Revenue"}' \
  --save q3.deckcraft
deckcraft-cli render q3.deckcraft --all --scale 1 out/
deckcraft-cli convert q3.deckcraft q3.pdf
deckcraft-cli run --in q3.deckcraft --export q3.rtf
```
<!-- os:end -->
<!-- os:linux -->
```sh
deckcraft-cli commands format.
deckcraft-cli describe shape.insert
deckcraft-cli run --cmd 'slide.new={"layout":"titleOnly","title":"Q3 results"}' \
  --cmd 'shape.insert={"preset":"roundRect","rect":[80,160,320,120],"text":"Revenue"}' \
  --save q3.deckcraft
deckcraft-cli render q3.deckcraft --all --scale 1 out/
deckcraft-cli convert q3.deckcraft q3.pdf
deckcraft-cli run --in q3.deckcraft --export q3.rtf
```
<!-- os:end -->
<!-- os:windows -->
```powershell
# One command per line in a file, so no quoting is lost
$cmds = 'slide.new={"layout":"titleOnly","title":"Q3 results"}',
        'shape.insert={"preset":"roundRect","rect":[80,160,320,120],"text":"Revenue"}'
[IO.File]::WriteAllText("$PWD\q3.cmds", ($cmds -join "`n"))
& $cli commands format.
& $cli describe shape.insert
& $cli run --cmd-file q3.cmds --save q3.deckcraft
& $cli render q3.deckcraft --all --scale 1 out/
& $cli convert q3.deckcraft q3.pdf
& $cli run --in q3.deckcraft --export q3.rtf
```
<!-- os:end -->
`--print` prints each command's **answer**; it is not a printer flag. Each answer is printed on one line prefixed `<command> → ` (for example `file.new → {"document":1,"slides":1}`), so a script parsing `--print` output must strip the prefix before the JSON. `convert` writes through `file.export`, so it gives no PDF-layout options and only the first slide for PNG/JPEG; use `run --export` or `file.export` for notes/handouts and all slides.
