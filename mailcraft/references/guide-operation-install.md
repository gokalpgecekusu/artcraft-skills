# mailcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

<!-- os:macos -->
### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher does not install MailCraft's macOS build, and it does not put
`mailcraft-cli` on your `PATH`; the bundle ships no CLI binary. The CLI is published on the app's
GitHub release as `mailcraft-cli-0.19.0-macos-universal.zip`, with `SHA256SUMS.txt` beside it.
`mailcraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v mailcraft-cli`. If it answers, `mailcraft-cli --version` must report
   `mailcraft-cli 0.19.0`. A different version means the CLI and the app have drifted: re-check
   `mailcraft-cli commands --json` before trusting ids.
2. **Bundle copy** — skip it: the launcher's bundle holds only `MailCraft`; go to step 3.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.19.0
REL="https://github.com/UCSLabs/mailcraft/releases/download/v$APP_VER"
ASSET="mailcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/mailcraft-cli" && cd "$HOME/Downloads/mailcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 mailcraft-cli-*/mailcraft-cli "$HOME/.local/bin/mailcraft-cli"
"$HOME/.local/bin/mailcraft-cli" --version
```

The zip unpacks to one top-level directory holding `mailcraft-cli` (the release workflow's macOS
smoke job runs `ls "$dir"/*/mailcraft-cli`; `.github/workflows/package.yml`). `~/.local/bin` must be
on `PATH`: `export PATH="$HOME/.local/bin:$PATH"`.

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `mailcraft-cli` of a different version without telling the user. Building from source
(`cargo run --release -p mailcraft-cli -- …`, or `cargo install --path apps/mailcraft-cli --locked`)
is a developer path only — full Rust toolchain, minutes of compiling; prefer the release binary.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI

The deb and rpm put `mailcraft-cli` in `/usr/bin`, and the tarball holds it in `bin/`.
`mailcraft-cli` answering *command not found* means "not on `PATH`" or "not installed yet", not
"not supported".

Find it, in this order:

1. **On `PATH`**:

```sh
command -v mailcraft-cli && mailcraft-cli --version    # mailcraft-cli 0.19.0
```

   A different version means the CLI and the app have drifted: re-check `mailcraft-cli commands --json` before trusting ids.
2. **Flatpak**: `flatpak run --command=mailcraft-cli io.github.billsecond.mailcraft --version`
   (`packaging/linux/flatpak-bundle.sh`). The sandbox limits which files it sees.
3. **Tarball from the release**, user-local, no `sudo`. Use it for the AppImage too, because the
   AppImage starts the window:

```sh
V=0.19.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="mailcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/UCSLabs/mailcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/mailcraft-cli" && cd "$HOME/Downloads/mailcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name mailcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/mailcraft-cli"   # fails if that name exists
export PATH="$HOME/.local/bin:$PATH"
```

Rules: never `sudo` into `/usr/local`, and never replace an existing `mailcraft-cli` of a different
version without telling the user. The programs need glibc 2.35 or later. Building from source
(`cargo run --release -p mailcraft-cli -- …`, or `cargo install --path apps/mailcraft-cli --locked`)
is a developer path only: it needs the full Rust toolchain and minutes of compiling. Prefer the
installed or release binary.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI

The MSI puts `mailcraft-cli.exe` beside `mailcraft.exe` in `C:\Program Files\MailCraft\` and does
not add that folder to `PATH` (`packaging/windows/mailcraft.wxs`). The portable zip holds both too.
`mailcraft-cli` answering *command not found* means "not on `PATH`" or "not installed yet", not
"not supported".

Find it, in this order:

1. **Installed copy**:

```powershell
$cli = "$env:ProgramFiles\MailCraft\mailcraft-cli.exe"
& $cli --version                                  # mailcraft-cli 0.19.0
```

2. **On `PATH`**: `Get-Command mailcraft-cli -ErrorAction SilentlyContinue`. If it answers, set
   `$cli = 'mailcraft-cli'`; `& $cli --version` must report `mailcraft-cli 0.19.0`. A different
   version means the CLI and the app have drifted: re-check `& $cli commands --json` before trusting
   ids.
3. **Portable zip from the release**, which needs no administrator rights:

```powershell
$v = '0.19.0'; $a = "mailcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/UCSLabs/mailcraft/releases/download/v$v"
$dir = "$HOME\Downloads\mailcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter mailcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

Rules: never replace an existing `mailcraft-cli` of a different version without telling the user.
Building from source (`cargo run --release -p mailcraft-cli -- …`, or
`cargo install --path apps/mailcraft-cli --locked`) is a developer path only: it needs the full Rust
toolchain and minutes of compiling. Prefer the installed or release binary.
<!-- os:end -->
