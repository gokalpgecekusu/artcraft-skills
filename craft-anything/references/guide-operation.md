# craft-anything — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
- GUI: `open -a "Craft Anything"`; the app binary is `Contents/MacOS/craft-anything`. Do not launch the GUI just to run a CLI command — see *Getting the CLI* below for where `craft-anything-cli` lives and how to install it.
<!-- os:end -->
<!-- os:linux -->
- GUI: open "Craft Anything" from the applications menu, or run `craft-anything` (deb and rpm; the tarball has it in `bin/`). Do not launch the GUI just to run a CLI command: see *Getting the CLI* below.
<!-- os:end -->
<!-- os:windows -->
- GUI: open "Craft Anything" from the Start Menu, or run `Start-Process "$env:ProgramFiles\Craft Anything\craft-anything.exe"`. Do not launch the GUI just to run a CLI command: see *Getting the CLI* below.
<!-- os:end -->
- Mode: switch Clean room/Deep in the title bar or Settings, `craft-anything-cli settings-set --key deep_mode --value true`, or `--deep`/`--clean-room` per CLI run.
- Typical agent flow:
<!-- os:macos linux -->
  ```sh
  craft-anything-cli doctor                      # what's missing (agents, engines, AI)
  craft-anything-cli capabilities                # toolsets, availability, engines
  craft-anything-cli triage ./target.bin         # first look, evidence records
  craft-anything-cli rebuild https://example.com "Recreate this website" --rounds 2
  craft-anything-cli rebuild - "A snake game in Rust"
  craft-anything-cli rebuild https://example.com "Make the header blue" --continue-in "<folder>"
  craft-anything-cli report --out report.md      # readable report from the ledger
  ```
<!-- os:end -->
<!-- os:windows -->
  ```powershell
  & $cli doctor                      # what's missing (agents, engines, AI)
  & $cli capabilities                # toolsets, availability, engines
  & $cli triage ./target.bin         # first look, evidence records
  & $cli rebuild https://example.com "Recreate this website" --rounds 2
  & $cli rebuild - "A snake game in Rust"
  & $cli rebuild https://example.com "Make the header blue" --continue-in "<folder>"
  & $cli report --out report.md      # readable report from the ledger
  ```
<!-- os:end -->
- Per-project controls (the tool's `--project` is the project folder, not the CLI's global evidence project):
<!-- os:macos linux -->
  ```sh
  craft-anything-cli project-approvals-set --project "<project folder>"
  craft-anything-cli project-approvals-set --project "<project folder>" --kind publish --mode refuse
  craft-anything-cli project-assets-budget --project "<project folder>" --budget-usd 10
  craft-anything-cli project-assets-allow  --project "<project folder>" --allow true
  ```
<!-- os:end -->
<!-- os:windows -->
  ```powershell
  & $cli project-approvals-set --project "<project folder>"
  & $cli project-approvals-set --project "<project folder>" --kind publish --mode refuse
  & $cli project-assets-budget --project "<project folder>" --budget-usd 10
  & $cli project-assets-allow  --project "<project folder>" --allow true
  ```
<!-- os:end -->
- Websites: `craft-anything-cli web-site-sign-in --url https://example.com` (a visible window; the person signs in and closes it), `web-site-sign-out --url …` to forget it, `web-standin-build` / `web-standin-start` / `web-standin-show` for a recorded backend, `web-openapi-export` for the recorded API.
- Read a source text without a build: `craft-anything-cli core-text-read --path "<absolute path to notes.md>" --offset 0 --limit 200`.
- Serve the tools: `craft-anything-cli mcp --all-tools` (all 334 in Deep) or `craft-anything-cli mcp --restricted --inbox "<folder>"` on a shared host. A Clean room server can list only the 117 Clean-room tools, whatever `--all-tools` says. The global `--allow-run` skips the consent prompt for tools that run code or change a device: never pass it from an agent session (an agent's CLI ignores it — see *Working with an AI agent*), and only the person enables it, on a target they own; consent stays theirs.
<!-- os:macos -->
- Settings live in `config.toml` (`engine::settings::config_dir()`, version 3, written owner-only `0600` in a `0700` folder); `craft-anything-cli doctor` output is the live answer for paths and installed engines.
<!-- os:end -->
<!-- os:linux -->
- Settings live in `config.toml`, version 3, in `$XDG_CONFIG_HOME/craft-anything/`, default `~/.config/craft-anything/`, written owner-only `0600` in a `0700` folder (`crates/engine/src/settings.rs` `config_dir()`). `CRAFT_ANYTHING_CONFIG_DIR` overrides it. New projects go to `Craft Anything` in the XDG documents folder, else in the home folder. `craft-anything-cli doctor` output is the live answer for paths and installed engines.
- MCP client entry: the command is the full path of `craft-anything-cli` (`/usr/bin/craft-anything-cli` from a deb or rpm) with the argument `mcp`. For the AppImage, the command is the AppImage path and the arguments are `--cli` and `mcp`.
<!-- os:end -->
<!-- os:windows -->
- Settings live in `config.toml`, version 3 (`crates/engine/src/settings.rs` `config_dir()`). The installed app and its CLI use `%APPDATA%\craft-anything\`. The portable zip ships `portable.txt`, so its copy keeps settings, logs and the engine store in `CraftAnythingData\` beside the `.exe` files. `CRAFT_ANYTHING_CONFIG_DIR` overrides both. New projects go to `Documents\Craft Anything`. `& $cli doctor` output is the live answer for paths and installed engines.
- MCP client entry: give the full path of `craft-anything-cli.exe` as the command and `mcp` as the argument. For a default install the JSON values are `"command":"C:\\Program Files\\Craft Anything\\craft-anything-cli.exe","args":["mcp"]`.
<!-- os:end -->

<!-- os:macos -->
### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `Craft Anything.app`; it does not put `craft-anything-cli` on your
`PATH`. It **does** ship a copy inside the bundle at
`/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli`, the same build as the app, so
a launcher install can use that binary directly. The CLI is published on the app's GitHub release,
`craft-anything-cli-0.7.0-macos-universal.zip` (30,864,762 bytes / 29.4 MB), so
`craft-anything-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v craft-anything-cli`. If it answers, `craft-anything-cli --version`
   must print `craft-anything-cli 0.7.0`. A different version means the CLI
   and the app have drifted: re-check `craft-anything-cli capabilities` before trusting ids.
2. **Bundle copy** — `"/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli"
   --version`; to make it callable as `craft-anything-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli"
   ~/.local/bin/craft-anything-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.7.0
REL="https://github.com/storytold/craft-anything/releases/download/v$APP_VER"
ASSET="craft-anything-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/craft-anything-cli" && cd "$HOME/Downloads/craft-anything-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "craft-anything-cli-$APP_VER-macos-universal/craft-anything-cli" "$HOME/.local/bin/craft-anything-cli"
"$HOME/.local/bin/craft-anything-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `craft-anything-cli` of a different version without telling the user. Building from source
(`cargo install --path apps/craft-anything-cli --locked`) is a developer path only — full Rust
1.97+ toolchain, minutes of compiling; prefer the release binary above. Prefer the bundle copy
(step 2) — it is the same build as the app; a downloaded CLI is only needed on a machine without
the app.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI (the Linux packages carry it)

Find it, in this order:

1. **Installed copy**: the deb and rpm put it at `/usr/bin/craft-anything-cli`.

```sh
command -v craft-anything-cli && craft-anything-cli --version    # craft-anything-cli 0.7.0
```

   A different version means the CLI and the app have drifted: re-check `craft-anything-cli capabilities` before trusting ids.
2. **AppImage**: it carries the CLI. Run `<AppImage> --cli <command>`, or link the AppImage under the name `craft-anything-cli` (`README.md` "Linux"; `packaging/linux/apprun-test.sh`):

```sh
mkdir -p "$HOME/.local/bin" && ln -s /full/path/to/craft-anything-0.7.0-linux-x86_64.AppImage "$HOME/.local/bin/craft-anything-cli"
```

3. **Flatpak**: `flatpak run --command=craft-anything-cli ai.storyteller.craft-anything --version` (`packaging/linux/flatpak-bundle.sh`). The sandbox cannot start a browser or use compilers on the computer. Use another package to study websites or to build (`README.md` "Linux").
4. **Tarball from the release**, user-local, no `sudo`:

```sh
V=0.7.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="craft-anything-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/craft-anything/releases/download/v$V"
mkdir -p "$HOME/Downloads/craft-anything-cli" && cd "$HOME/Downloads/craft-anything-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name craft-anything-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/craft-anything-cli"   # fails if that name exists
export PATH="$HOME/.local/bin:$PATH"
```

Rules: never `sudo` into `/usr/local`, and never replace an existing `craft-anything-cli` of a
different version without telling the user. The programs need glibc 2.35 or later. Building from
source (`cargo install --path apps/craft-anything-cli --locked`) is a developer path only: it needs
the full Rust 1.97+ toolchain and minutes of compiling. Prefer the installed or release binary.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI (the MSI installs it, but not on `PATH`)

The MSI installs for all users into `C:\Program Files\Craft Anything\` and puts
`craft-anything-cli.exe` beside the app. It does not add that folder to `PATH`
(`packaging/windows/craft-anything.wxs`).

Find it, in this order:

1. **Installed copy**. The installer lets the person pick another folder and records it in the registry:

```powershell
$cli = "$env:ProgramFiles\Craft Anything\craft-anything-cli.exe"
if (-not (Test-Path $cli)) {
  $dir = (Get-ItemProperty 'HKLM:\SOFTWARE\Craft Anything' -ErrorAction SilentlyContinue).InstallDir
  if ($dir) { $cli = Join-Path $dir 'craft-anything-cli.exe' }
}
& $cli --version                                  # craft-anything-cli 0.7.0
```

2. **On `PATH`**: `Get-Command craft-anything-cli -ErrorAction SilentlyContinue`. If it answers, set
   `$cli = 'craft-anything-cli'` and check `& $cli --version`. A different version means the CLI
   and the app have drifted: re-check `& $cli capabilities` before trusting ids.
3. **Download the portable zip** from the release. It holds the app and the CLI, and needs no administrator rights:

```powershell
$v = '0.7.0'; $a = "craft-anything-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/craft-anything/releases/download/v$v"
$dir = "$HOME\Downloads\craft-anything-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter craft-anything-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The portable copy does not see the installed app's settings, because of `portable.txt`. Set
`$env:CRAFT_ANYTHING_CONFIG_DIR = "$env:APPDATA\craft-anything"` when the user wants it to share them.

Rules: never replace an existing `craft-anything-cli` of a different version without telling the
user. Building from source (`cargo install --path apps/craft-anything-cli --locked`) is a developer
path only: it needs the full Rust 1.97+ toolchain and minutes of compiling. Prefer the installed
copy: it is the same build as the app.
<!-- os:end -->
