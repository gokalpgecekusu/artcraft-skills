# soundcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
### Launch on macOS

- `open -a SoundCraft`, or `open -a SoundCraft --args --demo`. A terminal launch of the app executable with `--control` prints `SOUNDCRAFT_CONTROL_PORT=<port>` on **stdout**; `open -a … --args` does not show it, so prefer a fixed port there.
<!-- os:end -->
<!-- os:windows -->
### Launch on Windows

- Start SoundCraft from the Start menu, or run `soundcraft.exe` from its install folder: `& "$env:LOCALAPPDATA\Programs\ArtCraft\SoundCraft\soundcraft.exe" --demo`. The release build is a GUI program, so a console may not show its output: pass a fixed port with `--control`.
<!-- os:end -->
<!-- os:linux -->
### Launch on Linux

- Start SoundCraft from the desktop menu, or run `soundcraft` (deb, rpm), `bin/soundcraft` in the unpacked tarball, the AppImage file, or `flatpak run ai.storyteller.soundcraft`. A terminal launch with `--control` prints `SOUNDCRAFT_CONTROL_PORT=<port>` on **stdout**.
<!-- os:end -->
- App flags (`apps/soundcraft/src/launch_args.rs`): `--demo` / `--sample`, `--no-audio` (never open an output device in a smoke test), `--control <port>` (`0` = pick a free port and print it), `--version`/`-V`, `-h`/`--help`, and positional files: `.scraft` opens as a session, `.aaf` opens the Session Data (AAF) window, `.mid`/`.midi`/`.smf` imports MIDI, anything else imports as audio (`crates/ui-egui/src/dialogs/files.rs`).
- Environment: `SOUNDCRAFT_CONTROL_PORT` (port or loopback `host:port`; another host is ignored with a warning), `SOUNDCRAFT_CONFIG_DIR` (the whole settings folder; empty disables it), `SOUNDCRAFT_NO_PREFS` (recommended for agent test runs), `SOUNDCRAFT_NO_SYSTEM_FONTS`, `SOUNDCRAFT_WAYLAND` (Linux: `1` keeps native Wayland instead of XWayland), `RUST_LOG`. On/off variables take `1/on/true/yes` or `0/off/false/no`.
<!-- os:macos -->
- Settings on macOS: `~/Library/Application Support/SoundCraft/` — `ui.json`, `Autosave/`, `Presets/`, `logs/soundcraft.log`. A `portable.txt` beside the executable switches to `<exe dir>/SoundCraftData`.
<!-- os:end -->
<!-- os:windows -->
- Settings on Windows: `%APPDATA%\SoundCraft\`, which holds `ui.json`, `Autosave\`, `Presets\` and `logs\soundcraft.log`. The portable zip ships a `portable.txt` beside the executable, so that copy uses `SoundCraftData` beside it.
- Isolate an agent run in PowerShell: `$env:SOUNDCRAFT_CONFIG_DIR = "$env:TEMP\soundcraft-agent-$PID"`.
<!-- os:end -->
<!-- os:linux -->
- Settings on Linux: `$XDG_CONFIG_HOME/soundcraft/`, by default `~/.config/soundcraft/`, which holds `ui.json`, `Autosave/`, `Presets/` and `logs/soundcraft.log`. A `portable.txt` beside the executable switches to `<exe dir>/SoundCraftData`.
- Isolate an agent run: `export SOUNDCRAFT_CONFIG_DIR="$(mktemp -d)"`.
<!-- os:end -->
- The Nightly channel is a separate build with a launcher-owned profile; do not pass its `--launch-profile`/`--profile-root` flags to `soundcraft-cli` (it refuses them with exit 2).

### Getting the CLI (the launcher installs the app, not the CLI)

<!-- os:macos -->
The ArtCraft Launcher installs `SoundCraft.app`; it does not put `soundcraft-cli` on your `PATH`. It ships **no** CLI binary inside the bundle — `Contents/MacOS` holds only `SoundCraft` — so a launcher-only install has no `soundcraft-cli` at all. The CLI is published on the app's GitHub release: `soundcraft-cli-0.21.0-macos-universal.zip`, **9,862,432 bytes (9.4 MB)**, SHA-256 `8f765ae92917254b5231d75e89acf903f7258f23d1604305385fbe93efcdb6a7` (the `SHA256SUMS.txt` asset is 5,123 bytes). `soundcraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v soundcraft-cli`. If it answers, `soundcraft-cli --version` must report 0.21.0. A different version means the CLI has drifted from this skill: re-check ids with `soundcraft-cli commands` before trusting them.
2. **Bundle copy** — Skip it: `find "/Applications/SoundCraft.app" -name 'soundcraft-cli'` finds nothing, so go to step 3.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.21.0
REL="https://github.com/storytold/soundcraft/releases/download/v$APP_VER"
ASSET="soundcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/soundcraft-cli" && cd "$HOME/Downloads/soundcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "soundcraft-cli-$APP_VER-macos-universal/soundcraft-cli" "$HOME/.local/bin/soundcraft-cli"
"$HOME/.local/bin/soundcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

The downloaded asset unzips to `soundcraft-cli` plus licences and a README, and `--version` prints `soundcraft-cli 0.21.0 (macos aarch64)`. Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `soundcraft-cli` of a different version without telling the user. macOS is what this recipe covers; on Linux/Windows the CLI ships inside the app package.
<!-- os:end -->

<!-- os:windows -->
The Windows MSI installer and portable zip hold `soundcraft-cli.exe` beside `soundcraft.exe`. The
release publishes no separate Windows CLI zip. The installer does not add its folder to `PATH`, so
`soundcraft-cli` answering *command not found* does not mean "not supported".

Find it, in this order:

1. **On `PATH`**: `Get-Command soundcraft-cli.exe`, then check `--version`.
2. **Installed copy**: the installer defaults to the current account and also offers an install for
   everyone.

   ```powershell
   $cli = "$env:LOCALAPPDATA\Programs\ArtCraft\SoundCraft\soundcraft-cli.exe"
   if (-not (Test-Path $cli)) { $cli = "$env:ProgramFiles\ArtCraft\SoundCraft\soundcraft-cli.exe" }
   & $cli --version
   ```

3. **Download the portable zip** from the release, in Windows PowerShell:

```powershell
$v = '0.21.0'; $a = "soundcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/soundcraft/releases/download/v$v"
$dir = "$HOME\Downloads\soundcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter soundcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

`--version` must report 0.21.0. A different version means the CLI has drifted from this skill: re-check
ids with `soundcraft-cli commands` before trusting them. The examples below write `soundcraft-cli`, so
add the folder to `PATH` for this session: `$env:Path = "$(Split-Path $cli);$env:Path"`.

Rules: never unzip into `C:\Program Files`, and never replace an existing `soundcraft-cli.exe` of a
different version without telling the user. Prefer the installed copy. The project README lists the
installers and executables as code-signed.
<!-- os:end -->


<!-- os:linux -->
Every Linux package except the AppImage holds `soundcraft-cli`, so `soundcraft-cli` answering
*command not found* means "not on `PATH`" or "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`**: `command -v soundcraft-cli`. A deb or rpm install puts it at
   `/usr/bin/soundcraft-cli`.
2. **Flatpak**: `flatpak run --command=soundcraft-cli ai.storyteller.soundcraft --version`. The
   sandbox limits which files it can reach.
3. **AppImage**: it starts the desktop app only. Use step 4 for the CLI.
4. **Download the tarball** from the release:

```sh
V=0.21.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="soundcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/soundcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/soundcraft-cli" && cd "$HOME/Downloads/soundcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name soundcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

`--version` must report 0.21.0. A different version means the CLI has drifted from this skill: re-check
ids with `soundcraft-cli commands` before trusting them. To call it by name, link it:
`mkdir -p ~/.local/bin && ln -s "$CLI" ~/.local/bin/soundcraft-cli`, with `~/.local/bin` on `PATH`.

Rules: never `sudo` into `/usr/local`, and never replace an existing `soundcraft-cli` of a different
version without telling the user. Prefer an installed package.
<!-- os:end -->


### Document and window model

One session per app; `session.new`/`session.open`/`session.close` replace it. Programmatic session switches **do not prompt to save** — save first. Edit and Mix are separate views; `window.mix_separate` puts Mix in its own native window. There are no session tabs. The Preferences window is modal: while it is open, menu entries and single-key editing are disabled.

### Positions, references and ranges

- Positions: a JSON integer (or float) is **samples**; `{"seconds": 2.5}` is seconds; a string is parsed in the current main-counter format then all formats, optionally prefixed with `bars_beats:`, `min_secs:`, `timecode:`, `feet_frames:` or `samples:`. CLI `--start`/`--end` parse a bare decimal as seconds.
- Ranges: `start` + `end`, or `start` + `length`; `start` alone is a point range; both omitted = the edit selection. Tracks by id or name; clips by id; buses by case-insensitive name.
- Grid/Nudge: set them by command, not by string guessing — `view.grid {"format":"timecode","follow_main":true}` is unambiguous, and `edit.separate_on_grid` / `edit.move_clips` / `edit.quantize` use whichever scale is current.

### Open, import, save, export

- New/open: `session.new {name?, sample_rate?, bit_depth?: 24, template?: blank|demo}`; `session.open {path}` never fails on missing media (it warns, and returns `missing`); `session.save {path?, replace?}`, `session.save_as`, `session.save_copy`, `session.save_template`, `session.revert`, `session.close`.
- Import: `file.import_audio {path | paths: [..], track?, at?, new_tracks?}`, `file.import_midi`, `file.import_video`, `file.import_clip_groups`, `file.import_session_data`. A file whose rate is more than 128× below the session's is refused before conversion.
- **AAF is two-step:** `file.preview_aaf {"path":"take.aaf","media_dir":"media"}` returns a `plan` plus track/source summaries; pass that `plan` back verbatim to `file.import_aaf {"plan":…, "media_dir":"media", "selected":[0,1], "media":"copy"}`. The GUI path is `window.import_aaf {"path":"take.aaf"}` (app-only), which opens the Session Data window. There is no AAF export.
- Export/bounce: see above. Always read the returned `path`/`bytes`/levels; a completed call does not prove the audio is non-silent. `soundcraft-cli info mix.wav` prints the `bwf.time_reference` a WAV bounce was stamped with. Export to a **fresh path or a regular file**: a hard-linked destination is refused by `write_file` exports and replaced by rename for bounces, and `file.export_clips` will skip an occupied name and write `-2` rather than overwrite it.
- Audio device: `ui.audio_device {"list":true}` returns `{config, device, systems}`; applying reopens the devices and refuses while recording. Save before changing devices. `setup.playback_engine` works programmatically in the desktop app too (it routes through the same device command), but `ui.audio_device` is the direct API.
