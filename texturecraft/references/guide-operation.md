# texturecraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

### Getting the CLI

<!-- os:macos -->
The ArtCraft Launcher installs `TextureCraft.app`, and the macOS bundle also
ships **`texturecraft-cli` beside the app executable**
(`/Applications/TextureCraft.app/Contents/MacOS/texturecraft-cli`; `packaging/macos/package.sh`).
Use it directly or link it onto `PATH`:

```sh
ln -sf "/Applications/TextureCraft.app/Contents/MacOS/texturecraft-cli" "$HOME/.local/bin/texturecraft-cli"
texturecraft-cli --version    # texturecraft-cli 0.7.4 (<sha> <date>)
```

The release also publishes a standalone `texturecraft-cli-0.7.4-macos-universal.zip` with
`SHA256SUMS.txt`; if `texturecraft-cli` is *command not found*, check the bundle path first.

If the app is not installed, or you want the release CLI, download it, verify its checksum and install it:

```sh
APP_VER=0.7.4; A="texturecraft-cli-$APP_VER-macos-universal.zip"
REL="https://github.com/storytold/texturecraft/releases/download/v$APP_VER"
mkdir -p "$HOME/Downloads/texturecraft-cli" "$HOME/.local/bin" && cd "$HOME/Downloads/texturecraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1); got=$(shasum -a 256 "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
unzip -oq "$A"
mkdir -p "$HOME/.local/bin" && install -m 0755 "texturecraft-cli-$APP_VER-macos-universal/texturecraft-cli" "$HOME/.local/bin/texturecraft-cli"
"$HOME/.local/bin/texturecraft-cli" --version
```
<!-- os:end -->
<!-- os:windows -->
The Windows MSI installs for all users into `C:\Program Files\TextureCraft\`
(`packaging/windows/texturecraft.wxs`), with `texturecraft.exe` and `texturecraft-cli.exe` side by
side. The installer does not add the folder to `PATH`. Find the CLI, in this order:

1. **Installed copy (primary):** `C:\Program Files\TextureCraft\texturecraft-cli.exe`. Its
   `--version` must report 0.7.4. A different version means the CLI and the app have drifted: re-read
   the version pin at the top of this skill before trusting ids.
2. **Portable zip:** `texturecraft-0.7.4-windows-x64-portable.zip` (73,993,583 bytes, SHA-256
   `f46c6180e237eaad0a5b07ee509c1ea6f55fcbb837f74f527076e3fdee3b64d5`). The snippet downloads it,
   checks the hash and unpacks it with no installer and no admin rights.

```powershell
$v = "0.7.4"; $a = "texturecraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/texturecraft/releases/download/v$v"
$dir = "$HOME\Downloads\texturecraft-cli"
New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter texturecraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The commands in this file call `texturecraft-cli` by name. In each new PowerShell session, point that
name at your copy:

```powershell
$cli = "$env:ProgramFiles\TextureCraft\texturecraft-cli.exe"   # or the path of the portable copy
Set-Alias texturecraft-cli $cli
texturecraft-cli --version
```

- **Settings folder:** `%APPDATA%\TextureCraft\data\`. The portable zip has no portable mode, so it uses the same folder.
- **Data folder** (brushes, smart materials, presets): `%USERPROFILE%\Documents\TextureCraft\` unless Settings names another one.
- **Control token file:** `%TEMP%\texturecraft-control-<port>.token`.
<!-- os:end -->
<!-- os:linux -->
The Linux packages ship `texturecraft-cli` with the app. Find it, in this order:

1. **Installed package (primary):** the deb and rpm install `/usr/bin/texturecraft-cli`.
   `command -v texturecraft-cli` finds it, and `--version` must report 0.7.4. A different version
   means the CLI and the app have drifted: re-read the version pin at the top of this skill before
   trusting ids.
2. **Flatpak:** `flatpak run --command=texturecraft-cli ai.storyteller.texturecraft --version`. The
   sandbox may not reach every folder.
3. **Tarball:** `texturecraft-0.7.4-linux-x86_64.tar.gz` (71,486,672 bytes, SHA-256
   `7a7c7bfdb5acd432bf98ef8059b958700e5aa5fa6860a226ac2902127f46c332`). The snippet also picks the
   `aarch64` tarball on an ARM machine. The AppImage has no documented CLI entry, so take the CLI
   from the tarball.

```sh
V=0.7.4; ARCH=$(uname -m)   # x86_64 or aarch64
A="texturecraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/texturecraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/texturecraft-cli" && cd "$HOME/Downloads/texturecraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name texturecraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/texturecraft-cli"
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"`.
If `ln` reports an existing file, check its `--version` and ask the user before replacing it. Never
`sudo`; installing a deb or rpm is the user's step.

- **Settings folder:** `$XDG_DATA_HOME/texturecraft/`, or `~/.local/share/texturecraft/` when that variable is unset. A Flatpak install keeps its data under `~/.var/app/ai.storyteller.texturecraft/`.
- **Data folder** (brushes, smart materials, presets): `~/Documents/TextureCraft/` unless Settings names another one.
- **Control token file:** `texturecraft-control-<port>.token` in `$TMPDIR`, or `/tmp` when that variable is unset.
<!-- os:end -->

<!-- os:macos -->
- Launch: `open -a TextureCraft` (binary `/Applications/TextureCraft.app/Contents/MacOS/TextureCraft`).
  One project per window; opening/recent projects replace it, and unsaved changes prompt first.
- Control: `open -a TextureCraft --args --control 7878` on a fresh launch (or run the binary
  directly), then `auth` and methods from `docs/control-protocol.md`. `--empty` starts without the
  sample project.
<!-- os:end -->
<!-- os:windows -->
- Launch: the Start menu entry, or `& "$env:ProgramFiles\TextureCraft\texturecraft.exe"`.
  One project per window; opening/recent projects replace it, and unsaved changes prompt first.
- Control: `& "$env:ProgramFiles\TextureCraft\texturecraft.exe" --control 7878` on a fresh launch,
  then `auth` and methods from `docs/control-protocol.md`. `--empty` starts without the sample
  project.
<!-- os:end -->
<!-- os:linux -->
- Launch: the application menu, or `texturecraft` (binary `/usr/bin/texturecraft` for the deb and
  rpm; `flatpak run ai.storyteller.texturecraft` for a Flatpak). One project per window;
  opening/recent projects replace it, and unsaved changes prompt first.
- Control: `texturecraft --control 7878` on a fresh launch, then `auth` and methods from
  `docs/control-protocol.md`. `--empty` starts without the sample project.
<!-- os:end -->
- Headless one-shot:
  `texturecraft-cli new builtin:material_ball out.tcraft` → `texturecraft-cli bake out.tcraft
  --in-place --resolution 1024 --maps "ambientOcclusion,curvature"` → `texturecraft-cli export
  out.tcraft textures/ --preset "glTF PBR Metal Roughness" --format png` →
  `texturecraft-cli render out.tcraft preview.png --size 1024x1024`.
  A project baked without `-o` needs `--in-place`; a mesh input needs `-o out.tcraft`.
<!-- os:macos linux -->
- Script a session: `texturecraft-cli run project.tcraft layer.add.fill '{"color":"#336699","roughness":0.2}'
  -o result.tcraft`; a batch script is a step list or an object with `open`, `steps` and `save`.
  `--in-place` allows `-o`/`save` to replace the input file.
- Edit bake settings: `texturecraft-cli run out.tcraft bake.settings
  '{"ts":"all","patch":{"maps":{"ao":{"parameters":{"rays":{"rays":128}}}}}}'`; bake with overrides
  via `bake.run '{"ts":"all","maps":["ambientOcclusion","curvature"],"resolution":2048}'`.
  Curvature reads the mesh by default; pass `"curvatureMethod":"normalMap"` for the normal-map path.
- Import baked maps from another app: `texturecraft-cli run out.tcraft
  textureSet.meshMap.import '{"files":[{"path":"Body_ao.png"}]}'`, then check
  `assigned`/`unmatched`.
<!-- os:end -->
<!-- os:windows -->
- Script a session: `texturecraft-cli run project.tcraft layer.add.fill '{\"color\":\"#336699\",\"roughness\":0.2}'
  -o result.tcraft`; a batch script is a step list or an object with `open`, `steps` and `save`.
  `--in-place` allows `-o`/`save` to replace the input file. Windows PowerShell removes plain double
  quotes from an argument, so escape each one as `\"` or put the steps in a batch script file.
- Edit bake settings: `texturecraft-cli run out.tcraft bake.settings
  '{\"ts\":\"all\",\"patch\":{\"maps\":{\"ao\":{\"parameters\":{\"rays\":{\"rays\":128}}}}}}'`; bake with
  overrides via the command `bake.run` and the params
  `'{\"ts\":\"all\",\"maps\":[\"ambientOcclusion\",\"curvature\"],\"resolution\":2048}'`.
  Curvature reads the mesh by default; pass `\"curvatureMethod\":\"normalMap\"` for the normal-map path.
- Import baked maps from another app: `texturecraft-cli run out.tcraft
  textureSet.meshMap.import '{\"files\":[{\"path\":\"Body_ao.png\"}]}'`, then check
  `assigned`/`unmatched`.
<!-- os:end -->
- Watch a bake land (needs the app): auth, then `ui.bake.start {"ts":0}`; poll `ui.inspect`
  (`baking`, `bakeStatus`, `bakePreview`) and `viewport.screenshot` until `baking` is `null`; pin a
  map with `bake.preview {"show":"map:curvature"}`; stop with `ui.bake.cancel`.
- MCP: register plain `texturecraft-cli mcp` for the open window (turn on Edit › Settings › AI
  Agents › *Let AI agents use this window*, or the launcher's AI-MCP switch), or
  `texturecraft-cli mcp --headless --read-root <dir> --write-root <dir>` for a windowless session.
  `--when-closed launch|headless|error` decides what happens while the app is closed.
<!-- os:windows -->
- MCP client config: set `command` to the full path of `texturecraft-cli.exe` and `args` to
  `["mcp"]`, because nothing is on `PATH`. Add `--headless` and both root flags to `args` as needed.
  Double each backslash inside JSON.
<!-- os:end -->
<!-- os:linux -->
- MCP client config: set `command` to the CLI's absolute path (`/usr/bin/texturecraft-cli` for the
  deb and rpm) and `args` to `["mcp"]`. Add `--headless` and both root flags to `args` as needed. For
  a Flatpak install, set `command` to `flatpak` and `args` to
  `["run", "--command=texturecraft-cli", "ai.storyteller.texturecraft", "mcp"]`.
<!-- os:end -->
- Verify without screenshots: `session.inspect` / `session_inspect` return project, mesh, texture
  sets (including `resolution`, channels, `outOfDate`, `bakeEnabled`), layer stack with each
  generator's settings, tool, camera, display, history, memory and `bakePreview`; `bake.settings`
  returns effective settings per set; `bake.log` returns the last bake's rows **from the session that
  baked** — read it in a `batch` or on the control channel, since a fresh one-shot `run` starts empty;
  `debug.frames` reports frame timing after a scripted stroke.
- `TEXTURECRAFT_NO_PREFS=1` isolates a scripted run from the user's saved layout/settings (and the
  startup update check is skipped whenever `--control` is given). `TEXTURECRAFT_CONTROL_TOKEN`
  overrides the generated control token.
<!-- os:windows -->
- In PowerShell, set a variable for the session with `$env:TEXTURECRAFT_NO_PREFS = "1"`.
<!-- os:end -->
