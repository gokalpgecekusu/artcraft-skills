# solidcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Getting the CLI (the launcher installs the app, not the CLI)

A pure-Python wheel also exists: `pip install solidcraft` gives a `solidcraft` command that downloads the
matching CLI on first run, so `uvx solidcraft mcp` works without a manual install.

<!-- os:macos -->
On macOS, the ArtCraft Launcher installs `SolidCraft.app`; it does not put `solidcraft-cli` on your `PATH`.
It **does** ship a copy inside the bundle at
`/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli`, the same build as the app, so a
launcher install can use that binary directly. The CLI is published on the app's GitHub release as
**arch-specific** zips: `solidcraft-cli-0.79.0-macos-aarch64.zip` or
`solidcraft-cli-0.79.0-macos-x86_64.zip` under
`https://github.com/tangency-labs/solidcraft/releases/download/v0.79.0/` — so `solidcraft-cli`
answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v solidcraft-cli`. If it answers, `solidcraft-cli --version` must
   report `0.79.0`. A different version means the CLI and the app have drifted:
   re-check `solidcraft-cli commands` before trusting ids.
2. **Bundle copy** — `"/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli" --version`; to
   make it callable as `solidcraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli" ~/.local/bin/solidcraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.79.0
REL="https://github.com/tangency-labs/solidcraft/releases/download/v$APP_VER"
# pick the archive for this Mac: aarch64 on Apple silicon, x86_64 on Intel
[ "$(uname -m)" = "arm64" ] && ARCH=aarch64 || ARCH=x86_64
ASSET="solidcraft-cli-$APP_VER-macos-$ARCH.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/solidcraft-cli" && cd "$HOME/Downloads/solidcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "solidcraft-cli-$APP_VER-macos-$ARCH/solidcraft-cli" "$HOME/.local/bin/solidcraft-cli"
"$HOME/.local/bin/solidcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `solidcraft-cli` of a different version without telling the user. Prefer the bundle copy
(step 2) — it is the same build as the app; a downloaded CLI is only needed on a machine without
the app.
<!-- os:end -->

<!-- os:windows -->

#### Windows

The CLI-only asset is `solidcraft-cli-0.79.0-windows-x64.zip` (`arm64` and `x86` zips exist too). The MSI and the `-portable.zip` also hold a `solidcraft-cli.exe`. It is a small launcher that runs `solidcraft.exe --cli`, so keep it beside the app.

Find it, in this order:

1. **On `PATH`**: `Get-Command solidcraft-cli.exe`, then check `--version`.
2. **MSI install**: `C:\Program Files\SolidCraft\solidcraft-cli.exe` (all users) or `$env:LOCALAPPDATA\Programs\SolidCraft\solidcraft-cli.exe` (just for me). The installer adds that folder to `PATH`.
3. **Download the CLI zip**, in PowerShell:

```powershell
$v = '0.79.0'; $a = "solidcraft-cli-$v-windows-x64.zip"
$rel = "https://github.com/tangency-labs/solidcraft/releases/download/v$v"
$dir = "$HOME\Downloads\solidcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter solidcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

Call it as `& $cli <verb>`, or add its folder for this session with `$env:Path = "$(Split-Path $cli);$env:Path"`. The Windows downloads are not signed, so SmartScreen may warn; tell the user before they choose to run it.

Rules: never unzip into `C:\Program Files`, and never replace an existing `solidcraft-cli.exe` of a
different version without telling the user. Prefer the installed copy; download the CLI zip only on a
machine without the app.
<!-- os:end -->

<!-- os:linux -->
#### Linux

The CLI-only asset is `solidcraft-cli-0.79.0-linux-x86_64.tar.gz` (an `aarch64` tarball exists too). It
holds the real CLI and licence files. The deb and the full tarball hold `solidcraft-cli` as a small
launcher that runs `solidcraft --cli`, so keep it beside the app.

Find it, in this order:

1. **On `PATH`**: `command -v solidcraft-cli`, then check `--version`. A deb or rpm install puts it at
   `/usr/bin/solidcraft-cli`.
2. **AppImage**: its first start writes a `solidcraft-cli` wrapper to `~/.local/bin`, unless desktop
   integration is off (`packaging/linux/AppRun`).
3. **Flatpak**: `flatpak run --command=solidcraft-cli io.tangencylabs.solidcraft --version`. The
   sandbox reaches the Documents folder, not the whole home folder.
4. **Download the CLI tarball** from the release:

```sh
V=0.79.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="solidcraft-cli-$V-linux-$ARCH.tar.gz"
REL="https://github.com/tangency-labs/solidcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/solidcraft-cli" && cd "$HOME/Downloads/solidcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name solidcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

Call it as `"$CLI" <verb>`, or link it: `mkdir -p ~/.local/bin && ln -s "$CLI" ~/.local/bin/solidcraft-cli`,
with `~/.local/bin` on `PATH`.

Rules: never `sudo` into `/usr/local`, and never replace an existing `solidcraft-cli` of a different
version without telling the user. Prefer an installed package.
<!-- os:end -->
