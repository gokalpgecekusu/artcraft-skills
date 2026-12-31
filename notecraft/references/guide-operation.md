# notecraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

**Install.** The launcher catalog lists NoteCraft (community) with **no stable release block**, so
install from the GitHub release instead, or build from source with
Rust 1.95 or newer (the checkout pins 1.100.1) and edition 2024:
`cargo build --release -p notecraft` (`README.md` "Quick start"; `rust-toolchain.toml`,
`Cargo.toml`).

<!-- os:macos -->
The release file is `NoteCraft-<version>-macos-<arch>.dmg`. Once installed, launch with
`open -a "NoteCraft"`; the GUI binary is `/Applications/NoteCraft.app/Contents/MacOS/notecraft`.
<!-- os:end -->
<!-- os:linux -->
The Linux release files are `.deb`, `.rpm`, `.pkg.tar.zst`, `.flatpak`, `.AppImage` and a tarball,
for x86_64 and aarch64. They need glibc 2.35 or later (`README.md` "Downloads"). The deb and rpm put
`notecraft` and `notecraft-cli` in `/usr/bin`; the user installs them, with administrator rights.
Start the window from the applications menu or with `notecraft`. The files are not code-signed, so
check a download against `SHA256SUMS.txt`.
<!-- os:end -->
<!-- os:windows -->
The release file is `notecraft-<version>-windows-x64.msi` (x64 only). It installs for all users
into `C:\Program Files\NoteCraft\` and adds a Start Menu shortcut and, unless turned off (an
installer checkbox, or `DESKTOPSHORTCUT=0` for a silent install), a desktop shortcut to
`notecraft.exe` (`packaging/windows/notecraft.wxs`). Launch it from a shortcut, or run
`Start-Process "$env:ProgramFiles\NoteCraft\notecraft.exe"`.
<!-- os:end -->

Do not launch the GUI just to read data:
the CLI and MCP do that without a window. A first start opens a **first-use wizard** (logging
level, default page format, and whether to add the `welcome-to-notecraft` notebook). It is marked
seen only once every answer is saved, and a later update replaces the Welcome notebook only while
its tree still matches the manifest recorded when it was installed
(`crates/ui-egui/src/app.rs` `finish_first_use_wizard`; `apps/notecraft-setup/src/lib.rs`).

<!-- os:macos -->
**Get the CLI.** The macOS app carries it at
`/Applications/NoteCraft.app/Contents/MacOS/notecraft-cli`. Without the app, take the release asset
`NoteCraft-cli-<version>-macos-<arch>.zip`. `<arch>`
is `aarch64` on Apple silicon (`uname -m` prints `arm64`) and `x86_64` on Intel. The zip unpacks
into a folder of the same name that holds `notecraft-cli` (`packaging/OSX/package.sh`).

```sh
V=0.0.45
[ "$(uname -m)" = "arm64" ] && ARCH=aarch64 || ARCH=x86_64
A="NoteCraft-cli-$V-macos-$ARCH.zip"
REL="https://github.com/AlienTechSoftware/notecraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/notecraft-cli" && cd "$HOME/Downloads/notecraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(shasum -a 256 "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && unzip -oq "$A" -d "$V"
CLI=$(find "$PWD/$V" -name notecraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/notecraft-cli"   # fails if that name exists
export PATH="$HOME/.local/bin:$PATH"
```

`notecraft-cli --version` prints `notecraft-cli 0.0.45`.
<!-- os:end -->
<!-- os:linux -->
**Get the CLI.** Use the installed copy first. The deb and rpm put it at `/usr/bin/notecraft-cli`:

```sh
command -v notecraft-cli && notecraft-cli --version             # notecraft-cli 0.0.45
```

The Flatpak ships only the window, not the CLI
(`packaging/linux/flatpak/com.alientechsoftware.notecraft.bundle.yml`). The AppImage starts the
window, and runs the CLI when called through a link named `notecraft-cli`
(`packaging/linux/AppRun`):

```sh
# use the real AppImage path; it must be executable
mkdir -p "$HOME/.local/bin" && ln -s /path/to/notecraft.AppImage "$HOME/.local/bin/notecraft-cli"
```

With the Flatpak, or without an install, use the tarball, which holds both programs in `bin/`:

```sh
V=0.0.45; ARCH=$(uname -m)   # x86_64 or aarch64
A="notecraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/AlienTechSoftware/notecraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/notecraft-cli" && cd "$HOME/Downloads/notecraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name notecraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
mkdir -p "$HOME/.local/bin" && ln -s "$CLI" "$HOME/.local/bin/notecraft-cli"   # fails if that name exists
export PATH="$HOME/.local/bin:$PATH"
```

Settings and control key files live in `$XDG_CONFIG_HOME/notecraft/`, default `~/.config/notecraft/`.
The notebooks folder defaults to `NoteCraft` in the XDG documents folder (`XDG_DOCUMENTS_DIR` in
`user-dirs.dirs`), else `~/Documents/NoteCraft` (`crates/store/src/settings.lnx.rs`).
<!-- os:end -->
<!-- os:windows -->
**Get the CLI.** Use the installed copy first. The MSI puts `notecraft-cli.exe` beside the app and
does not add the folder to `PATH` (`packaging/windows/notecraft.wxs`):

```powershell
$cli = "$env:ProgramFiles\NoteCraft\notecraft-cli.exe"
& $cli --version                                  # notecraft-cli 0.0.45
```

Without installing, use the portable zip, which holds the app and the CLI
(`packaging/windows/package.ps1`):

```powershell
$v = '0.0.45'; $a = "notecraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/AlienTechSoftware/notecraft/releases/download/v$v"
$dir = "$HOME\Downloads\notecraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter notecraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

In the examples below, `& $cli` runs `notecraft-cli`. Settings and control key
files live in `%APPDATA%\NoteCraft\`. The notebooks folder defaults to
`%USERPROFILE%\Documents\NoteCraft`. If Windows blocks the window from creating it (Controlled
folder access), the window uses `%LOCALAPPDATA%\NoteCraft\Notebooks` (`apps/notecraft/src/main.rs`).
The headless CLI and MCP do not follow that fallback, so pass `--notebooks`
(`apps/notecraft-cli/src/main.rs` `run`).
<!-- os:end -->

**Command line — the main agent interface.**

<!-- os:macos linux -->
```sh
notecraft-cli commands                        # every command id, label and parameter
notecraft-cli --notebooks ~/Notes tree        # notebooks, sections and pages with their paths
notecraft-cli --notebooks ~/Notes run notebook.create name=Work format=html
notecraft-cli --notebooks ~/Notes run node.create parent=work kind=section title=Projects
notecraft-cli --notebooks ~/Notes run page.save path=work/projects/plan body=$'# Plan\n\nship it'
notecraft-cli --notebooks ~/Notes search "quarterly"
notecraft-cli --notebooks ~/Notes check work    # exit 1 if the folder rules are broken
```
<!-- os:end -->
<!-- os:windows -->
```powershell
$nb = "$HOME\Notes"
& $cli commands                        # every command id, label and parameter
& $cli --notebooks $nb tree            # notebooks, sections and pages with their paths
& $cli --notebooks $nb run notebook.create name=Work format=html
& $cli --notebooks $nb run node.create parent=work kind=section title=Projects
& $cli --notebooks $nb run page.save path=work/projects/plan "body=# Plan`n`nship it"
& $cli --notebooks $nb search "quarterly"
& $cli --notebooks $nb check work      # exit 1 if the folder rules are broken
```

In PowerShell, write newlines as `` `n `` inside a double-quoted argument. Windows PowerShell 5.1
strips `"` characters from arguments passed to an `.exe`, so write each one as `\"`, or save such
a body with the MCP `write_page` tool.
<!-- os:end -->

Parameters are `key=value` words; quote values containing spaces. `run` rejects an unknown id or
a missing required parameter. The notebooks folder defaults to `NOTECRAFT_NOTEBOOKS`, then
`Documents/NoteCraft`; `page.save` requires the body **in the page's own format** (HTML inside
`<body>`, or Markdown after the front matter), and accepts `expected_body` to refuse a save when
the page changed underneath you (`docs/commands.md`).

**Control channel (drive a running window).**

<!-- os:macos linux -->
```sh
notecraft --control 0            # prints nothing; read port+key from control-key.local-PORT
```
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process "$env:ProgramFiles\NoteCraft\notecraft.exe" -ArgumentList '--control','0'
Get-ChildItem "$env:APPDATA\NoteCraft\control-key.local-*"   # the file name ends in the port
```

The file holds the key. Load it into a variable and do not print it.
<!-- os:end -->

Then send one JSON object per line over TCP `127.0.0.1:PORT`:

```json
{"id":1,"key":"<64 hex>","method":"ui.inspect","params":{}}
{"id":2,"method":"engine.execute","params":{"command":"tree.read","params":{}}}
{"id":3,"method":"ui.screenshot","params":{"path":"screenshot.png"}}
```

The key file sits beside the settings file (`NOTECRAFT_SETTINGS` overrides that path) and goes
when the window closes; `NOTECRAFT_CONTROL_KEY` supplies it instead.
<!-- os:macos linux -->
The default settings file is `~/.config/notecraft/settings.toml` on macOS and Linux (under
`$XDG_CONFIG_HOME` if set).
<!-- os:end -->
<!-- os:windows -->
The default settings file is `%APPDATA%\NoteCraft\settings.toml`.
<!-- os:end -->
From a working folder that holds `Cargo.toml` or
`local/settings.toml`, the programs use `./local/settings.toml` (`crates/store/src/settings.rs`
`default_location`). Requests must arrive within
30 s, lines are capped at 1 MiB, and headless replies redact paths (`docs/control-protocol.md`).

**MCP.** Point the client at the CLI; nothing listens on the network:

<!-- os:macos linux -->
```json
{"mcpServers":{"notecraft":{"command":"notecraft-cli","args":["mcp"]}}}
```
<!-- os:end -->
<!-- os:linux -->
With the tarball or an AppImage link, give the full path of `notecraft-cli` as the command.
<!-- os:end -->
<!-- os:windows -->
```json
{"mcpServers":{"notecraft":{"command":"C:\\Program Files\\NoteCraft\\notecraft-cli.exe","args":["mcp"]}}}
```

With the portable zip, use the full path in `$cli`, with each `\` doubled in the JSON.
<!-- os:end -->

`mcp --connect PORT` attaches to a window and adds `inspect`, `close_dialog` and
`screenshot` (`docs/mcp.md`). The environment variable `NOTECRAFT_NOTEBOOKS` chooses the folder.
After the window drops an idle connection (30 s) or restarts, the next call opens a new
connection and reads the key file again; a reply lost after sending is reported and never
resent, because the request may have run (`crates/mcp/src/backend.rs`).

**Document model and core flows.** A new notebook is not empty: it gets section "New Section 1"
with page "Untitled page" (`empty=true` skips both). A page path is its folder path relative to
the notebooks folder (`work/projects/plan`). Editing flow: `tree.read` → `page.load` → change the
body → `page.save` → `tree.refresh`/`search.query` to verify. Export flow: `export.prepare`
(review, writes nothing) → `export.write folder=…` (writes a new folder, never overwrites) or
`export.cancel`; `export.write` needs the local CLI or window because automation refuses its host
path. Import flow: `import onenote`/`import joplin`/`import obsidian` with `--to`, `--format` and
`--dry-run`.

<!-- os:macos -->
**Keyboard shortcuts (macOS).**
<!-- os:end -->
<!-- os:linux -->
**Keyboard shortcuts (Linux).** Read `Cmd` as `Ctrl` and `Option` as `Alt`, and `Fn+Delete` as `Delete`.
<!-- os:end -->
<!-- os:windows -->
**Keyboard shortcuts (Windows).** Read `Cmd` as `Ctrl` and `Option` as `Alt`, and `Fn+Delete` as `Delete`.
<!-- os:end -->
`Cmd+N` new page, `Cmd+T` new section, `Cmd+G` switch notebook,
`Option+Cmd+]`/`[` demote/promote a subpage, `Option+Shift+D/T/F` insert date/time/both,
`Option+Cmd+1..6` headings, `F7`/`Shift+F7` spelling/thesaurus, `F3`/`Shift+F3` find,
`Cmd+K` insert or edit a link at the caret, `Option+Cmd+=/-/0` page zoom, `F11` full-page view,
`Cmd+Shift+=`/`Cmd+=` superscript/subscript in page text, `Fn+Delete` at the end of a text block
joins the next one,
`Ctrl+F1` fold the ribbon, `Option`/`F10` key tips, `Option+1..9` pick the first nine rack pens,
`Option+0` returns to typing (`docs/keyboard-shortcuts.md`; `crates/ui-egui/src/ribbon.rs`,
`crates/ui-egui/src/app.rs`).

**Read next when the job needs it.** `references/commands.md` — every command id and its required
parameters, for scripting `run`/`execute`; `references/automation-surface.md` — CLI verbs, MCP
tools and control methods, for wiring a client; `references/folder-format.md` — the disk tree,
metadata and box markup, before editing page files by hand.
