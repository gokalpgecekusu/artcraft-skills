# materialcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
- **Launch on macOS**: `open -a "MaterialCraft"` (GUI only — never from an agent that cannot see the
  screen). The binary accepts `[package.sbs] [--control <port>] [--empty]`; `--version` and
  `--help` print and exit (`apps/materialcraft/src/main.rs`). A Nightly build refuses `--control`.
<!-- os:end -->
<!-- os:linux -->
- **Launch on Linux**: open MaterialCraft from the applications menu, or run `materialcraft` (deb
  and rpm; the tarball has it in `bin/`). GUI only, never from an agent that cannot see the screen.
  The binary accepts `[package.sbs] [--control <port>] [--empty]`; `--version` and `--help` print and
  exit (`apps/materialcraft/src/main.rs`). A Nightly build refuses `--control`.
<!-- os:end -->
<!-- os:windows -->
- **Launch on Windows**: use the Start Menu shortcut, or `Start-Process "$env:ProgramFiles\MaterialCraft\materialcraft.exe"`
  (GUI only, never from an agent that cannot see the screen). The binary accepts
  `[package.sbs] [--control <port>] [--empty]`; `--version` and `--help` print and exit. It is a
  windowed program, so pipe it (`... --version | Out-String`) to see the output
  (`apps/materialcraft/src/main.rs`). A Nightly build refuses `--control`.
<!-- os:end -->
- **One-shot headless build**: `materialcraft-cli new atomics out.sbs --size 2048` →
  `cook out.sbs` → `export out.sbs maps --format png --depth 8 --size 2048` →
  `render out.sbs preview.png --size 1024x1024 --scene rounded_cube --hq`.
- **Save a container deliberately**: `file.save {"path":"out.sbs"}` writes SBS + adjacent
  `resources/`; `file.save {"path":"out.mcraft"}` writes the self-contained ZIP. A new package has
  no path, so `file.save` without `path` errors. Prefer `.mcraft` to hand one file to another
  machine or app; prefer `.sbs` when resources should stay browsable/diffable.
- **Publish and consume a portable material**: `publish out.sbs out.mcmat --graph <graph path or
  index>`; inspect with `info out.mcmat`; cook a variation at your size with `cook out.mcmat --size
  1024 --set wear=0.4`; bake labeled maps or MaterialX with `export out.mcmat build --profile
  materialx --size 2048`. The graph must have connected outputs and no missing nodes, and its
  dependencies must be reachable, or publication refuses it.
<!-- os:macos linux -->
- **Script a package and set inputs**: `materialcraft-cli run out.sbs graph.exposed.set
  '{"id":"roughness","value":0.4}' -o out.sbs` (for a package that exposes `roughness`), or a batch:
  `materialcraft-cli batch steps.json` with `[{"id","params"}]` or `{"open": <input>, "steps": [...],
  "save": <out.sbs>}`. `cook out.sbs --set roughness=0.4 --set tint="#aa7744"` and
  `--input slope=slope.png` set exposed and image inputs without opening a graph (`--set` values are
  JSON, else strings). Per-output colour spaces are only through `file.export`'s `colorSpaces` (CLI
  `run` or MCP), not a CLI flag.
<!-- os:end -->
<!-- os:windows -->
- **Script a package and set inputs**. Windows PowerShell 5.1 strips `"` from inline JSON passed
  to an `.exe`, so escape each quote as `\"`, or use `batch` with a JSON file. MCP and the control
  channel take JSON unchanged.

```powershell
& $cli run out.sbs graph.exposed.set '{\"id\":\"roughness\",\"value\":0.4}' -o out.sbs   # package must expose roughness
[IO.File]::WriteAllText("$PWD\steps.json", '[{"id":"graph.exposed.set","params":{"id":"roughness","value":0.4}}]')
& $cli batch steps.json
```

  The batch file must be UTF-8 without a BOM; `WriteAllText` writes that. It holds
  `[{"id","params"}]` or `{"open": <input>, "steps": [...], "save": <out.sbs>}`.
  `cook out.sbs --set roughness=0.4 --set tint="#aa7744"` and `--input slope=slope.png` set exposed
  and image inputs without opening a graph (`--set` values are JSON, else strings). Per-output colour
  spaces are only through `file.export`'s `colorSpaces` (CLI `run` or MCP), not a CLI flag.
<!-- os:end -->
- **Discover before scripting**: `nodes --category "Atomic nodes"`, `commands --filter material`,
  `library.tree {canvas?}`, `library.functions {filter?}`, then `run` the id you found.
  `graph.node.info` describes a node and `graph.node.parameterInfo` reports a parameter's type,
  value, driver and warnings without editing. Parameters are typed — numbers, `[x,y]`,
  `"#rrggbb"`, enum index, curves `[[x,y],…]`, gradients `[[pos,color],…]`, typed function values.
- **Use the bundled library**: `library.tree` lists native nodes, graph items, SBS function graphs
  and SBS material/material-filter graphs with their canvas; `library.add {"entry": "<id>"}` inserts
  the entry (SBS graphs arrive as graph instances), and `library.function.add` inserts a function
  into a Function or processor canvas. Bundled PBR materials cook as-is; `library.reload` rereads
  the folder after adding packages.
- **Work with several packages**: open both (`file.open`), then `package.activate {"document": <id>}`;
  `session.inspect` lists documents. Link a graph with `graph.instance.add {"document": <source id>,
  "graph": "<name>"}` — save the source first. The Explorer tree takes `folder.create {"parent": "",
  "name": "Materials"}`, `explorer.copy {"graph": 0}`, `explorer.paste {"folder": "Materials"}` and
  `folder.rename {"folder": "Materials", "name": "Surfaces"}`.
<!-- os:macos linux -->
- **Drive the live app or an agent**: launch `materialcraft --control <port>`, authenticate first with
  a 64-hex token from `MATERIALCRAFT_CONTROL_TOKEN` or the token file (or the challenge handshake),
  then `command.run`/`session.inspect`/`view.screenshot`; set `MATERIALCRAFT_NO_PREFS=1` for scripted
  runs so the user's layout is untouched. For MCP, turn on *Preferences ▸ AI Agents ▸ Let AI agents
  use this window* and register `materialcraft-cli mcp` with no arguments — the CLI finds the window
  and `agent_folders` names the folders it may use; `mcp --headless --read-root . --write-root .` is
  the no-window alternative. Then `library_list` → `graph_new` → `node_add`/`node_connect`/
  `node_param` → `view_render` → `outputs_export` → `material_export` → `package_save`.
<!-- os:end -->
<!-- os:linux -->
  The window publishes `agent-connection.json` in `$XDG_DATA_HOME/materialcraft/`, default
  `~/.local/share/materialcraft/`.
<!-- os:end -->
<!-- os:windows -->
- **Drive the live app or an agent**: run
  `Start-Process "$env:ProgramFiles\MaterialCraft\materialcraft.exe" -ArgumentList '--control','<port>'`, authenticate
  first with a 64-hex token from `MATERIALCRAFT_CONTROL_TOKEN` or the token file (or the challenge
  handshake), then `command.run`/`session.inspect`/`view.screenshot`. Set
  `$env:MATERIALCRAFT_NO_PREFS = '1'` before the launch for scripted runs so the user's layout is
  untouched. For MCP, turn on *Preferences ▸ AI Agents ▸ Let AI agents use this window* and register
  `materialcraft-cli mcp` with no arguments, using the full path:
  `"command":"C:\\Program Files\\MaterialCraft\\materialcraft-cli.exe","args":["mcp"]`. The CLI finds
  the window through `%APPDATA%\MaterialCraft\data\agent-connection.json`, and `agent_folders` names
  the folders it may use. `mcp --headless --read-root . --write-root .` is the no-window
  alternative. Then `library_list` → `graph_new` → `node_add`/`node_connect`/
  `node_param` → `view_render` → `outputs_export` → `material_export` → `package_save`.
<!-- os:end -->

<!-- os:macos -->
### Getting the CLI (the app bundle ships it)

The launcher installs `MaterialCraft.app`, whose bundle **contains**
`materialcraft-cli` at `Contents/MacOS/materialcraft-cli`, so a launcher install needs no separate
download. It is not on `PATH`. Find it in this order:

1. **On `PATH`** — `command -v materialcraft-cli`. If it answers, `--version` must report 0.5.0; a
   different version means the CLI and the app have drifted.
2. **Inside the bundle** — copy it out (user-local, no `sudo`):

```sh
BUNDLE="/Applications/MaterialCraft.app/Contents/MacOS/materialcraft-cli"
mkdir -p "$HOME/.local/bin"
install -m 0755 "$BUNDLE" "$HOME/.local/bin/materialcraft-cli"
"$HOME/.local/bin/materialcraft-cli" --version
```

3. **From the release** (if the bundle copy is missing) — the asset for the pinned version is
   `materialcraft-cli-0.5.0-macos-universal.zip`:

```sh
APP_VER=0.5.0
REL="https://github.com/storytold/materialcraft/releases/download/v$APP_VER"
ASSET="materialcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/materialcraft-cli" && cd "$HOME/Downloads/materialcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "materialcraft-cli-$APP_VER-macos-universal/materialcraft-cli" "$HOME/.local/bin/materialcraft-cli"
"$HOME/.local/bin/materialcraft-cli" --version
```

`~/.local/bin` must be on `PATH`: `export PATH="$HOME/.local/bin:$PATH"`. Never `sudo` into
`/usr/local`, never unzip into `/Applications`, and never replace an existing `materialcraft-cli` of
a different version without telling the user. macOS is the tested path; on Linux/Windows
the CLI ships inside the app package.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI (the Linux packages ship it)

Find it, in this order:

1. **Installed copy**: the deb and rpm put it at `/usr/bin/materialcraft-cli`.

```sh
command -v materialcraft-cli && materialcraft-cli --version    # materialcraft-cli 0.5.0 (...)
```

   A different version means the CLI and the app have drifted.
2. **Flatpak**: `flatpak run --command=materialcraft-cli ai.storyteller.materialcraft --version`
   (`packaging/linux/flatpak-bundle.sh`). The sandbox limits which files it sees.
3. **Tarball from the release**, user-local, no `sudo`. Use it for the AppImage too, because the
   AppImage starts the window:

```sh
V=0.5.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="materialcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/materialcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/materialcraft-cli" && cd "$HOME/Downloads/materialcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name materialcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/materialcraft-cli"   # fails if that name exists
export PATH="$HOME/.local/bin:$PATH"
```

Settings and `agent-connection.json` live in `$XDG_DATA_HOME/materialcraft/`, default
`~/.local/share/materialcraft/`. Autosaves go under `~/Documents/MaterialCraft/`
(`crates/automation/src/agents.rs`, `crates/ui-egui/src/user_directory.rs`). Never `sudo` into
`/usr/local`, and never replace an existing `materialcraft-cli` of a different version without
telling the user. The programs need glibc 2.35 or later.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI (the MSI and the portable zip ship it)

The MSI installs for all users into `C:\Program Files\MaterialCraft\`, with `materialcraft-cli.exe`
beside `materialcraft.exe` (`packaging/windows/materialcraft.wxs`). It does not add the folder to
`PATH`. Find the CLI in this order:

1. **Installed copy**:

```powershell
$cli = "$env:ProgramFiles\MaterialCraft\materialcraft-cli.exe"
& $cli --version                                  # materialcraft-cli 0.5.0 (...)
```

2. **On `PATH`**: `Get-Command materialcraft-cli -ErrorAction SilentlyContinue`. If it answers, set
   `$cli = 'materialcraft-cli'`; `& $cli --version` must report 0.5.0. A different version means the
   CLI and the app have drifted.
3. **Portable zip from the release**, which needs no administrator rights:

```powershell
$v = '0.5.0'; $a = "materialcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/materialcraft/releases/download/v$v"
$dir = "$HOME\Downloads\materialcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter materialcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

Settings and `agent-connection.json` live in `%APPDATA%\MaterialCraft\data\`. Autosaves go under
`%USERPROFILE%\Documents\MaterialCraft\` (`crates/automation/src/agents.rs`,
`crates/ui-egui/src/user_directory.rs`). Never replace an existing `materialcraft-cli` of a
different version without telling the user.
<!-- os:end -->
