# anicraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Desktop.** Launch with `open -a "AniCraft"` on macOS (native builds elsewhere).
<!-- os:end -->
<!-- os:windows -->
**Desktop.** Launch AniCraft from the Start menu, or run `anicraft.exe` from its install folder. Settings, `Logs\` and `Recovery\` live in `%APPDATA%\AniCraft`.
<!-- os:end -->
<!-- os:linux -->
**Desktop.** Launch AniCraft from the desktop menu, or run `anicraft` (deb, rpm), `bin/anicraft` in the unpacked tarball, the AppImage file, or `flatpak run ai.storyteller.anicraft`. Settings, `Logs/` and `Recovery/` live in `$XDG_CONFIG_HOME/anicraft`, by default `~/.config/anicraft`; an unpacked tarball uses its own `data/` folder instead.
<!-- os:end -->
The window holds one document: a start screen offers New presets, Open, the sample and recent files; after that the stage, tools, timeline, Properties and Library are the main surfaces (`src/start.rs`, `src/app.rs`).

### Getting the CLI (the launcher installs the app, not the CLI)

<!-- os:macos -->
The ArtCraft Launcher installs `AniCraft.app`; it does not put `anicraft-cli` on your `PATH`.
It **does** ship a copy inside the bundle at `/Applications/AniCraft.app/Contents/MacOS/anicraft-cli`,
the same build as the app, so a launcher install can use that binary directly. The CLI is published
on the app's GitHub release, `anicraft-cli-0.4.0-macos-universal.zip` (28,246,350 bytes), so `anicraft-cli`
answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v anicraft-cli`. If it answers, `anicraft-cli --version` must report a
   version matching your AniCraft build. A different version means the CLI and the app have
   drifted: re-check ids with `anicraft-cli commands` before trusting them.
2. **Bundle copy** — `"/Applications/AniCraft.app/Contents/MacOS/anicraft-cli" --version`; to make
   it callable as `anicraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/AniCraft.app/Contents/MacOS/anicraft-cli" ~/.local/bin/anicraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.4.0
REL="https://github.com/storytold/anicraft/releases/download/v$APP_VER"
ASSET="anicraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/anicraft-cli" && cd "$HOME/Downloads/anicraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "anicraft-cli-$APP_VER-macos-universal/anicraft-cli" "$HOME/.local/bin/anicraft-cli"
"$HOME/.local/bin/anicraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `anicraft-cli` of a different version without telling the user. Prefer the bundle copy
(step 2) — it is the same build as the app; a downloaded CLI is only needed on a machine without
the app.
<!-- os:end -->

<!-- os:windows -->
The release has no separate Windows CLI zip. The MSI installer and the portable zip both hold
`anicraft-cli.exe` beside `anicraft.exe`, so `anicraft-cli` answering *command not found* means
"not on `PATH`" or "not installed yet", not "not supported". The installer does not add its folder
to `PATH`.

Find it, in this order:

1. **On `PATH`**: `Get-Command anicraft-cli.exe`, then check `--version`.
2. **Installed copy**: the installer defaults to the current account and also offers an install for
   everyone.

   ```powershell
   $cli = "$env:LOCALAPPDATA\Programs\ArtCraft\AniCraft\anicraft-cli.exe"
   if (-not (Test-Path $cli)) { $cli = "$env:ProgramFiles\ArtCraft\AniCraft\anicraft-cli.exe" }
   & $cli --version
   ```

3. **Download the portable zip** from the release, in Windows PowerShell:

```powershell
$v = '0.4.0'; $a = "anicraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/anicraft/releases/download/v$v"
$dir = "$HOME\Downloads\anicraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter anicraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

`--version` must report `0.4.0`. A different version means the CLI and the app have drifted:
re-check ids with `anicraft-cli commands` before trusting them. Where this skill writes
`anicraft-cli`, call `& $cli`, or add its folder to `PATH` for this session:
`$env:Path = "$(Split-Path $cli);$env:Path"`.

The portable zip has its files at the root and carries an `anicraft-portable` marker file, so that
copy keeps its settings in a `data\` folder beside the programs. An arm64 zip exists too.

Rules: never unzip into `C:\Program Files`, and never replace an existing `anicraft-cli.exe` of a
different version without telling the user. Prefer the installed copy; download only on a machine
without the app.
<!-- os:end -->

<!-- os:linux -->
The deb, rpm, Flatpak and tarball packages hold `anicraft-cli`; the release publishes no separate
Linux CLI archive. So `anicraft-cli` answering *command not found* means "not on `PATH`" or "not
installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`**: `command -v anicraft-cli`, then check `--version`. A deb or rpm install puts it at
   `/usr/bin/anicraft-cli`.
2. **Flatpak**: `flatpak run --command=anicraft-cli ai.storyteller.anicraft --version`. The sandbox
   limits which files it can reach.
3. **AppImage**: it starts the desktop app only. Use step 4 for the CLI.
4. **Download the tarball** from the release:

```sh
V=0.4.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="anicraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/anicraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/anicraft-cli" && cd "$HOME/Downloads/anicraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name anicraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

`--version` must report `0.4.0`. A different version means the CLI and the app have drifted: re-check
ids with `anicraft-cli commands` before trusting them. To call it by name, link it:
`mkdir -p ~/.local/bin && ln -s "$CLI" ~/.local/bin/anicraft-cli`, with `~/.local/bin` on `PATH`.

The tarball carries an `anicraft-portable` marker file, so that copy keeps its settings in a `data/`
folder beside `bin/`.

Rules: never `sudo` into `/usr/local`, and never replace an existing `anicraft-cli` of a different
version without telling the user. Prefer an installed package.
<!-- os:end -->

**Core workflow.** Draw on the active layer at the playhead → insert keyframes (`F6`) or blank keyframes (`F7`) → create a classic tween (`timeline.create_tween`) or shape tween (`timeline.create_shape_tween`) → scrub or play → save `.anicraft` → export or publish. Opening `.fla`/`.xfl` imports into an untitled document; Save then asks for a new `.anicraft` name and never overwrites the source (`crates/engine/src/cmds_file.rs`).

**Headless CLI.** All subcommands operate through the same engine and command ids:

| Command | Use |
|---|---|
| `anicraft-cli --version` | `anicraft-cli 0.4.0` |
| `anicraft-cli info <file\|--sample>` | Document JSON: stage, scenes, layers, keyframes, library, sounds, selection, revision |
| `anicraft-cli commands` | The 406-command registry as JSON |
| `anicraft-cli formats` | Built-in and plug-in export formats as JSON |
| `anicraft-cli render <file\|--sample> --out frame.png [--frame N] [--scale S]` | One PNG frame |
| `anicraft-cli render-seq <file\|--sample> --out-dir dir [--from A] [--to B] [--scale S]` | PNG sequence |
| `anicraft-cli gif <file\|--sample> --out anim.gif [--from A] [--to B] [--scale S] [--overwrite yes]` | Animated GIF |
| `anicraft-cli apng\|webp <file\|--sample> --out anim.png\|anim.webp [--from A] [--to B] [--scale S] [--overwrite yes]` | Animated PNG or WebP |
| `anicraft-cli export <file\|--sample> --format ID --out path [--options JSON]` | Any built-in format or exporter plug-in |
| `anicraft-cli new --out file.anicraft [--width W] [--height H] [--fps F]` | New document |
| `anicraft-cli exec <file\|--sample> <id> '<json>' [--save out.anicraft] [--in-place]` | One command |
| `anicraft-cli run <file\|--sample> script.json [--save out.anicraft] [--in-place]` | A JSON array of `{"cmd","params"}` steps |
| `anicraft-cli guide --out dir` / `guide search <words>` | User guide as HTML pages, or search it |
| `anicraft-cli fla-dump legacy.fla` | Legacy Flash 8–CS4 `.fla` stream and CPic tag dump |
| `anicraft-cli serve [file\|--sample]` | JSON-lines control channel |
| `anicraft-cli mcp --automation-read-root R --automation-write-root W [file\|--sample] [--bridge PORT]` | MCP server on stdio; both roots required |
| `anicraft-cli bench [--layers N] [--shapes N] [--frames N]` | Performance probe (release build for meaningful numbers) |

<!-- os:windows -->
**Inline JSON in Windows PowerShell 5.1.** PowerShell strips plain double quotes from arguments to an `.exe`, so write `'{\"x\":10}'` wherever a command takes `'<json>'`. A script file for `run` avoids the escaping; save it with `Set-Content -Encoding UTF8` (`run` accepts the BOM).
<!-- os:end -->

Rules that prevent quiet mistakes:

* **Frame bases differ.** CLI `--frame`, `--from` and `--to` are **1-based** (frame 0 is rejected); command params and MCP `anicraft_render`/`anicraft_document` frames are **0-based** (`crates/cli/src/lib.rs` `one_based`; `crates/cli/src/mcp.rs`).
* **A script and the MCP batch use different keys.** CLI `run` takes `[{"cmd":"draw.rect","params":{…}}]`; MCP `anicraft_run_script` takes `{"steps":[{"command":"draw.rect","params":{…}}]}` (`crates/cli/src/lib.rs`; `crates/cli/src/mcp.rs`).
* **Use `"confirm": true`** only after the user agrees; without it, overwriting/deleting/irreversible commands fail with a message (`crates/engine/src/confirm.rs`).
* **Plug-ins are opt-in headless.** Pass `--plugins <folder>` or set `ANICRAFT_PLUGINS`; otherwise headless runs load none and stay repeatable (`crates/cli/src/lib.rs`, `docs/plugins.md`).
* **Save to a new path** when testing (`--save out.anicraft` or `file.save {"path": …}`); `file.save` with no path only works when the session already has a file name. `--save` refuses to overwrite the document it opened unless you pass `--in-place`.

**MCP.** Register `anicraft-cli` as an MCP stdio server. The installed build requires both automation roots: args `["mcp", "--automation-read-root", "<read folder>", "--automation-write-root", "<write folder>", "<document>"]` (or `--sample`); run `anicraft-cli mcp --help` first, since an older build may not take them (`references/cli.md` has the full surface). The server's instructions and tool descriptions are part of the contract: discover commands with `anicraft_commands`, run with `anicraft_run` or `anicraft_run_script`, inspect with `anicraft_document`, look with `anicraft_render` (`docs/mcp.md`, `crates/cli/src/mcp.rs`). `anicraft_render` returns an `image/png` content block plus a one-line description; the picture's longest edge is capped at 2048 px, scale defaults to 0.5 and must be ≤ 4.

<!-- os:windows -->
On Windows the client's `command` is the full path to `anicraft-cli.exe`. Both folders must already exist, and `mcp` has no `--headless` flag: leave it out. A working start, with one folder as both roots:

```powershell
New-Item -ItemType Directory -Force "$HOME\AniCraft-work" | Out-Null
& $cli mcp --automation-read-root "$HOME\AniCraft-work" --automation-write-root "$HOME\AniCraft-work" --sample
```
<!-- os:end -->
<!-- os:linux -->
On Linux both folders must already exist, and `mcp` has no `--headless` flag: leave it out. A working start, with one folder as both roots:

```sh
mkdir -p "$HOME/AniCraft-work"
anicraft-cli mcp --automation-read-root "$HOME/AniCraft-work" --automation-write-root "$HOME/AniCraft-work" --sample
```
<!-- os:end -->

**Live window (GUI).** Start AniCraft with `anicraft --control <port>` (or `ANICRAFT_CONTROL_PORT`; 9878 is the convention) and pass `--bridge <port>` to `anicraft-cli mcp`. The status bar shows "Remote control on"; `ANICRAFT_CONTROL_TOKEN` supplies the token if the app cannot save it. Without `--control` nothing listens, and launching the GUI is outside this skill's normal loop.
<!-- os:windows -->
On Windows, start the window with `& "$env:LOCALAPPDATA\Programs\ArtCraft\AniCraft\anicraft.exe" --control 9878`. The app writes `control.json` to `%APPDATA%\AniCraft`. A portable copy writes it to its `data\` folder, so set `ANICRAFT_CONTROL_FILE` for the bridge to `<folder>\data\control.json`.
<!-- os:end -->
<!-- os:linux -->
On Linux, start the window with `anicraft --control 9878`. The app writes `control.json` to `$XDG_CONFIG_HOME/anicraft`, by default `~/.config/anicraft`. A tarball copy writes it to its `data/` folder, so set `ANICRAFT_CONTROL_FILE` for the bridge to `<folder>/data/control.json`.
<!-- os:end -->

**Publish.** `publish.settings_get` returns the document's profile; `publish.settings_set` changes formats and options (`format` is one of `html`, `gif`, `apng`, `webp`, `video`, `lottie`, `sprite_sheet`, `png_sequence`, `png`, `svg`, `audio`); `file.publish` writes the enabled formats and returns the report. Output names are relative to the document's folder and `{name}` expands to the document name (`crates/engine/src/publish.rs`; ADR 0060).

**Shortcuts.** The registry stores `Ctrl+…`.
<!-- os:macos -->
macOS renders ⌘ and the Apple modifier order (`src/platform.rs` `shortcut_label`).
<!-- os:end -->
<!-- os:windows linux -->
Windows and Linux show each shortcut as written: `Ctrl`, `Alt`, `Shift` (`src/platform.rs` `shortcut_label`).
<!-- os:end -->
Common defaults: `Ctrl+N/O/S`, `Ctrl+Z`/`Ctrl+Y`, `F5` insert frame, `F6` keyframe, `F7` blank keyframe, `F8` convert to symbol, `Ctrl+F` Find, `Ctrl+Enter` Test Movie, `F1` shortcut editor, `Ctrl+K` command palette, `Shift+F12` Publish. `references/commands.md` lists all 65 registry shortcuts; the in-app editor can rebind everything and only stores changes (`src/keymap.rs`, `src/dialogs.rs`).
