# photocraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
### Launch (macOS)

```sh
open -a PhotoCraft                        # normal GUI launch
open -a PhotoCraft /path/to/file.psd      # open a file in the running instance
open -a PhotoCraft --args --control 7878 --control-token-file "$HOME/.photocraft/control.token" \
     --automation-read-root "$PWD" --automation-write-root "$PWD"
```

- Binary: `Contents/MacOS/PhotoCraft` inside the app bundle. **The macOS bundle also ships `photocraft-cli` beside it** (`Contents/MacOS/photocraft-cli`) — *Getting the CLI* below covers that copy, the release download and the `PATH` step; other platforms also get a Linux `.deb`/`.rpm`.
<!-- os:end -->
<!-- os:windows -->
### Launch (Windows)

```powershell
$app = "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft.exe"   # all users: "$env:ProgramFiles\ArtCraft\PhotoCraft\photocraft.exe"
& $app                                    # normal GUI launch
& $app "C:\path\to\file.psd"              # open a file in the running instance
& $app --control 7878 --control-token-file "$HOME\.photocraft\control.token" --automation-read-root "$PWD" --automation-write-root "$PWD"
```

- Binary: `photocraft.exe` in the install folder, with `photocraft-cli.exe` beside it. *Getting the CLI* below covers that copy and the portable zip. `photocraft.exe` is a window program, so the prompt returns at once.
<!-- os:end -->
<!-- os:linux -->
### Launch (Linux)

```sh
photocraft                                     # normal GUI launch, deb or rpm install
photocraft /path/to/file.psd                   # open a file in the running instance
photocraft --control 7878 --control-token-file "$HOME/.photocraft/control.token" \
     --automation-read-root "$PWD" --automation-write-root "$PWD"
flatpak run ai.storyteller.photocraft          # Flatpak install
./photocraft-0.24.6-linux-x86_64.AppImage      # AppImage
```

- Binary: `/usr/bin/photocraft` for the deb and rpm, with `photocraft-cli` beside it. *Getting the CLI* below covers the other packages.
- The first AppImage GUI launch registers a launcher icon and menu entry in `~/.local/share`. Set `PHOTOCRAFT_NO_DESKTOP_INTEGRATION=1` to skip that.
<!-- os:end -->
- App flags, parsed by clap so a typo is a usage error (exit 2): files, `-h/--help`, `--version`, `--safe-gpu`, `--in-window-menus`, `--new-instance`, `--present-mode <fifo|vsync|autovsync|novsync|immediate|mailbox|autonovsync>`, `--frame-latency <1..3>`, `--stroke-trace <stderr|FILE.csv>`, `--control <port>`, `--control-token <64-hex>`, `--control-token-file <path>`, `--automation-read-root <dir>` (repeatable), `--automation-write-root <dir>`, `--` (`apps/photocraft/src/launch_args.rs`). Env equivalents: `PHOTOCRAFT_CONTROL_PORT`, `PHOTOCRAFT_CONTROL_TOKEN(_FILE)`, `PHOTOCRAFT_AUTOMATION_{READ,WRITE}_ROOT`, `PHOTOCRAFT_CONFIG_DIR`, `PHOTOCRAFT_NEW_INSTANCE`.
- With `--control` and no token flags, a fresh 256-bit token is generated and printed to stderr; a `--control-token-file` is created when missing and reused when present. Treat the token as a credential: it grants the whole non-filesystem control surface over unencrypted loopback (`crates/automation/src/security.rs`, `docs/control-protocol.md`).
- **Without `--control`** the app may serve agents: Preferences › AI Integrations (or the launcher's AI-agents switch when the suite `AI-MCP` flag is on) starts a loopback control server and publishes `agent-connection.json`; the token lives in `agent-control.token` in the settings folder. Launch flags win over the preferences. Turning the switch off stops the server at once.
- Never launch the GUI just to inspect a file — use the CLI.
<!-- os:macos linux -->
- A created `--control-token-file` has mode 0600.
<!-- os:end -->
<!-- os:macos -->
- On macOS occluded windows stop rendering, and `ui.screenshot` raises the window and may steal focus (`ui.screenshot {focus:false}` avoids it).
<!-- os:end -->
<!-- os:windows -->
- Pass `--control-token-file` and keep the file in your user profile. Do not rely on the token printed to stderr, because `photocraft.exe` is a window program.
<!-- os:end -->

<!-- os:macos -->
### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `PhotoCraft.app`; it does not put `photocraft-cli` on your `PATH`. It
**does** ship a copy inside the bundle at `/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli`,
the same build as the app, so a launcher install can use that binary directly. The CLI is
published on the app's GitHub release, `photocraft-cli-0.24.6-macos-universal.zip`
(142,933,916 bytes), so `photocraft-cli` answering *command not found* means "not installed yet",
not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v photocraft-cli`. If it answers, `photocraft-cli --version` must report
   0.24.6. A different version means the CLI and the app have drifted: re-read the version pin at the
   top of this skill before trusting ids.
2. **Bundle copy** — `"/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli" --version`; to make
   it callable as `photocraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli" ~/.local/bin/photocraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.24.6
REL="https://github.com/storytold/photocraft/releases/download/v$APP_VER"
ASSET="photocraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/photocraft-cli" && cd "$HOME/Downloads/photocraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "photocraft-cli-$APP_VER-macos-universal/photocraft-cli" "$HOME/.local/bin/photocraft-cli"
"$HOME/.local/bin/photocraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing
`photocraft-cli` of a different version without telling the user. Prefer the bundle copy (step 2) — it
is the same commit as the app; a downloaded CLI is only needed on a machine without the app.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI (Windows)

The MSI and the portable zip both put `photocraft-cli.exe` beside `photocraft.exe`. Neither adds it to `PATH`.

Find it, in this order:

1. **Installed copy (primary):** `%LOCALAPPDATA%\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe` by default, or `C:\Program Files\ArtCraft\PhotoCraft\photocraft-cli.exe` for an all-users install. For a custom folder, read `InstallDir` under `Software\PhotoCraft` in `HKCU` or `HKLM`.
2. **On `PATH`:** `Get-Command photocraft-cli -ErrorAction SilentlyContinue`. It must report 0.24.6. A different version means the CLI and the app have drifted: re-read the version pin at the top of this skill before trusting ids.
3. **Portable zip:** `photocraft-0.24.6-windows-x64-portable.zip` (216,408,913 bytes, SHA-256 `1ea07afe59fc0e750f3d6bc529fce1834fe36f7985e214e160e84cbe6300b5eb`). Its files sit at the zip root.

```powershell
$v = '0.24.6'; $a = "photocraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/photocraft/releases/download/v$v"
$dir = "$HOME\Downloads\photocraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter photocraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The commands in this file call `photocraft-cli` by name. In each new PowerShell session, point that name at your copy:

```powershell
$cli = "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe"   # or the path of the portable copy
Set-Alias photocraft-cli $cli
photocraft-cli --version
```

A portable copy keeps its settings in `PhotoCraftData\` beside its executables because `portable.txt` sits there. The portable CLI therefore does not see an installed app's `agent-connection.json`: drive an installed app with the installed CLI. Never replace an installed `photocraft-cli.exe` of a different version without telling the user.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI (Linux)

The Linux packages ship `photocraft-cli` with the app. Find it, in this order:

1. **Installed package (primary):** the deb and rpm install `/usr/bin/photocraft-cli`. `command -v photocraft-cli` finds it, and `photocraft-cli --version` must report 0.24.6. A different version means the CLI and the app have drifted: re-read the version pin at the top of this skill before trusting ids.
2. **Flatpak:** `flatpak run --command=photocraft-cli ai.storyteller.photocraft --version`. Use this CLI for a Flatpak app, because the app keeps its data in its own folder. The sandbox may not reach every folder.
3. **AppImage:** `./photocraft-0.24.6-linux-x86_64.AppImage --cli --version`. A symlink to the AppImage named `photocraft-cli` also starts the CLI.
4. **Tarball:** `photocraft-0.24.6-linux-x86_64.tar.gz` (208,252,657 bytes, SHA-256 `b4fe2594df1481a3c24348ecfaab2611e8594f757373b70975f5802635a27859`). The snippet also picks the `aarch64` tarball on an ARM machine.

```sh
V=0.24.6; ARCH=$(uname -m)   # x86_64 or aarch64
A="photocraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/photocraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/photocraft-cli" && cd "$HOME/Downloads/photocraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name photocraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/photocraft-cli"
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"`. If `ln` reports an existing file, check its `--version` and ask the user before replacing it. Never `sudo`; installing a deb or rpm is the user's step.
<!-- os:end -->

Building from source (`cargo install --path apps/photocraft-cli --locked`) is a developer path only — full Rust toolchain, minutes of compiling; prefer the release binary.
