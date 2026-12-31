# designcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
### Launch on macOS
- GUI: `open -a DesignCraft` (bundle id `ai.storyteller.designcraft`); to open a file: `open -a DesignCraft brochure.designcraft`. The executable inside the bundle is `Contents/MacOS/DesignCraft`.
<!-- os:end -->
<!-- os:linux -->
### Launch on Linux
- GUI: `designcraft` (`/usr/bin/designcraft` from the `.deb` or `.rpm`, `bin/designcraft` in the tarball); to open a file: `designcraft brochure.designcraft`. The AppImage starts the same app, and so does `flatpak run ai.storyteller.designcraft`.
<!-- os:end -->
<!-- os:windows -->
### Launch on Windows
- GUI: `Start-Process designcraft` (the MSI registers `designcraft.exe` under App Paths, `packaging/windows/designcraft.wxs`); to open a file: `Start-Process designcraft -ArgumentList '"C:\path to\brochure.designcraft"'`. The binary is `$env:LOCALAPPDATA\Programs\ArtCraft\DesignCraft\designcraft.exe` (installed for one account, the default) or `$env:ProgramFiles\ArtCraft\DesignCraft\designcraft.exe` (for everyone).
<!-- os:end -->
- Real flags of the desktop binary (`apps/designcraft/src/main.rs`): `--sample`, `--control <port>` (also `DESIGNCRAFT_CONTROL_PORT`), `--version`, `--gpu-skip=<list>` (internal restart bookkeeping), plus any number of file paths. `--launch-profile`/`--profile-root` belong to the ArtCraft Launcher's nightly protocol and are consumed before the ordinary parser (`apps/designcraft/src/launch_profile.rs`); do not pass them to `designcraft-cli`, which refuses them with exit 2.
<!-- os:macos -->
- **The CLI ships inside the macOS app bundle** at `Contents/MacOS/designcraft-cli`, the same build as the app. An independently installed CLI is not changed by app updates; the bundled one is. *Getting the CLI* below covers the bundle path, the release asset and the install recipe.
<!-- os:end -->
<!-- os:macos -->
- State lives in the app's settings folder (`~/Library/Application Support/DesignCraft/` on macOS): `ui.json`, `prefs.json`, `logs/designcraft.log` (rotates, 16 MiB cap), `gpu.json`, and `Recovery/`. `portable.txt` next to the app switches to a `DesignCraftData` folder; `DESIGNCRAFT_CONFIG_DIR` overrides both.
<!-- os:end -->
<!-- os:linux -->
- State lives in the app's settings folder (`~/.config/designcraft/`, or `$XDG_CONFIG_HOME/designcraft/`): `ui.json`, `prefs.json`, `logs/designcraft.log` (rotates, 16 MiB cap), `gpu.json`, and `Recovery/`. `portable.txt` next to the app switches to a `DesignCraftData` folder; `DESIGNCRAFT_CONFIG_DIR` overrides both (`crates/engine/src/profile.rs`).
- On Linux, read every `Cmd` shortcut in this file as `Ctrl`, and `Option` as `Alt`.
<!-- os:end -->
<!-- os:windows -->
- State lives in the app's settings folder (`%APPDATA%\DesignCraft\`): `ui.json`, `prefs.json`, `logs\designcraft.log` (rotates, 16 MiB cap), `gpu.json`, and `Recovery\`. The portable zip ships `portable.txt`, so a portable copy keeps these in `DesignCraftData` beside the exes; `DESIGNCRAFT_CONFIG_DIR` overrides both (`crates/engine/src/profile.rs`).
- On Windows, read every `Cmd` shortcut in this file as `Ctrl`, and `Option` as `Alt`.
<!-- os:end -->

### Getting the CLI

<!-- os:macos -->
The ArtCraft Launcher installs `DesignCraft.app`; it does not put `designcraft-cli` on your `PATH`.
It **does** ship a copy inside the bundle at `/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli`,
the same build as the app, so a launcher install can use that binary directly. The CLI is published
on the app's GitHub release, `designcraft-cli-0.23.0-macos-universal.zip` — **148,782,449 bytes
(141.9 MiB)** — so `designcraft-cli` answering *command not found* means "not installed yet", not
"not supported".

Find it, in this order:

1. **On `PATH`** — `command -v designcraft-cli`. If it answers, `designcraft-cli --version` must
   report the version this skill was written against (0.23.0). A different version means the CLI and
   the app have drifted: re-read the version pin at the top of this skill before trusting ids.
2. **Bundle copy** — `"/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" --version`; to
   make it callable as `designcraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" ~/.local/bin/designcraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.23.0
REL="https://github.com/storytold/designcraft/releases/download/v$APP_VER"
ASSET="designcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/designcraft-cli" && cd "$HOME/Downloads/designcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "designcraft-cli-$APP_VER-macos-universal/designcraft-cli" "$HOME/.local/bin/designcraft-cli"
"$HOME/.local/bin/designcraft-cli" --version
```

The expected line in `SHA256SUMS.txt` for v0.23.0 is
`c8ebd8a51514d32f5947359c9b7acd9d00832525d7448b7ecedddab7d009cabf  designcraft-cli-0.23.0-macos-universal.zip`.

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `designcraft-cli` of a different version without telling the user. Prefer the bundle copy
(step 2) — it is the same commit as the app; a downloaded CLI is only needed on a machine without
the app.
<!-- os:end -->
<!-- os:linux -->
**Linux.** The `.deb`, `.rpm` and tarball ship `designcraft-cli` beside the app (`packaging/linux/package.sh`). Find it, in this order:

1. **Installed package**: `command -v designcraft-cli` (`/usr/bin/designcraft-cli`). It must report 0.23.0.
2. **Flatpak**: `flatpak run --command=designcraft-cli ai.storyteller.designcraft --version` (`docs/user/guides/scripting.md`).
3. **AppImage**: it holds `designcraft-cli` but starts only the app. Use the tarball for the CLI.
4. **Release tarball**, user-local, no `sudo`:

```sh
V=0.23.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="designcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/designcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/designcraft-cli" && cd "$HOME/Downloads/designcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name designcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

The recipes below write `designcraft-cli`. From the tarball, run `export PATH="$(dirname "$CLI"):$PATH"` first. Never replace an existing `designcraft-cli` of a different version without telling the user.
<!-- os:end -->
<!-- os:windows -->
**Windows.** The MSI and the portable zip put `designcraft-cli.exe` beside `designcraft.exe` (`packaging/windows/designcraft.wxs`, `packaging/windows/package.ps1`). The MSI does not add it to `PATH`. Find it, in this order:

1. **Installed for one account** (the default): `$env:LOCALAPPDATA\Programs\ArtCraft\DesignCraft\designcraft-cli.exe`
2. **Installed for everyone**: `$env:ProgramFiles\ArtCraft\DesignCraft\designcraft-cli.exe`
3. **On `PATH`**: `Get-Command designcraft-cli -ErrorAction SilentlyContinue`. It must report 0.23.0.
4. **Release portable zip** (Windows PowerShell 5.1, no administrator rights):

```powershell
$v = '0.23.0'; $a = "designcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/designcraft/releases/download/v$v"
$dir = "$HOME\Downloads\designcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter designcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The recipes below write `designcraft-cli`. Set `$cli` to the path you found and call `& $cli`, or run `Set-Alias designcraft-cli $cli` once. Windows PowerShell 5.1 drops the double quotes inside inline JSON passed to an `.exe`. For JSON without spaces, write each quote as `\"`. For JSON with spaces, put the commands in a script file and run `designcraft-cli script`. Never replace an existing `designcraft-cli` of a different version without telling the user.
<!-- os:end -->

Building from source (`cargo install --path apps/designcraft-cli --locked`) is a developer path only: it needs the full Rust toolchain and minutes of compiling. Prefer a release binary.

### CLI reference (exact, from `apps/designcraft-cli/src/main.rs`)
```
designcraft-cli run [--in FILE(.designcraft|.idml|.indd|.indt) | --sample] [--cmd ID[=JSON]]...
                   [--page N] [--scale S] [--pdf-options JSON] [--export OUT] [--all-pages DIR]
designcraft-cli commands [FILTER]          # engine commands as JSON; FILTER matches id/label/menu
designcraft-cli describe COMMAND           # label, menu path, shortcut and parameters of one command
designcraft-cli script [FILE|-] [--in FILE | --sample] [--connect PORT] [--save OUT]
                       [--export OUT] [--keep-going] [--help]
designcraft-cli app [--port PORT] COMMAND [JSON] | app --method METHOD [JSON]
designcraft-cli mcp [--connect PORT] [--sample] [--headless] [--when-closed launch|headless|error]
                      [--automation-read-root DIR]... [--automation-write-root DIR]...
designcraft-cli perf [--pages N] [--frames N] [--chars N] [--images N] [--runs N] [--strict]
designcraft-cli bench FILE [--runs N]
designcraft-cli validate-pdf FILE.pdf [--standard x4|x1a] | thumbnail FILE.designcraft OUT.png [SIZE]
designcraft-cli links | --version
```
- `--page`, `--scale` and `--pdf-options` apply to the `--export`s that **follow** them; one left after the last export is an error.
- `--export` picks the writer from the extension: `.png`/`.jpg`/`.jpeg` (a page), `.pdf`, `.designcraft` (Save As), `.idml`, `.epub`, `.pptx`, `.html`/`.htm`, `.rtf`/`.txt`; an unknown extension is an error and *nothing runs*; a name with no extension is a PNG of the page.
- `run --cmd ID=JSON` uses `$N.path`/`$last.path` references; a params key the command's description doesn't name is an error (checked by the CLI, MCP and control channel).
- `script` prints `{"completed": n, "results": [...]}` plus `failedIndex`/`failedCommand`/`error` and exits non-zero on failure; `--keep-going` records failures as results instead. Scripts are subject to the depth/step/byte limits above.
- `mcp` roots may each be repeated; a path inside any root of its kind passes. Plain `mcp` **refuses to start without both roots** (`mcp needs folders to keep to…`); `--connect PORT` needs none, and roots given with it must contain the agent window's agent folders. `--headless` forces the windowless session; `--when-closed` overrides the closed-app choice for one run.
- `thumbnail` writes the document's **saved** first-page preview (fitted to `SIZE` px, never rendered) and refuses an output that names the input document; a file without a preview is an error. `validate-pdf` defaults to the file's own `GTS_PDFXVersion` and prints `standard` plus a separate `warnings` array.
