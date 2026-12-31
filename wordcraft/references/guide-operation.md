# wordcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
Launch (macOS):
- App: `open -a WordCraft` or `open -a WordCraft --args <file.docx>`. Binary inside the bundle: `WordCraft.app/Contents/MacOS/WordCraft`. Bundle id `ai.storyteller.wordcraft`.
<!-- os:end -->
<!-- os:linux -->
Launch (Linux):
- App: `wordcraft` or `wordcraft <file.docx>` (`/usr/bin/wordcraft` from the `.deb` or `.rpm`, `bin/wordcraft` in the tarball). The AppImage starts the same app, and so does `flatpak run ai.storyteller.wordcraft`.
<!-- os:end -->
<!-- os:windows -->
Launch (Windows PowerShell):
- App: `Start-Process wordcraft` for an installed copy (the MSI registers `wordcraft.exe` under App Paths, `packaging/windows/wordcraft.wxs`). To open a file: `Start-Process wordcraft -ArgumentList '"C:\path to\file.docx"'`. The binary is `$env:LOCALAPPDATA\Programs\ArtCraft\WordCraft\wordcraft.exe` (installed for one account) or `$env:ProgramFiles\ArtCraft\WordCraft\wordcraft.exe` (for everyone). Start a portable copy by the full path of its `wordcraft.exe`.
<!-- os:end -->
- App flags: `wordcraft [--sample] [--control PORT] [--control-token TOKEN | --control-token-file PATH] [FILE…]`; `--version`, `-h|--help` (`apps/wordcraft/src/main.rs` usage). A bad `--control` port (0, non-numeric, out of range) or a missing option value exits with status 2.
- Environment variables that matter to agents: `WORDCRAFT_CONTROL_PORT`, `WORDCRAFT_CONTROL_TOKEN`, `WORDCRAFT_CONTROL_TOKEN_FILE`, `WORDCRAFT_PROFILE_DIR` (isolated profile incl. recovery/keys), `WORDCRAFT_NO_PREFS`, `WORDCRAFT_REGION=en-US`, `WORDCRAFT_LANGUAGE`, `RUST_LOG`. `WORDCRAFT_PASSWORD` is read by `wordcraft-cli` only, not by the app.

### Getting the CLI

<!-- os:macos -->
The macOS app bundle ships the CLI: `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli` (`packaging/macos/package.sh` copies and signs it). The ArtCraft Launcher does **not** put it on `PATH`, so find it in this order:

1. **In the bundle** — `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version`. Use this exact path, or add `Contents/MacOS` to `PATH` for the shell that scripts it. This is the copy that matches the app.
2. **On `PATH`** — `command -v wordcraft-cli`. A different version means the CLI and app have drifted: re-check the command set with `wordcraft-cli commands --json` before trusting ids.
3. **Install the release asset** — user-local, no `sudo`:

```sh
APP_VER=0.22.0
REL="https://github.com/storytold/wordcraft/releases/download/v$APP_VER"
ASSET="wordcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/wordcraft-cli" && cd "$HOME/Downloads/wordcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "wordcraft-cli-$APP_VER-macos-universal/wordcraft-cli" "$HOME/.local/bin/wordcraft-cli"
"$HOME/.local/bin/wordcraft-cli" --version
```

`~/.local/bin` must be on `PATH`. Never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `wordcraft-cli` of another version without telling the user. Releases also ship `aarch64` and `x86_64` CLI zips; the `universal` one above runs on both.
<!-- os:end -->
<!-- os:linux -->
**Linux.** The `.deb` and `.rpm` packages and the tarball ship `wordcraft-cli` beside the app (`packaging/linux/package.sh`). Releases name the CPU `x86_64` or `aarch64`. Find the CLI in this order:

1. **Installed package**: `command -v wordcraft-cli` (`/usr/bin/wordcraft-cli`).
2. **Flatpak**: `flatpak run --command=wordcraft-cli ai.storyteller.wordcraft --version` (`packaging/linux/flatpak-bundle.sh`). The Flatpak's file access to your home covers your Documents and Pictures folders (`packaging/linux/flatpak/`).
3. **AppImage**: it holds `wordcraft-cli` but starts only the app. Use the tarball for the CLI.
4. **Release tarball**, user-local, no `sudo`:

```sh
V=0.22.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="wordcraft-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/wordcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/wordcraft-cli" && cd "$HOME/Downloads/wordcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name wordcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
```

The recipes below write `wordcraft-cli`. From the tarball, run `export PATH="$(dirname "$CLI"):$PATH"` first. Never replace an existing `wordcraft-cli` of another version without telling the user.
<!-- os:end -->
<!-- os:windows -->
**Windows.** The official MSI and the `-portable.zip` both contain `wordcraft-cli.exe` beside the app (`packaging/windows/wordcraft.wxs`, `packaging/windows/package.ps1`). Releases ship x64 and arm64 builds. The MSI does not add the CLI to `PATH`, so look for an installed copy first:

- Installed for one account (the default): `$env:LOCALAPPDATA\Programs\ArtCraft\WordCraft\wordcraft-cli.exe`
- Installed for everyone: `$env:ProgramFiles\ArtCraft\WordCraft\wordcraft-cli.exe`

If neither exists, use the x64 portable zip (Windows PowerShell 5.1, no administrator rights):

```powershell
$v = '0.22.0'; $a = "wordcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/wordcraft/releases/download/v$v"
$dir = "$HOME\Downloads\wordcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter wordcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

The recipes below write `wordcraft-cli`. On Windows, set `$cli` to the path you found and call `& $cli`, or run `Set-Alias wordcraft-cli $cli` once so the recipes work as written. Windows PowerShell 5.1 drops the double quotes inside inline JSON passed to an `.exe`. Put commands in a `run --script job.json` file instead of `--cmd 'id={json}'`. Save that file as UTF-8 without a BOM: `[IO.File]::WriteAllText` writes none. `-Encoding utf8` in 5.1 adds one, and the reader rejects it.
<!-- os:end -->

Building from source (`cargo install --path apps/wordcraft-cli --locked`) is a developer path only.

Document and window model: **several documents at once, each in a native window**, and a document can have several windows (`crates/ui-egui/src/windows.rs`). `file.new` opens a document in a new window; `view.newWindow` adds a window on the same document; `view.switchWindows {id?|window?}` lists documents and switches either; `file.closeDocument {id, force?}` closes a document (all its windows). Automation targets a document with `doc` (engine commands name it `id`), and a window with the key `ui.inspect` → `windows`. Recovery is per document.

Core commands (exact ids, from `crates/engine/src/cmd/file.rs`, `crates/engine/src/cmd/defaults.rs`, `crates/engine/src/cmd/tools/specs.rs`, `crates/engine/src/cmd/user_templates.rs`, `crates/engine/src/cmd/view.rs`, `crates/engine/src/cmd/font.rs`, `crates/engine/src/cmd/objects/specs.rs`): `file.new {"template": "blank|sample|letter|resume|report"}` (an unrecognised name silently yields a blank document), `file.open {"path", "data"?, "password"?}`, `file.save {"path"?, "password"?, "markup"?, "format"?, "strict"?, "copy"?, "ifUnchanged"?, "metricFontNotices"?}`, `file.saveAs`, `file.encrypt {"password": string | null}`, `file.rename {"name"}`, `file.exportPdf {"path", "markup"?, "strict"?}`, `file.exportPng {"path", "page"?, "scale"?, "strict"?}`, `file.strictReport {"markup"?, "page"?}`, `file.printPdf`, `object.saveEmbedded {"path"?}`, `select.objects {"index"?}`, `edit.replaceAll {"text", "with"}`, `mailings.finish {"path"?}`, `file.close {"save"?, "force"?}` / `file.closeDocument {id, force?}`, `file.setAuthor {"name"}`, `file.properties`, `file.info`, `document.inspect`, `document.text`, `font.missing {}`, `review.trackChanges {"value": true}`, `review.restrict {"mode"?|"stop": true}`, `references.updateFields`, `file.listTemplates {"dir"?}`, `file.newFromTemplate`, `file.saveTemplate`, `format.setDefault {"props": CharProps, "scope"?}`, `para.setDefault`, `layout.setDefault {"scope"?}`, `styles.setDefault {"style", "scope"?}`, `design.setDefault`, `defaults.reset {}`, `view.textSmoothing {"value": "system|grayscale|subpixel"}`, `mailings.first|last|goToRecord|printDocuments`, `view.switchWindows`, `view.stylesPaneDock`, `view.paperColor`.

Positions in command params and `document.inspect` are `{"story": "body" | {"part": n}, "path": [block, row, cell, block, …], "off": byteOffset}` (`docs/control-protocol.md`).

CLI recipes:
```
wordcraft-cli convert report.docx report.pdf        # docx, doc [read], pdf, odt, rtf, html, md, tex, txt, json, png, xml
wordcraft-cli convert report.docx report.pdf --strict   # exit 1 and no file if a character or picture would be lost
wordcraft-cli render report.docx out.png --page 2 --scale 2 --strict
wordcraft-cli convert report.docx out.xml --format wordml2003   # or flatopc (the default Word XML Document)
wordcraft-cli convert report.odt report.docx        # ODT is read and written; .ott/.fodt are save targets too
wordcraft-cli text report.docx                      # body as plain text, list labels kept
wordcraft-cli text report.docx --include-stories    # also headers, footers, their text boxes, and comments
wordcraft-cli info report.docx                      # pages, words, paragraphs, properties (JSON)
wordcraft-cli inspect report.docx                   # structure as JSON
wordcraft-cli validate report.docx --json           # structural .docx check: exit 0 PASS, 1 FAIL/INCOMPLETE/unreadable
wordcraft-cli run --script job.json                 # commands + saves from a JSON file (- = stdin)
wordcraft-cli run --file in.docx --cmd 'file.strictReport={}' --print   # report, writes nothing
wordcraft-cli convert locked.docx out.pdf --password '…'      # or --password-file / WORDCRAFT_PASSWORD; writes a plain copy
wordcraft-cli commands --json                       # every command id, label, params, shortcut
wordcraft-cli mcp --headless --automation-read-root project --automation-write-root project/out
wordcraft-cli zotero refresh paper.docx --save paper.docx
```

<!-- os:macos linux -->
Commands given on the command line:
```sh
wordcraft-cli run --template sample --cmd 'select.text={"text":"Membership"}' \
  --cmd format.bold --save out.docx                 # prints "wrote out.docx" on stdout
```
<!-- os:end -->
<!-- os:windows -->
Commands with parameters, through a job file (PowerShell):
```powershell
$job = @'
{"template": "sample",
 "commands": [{"command": "select.text", "params": {"text": "Membership"}}, "format.bold"],
 "save": ["out.docx"]}
'@
[IO.File]::WriteAllText("$PWD\job.json", $job)
& $cli run --script job.json                        # prints "wrote ...out.docx" on stdout
```
<!-- os:end -->

Exit status: 0 on success; **1** when a command fails, including a strict refusal and a `validate` verdict other than PASS; **2** for a usage error. There is no exit 3. An unknown `--template`, an empty `--cmd` id or non-object `--cmd` params is a usage error. A failing command in `run` writes nothing; `wrote <path>` goes to **stdout** only after a successful save. Through `run`, MCP or the control channel a strict refusal is an ordinary command error (`strict: …`).

Personal templates headlessly (no `file.new` template name exists for these; `listTemplates` demands a full path):
<!-- os:macos linux -->
```sh
T="$PWD/templates"
wordcraft-cli run --cmd "file.listTemplates={\"dir\":\"$T\"}" --print   # discovery
wordcraft-cli run --cmd "file.newFromTemplate={\"path\":\"$T/Contract.dotx\"}" \
  --cmd 'select.text={"text":"[Client]"}' --cmd 'text.insert={"text":"Acme Ltd"}' --save out.docx
```
<!-- os:end -->
<!-- os:windows -->
```powershell
$T = "$PWD\templates"
$job = @{ commands = @(@{ command = 'file.listTemplates'; params = @{ dir = $T } }) } | ConvertTo-Json -Depth 5
[IO.File]::WriteAllText("$PWD\list.json", $job)
& $cli run --script list.json --print               # discovery
$job = @{
  commands = @(
    @{ command = 'file.newFromTemplate'; params = @{ path = "$T\Contract.dotx" } },
    @{ command = 'select.text'; params = @{ text = '[Client]' } },
    @{ command = 'text.insert'; params = @{ text = 'Acme Ltd' } })
  save = @('out.docx')
} | ConvertTo-Json -Depth 5
[IO.File]::WriteAllText("$PWD\new.json", $job)
& $cli run --script new.json
```
<!-- os:end -->
`file.newFromTemplate` leaves the document untitled and dirty; save it outside the templates folder. Pass `replaceBlank: true` only when an untouched blank document is active.

MCP, headless (agent's world is the two roots):
<!-- os:macos linux -->
```sh
wordcraft-cli mcp --headless \
  --automation-read-root "$PWD/project" --automation-write-root "$PWD/project/out"
```
<!-- os:end -->
<!-- os:windows -->
```powershell
& $cli mcp --headless --automation-read-root "$PWD\project" --automation-write-root "$PWD\project\out"
```
<!-- os:end -->
To work in the open window, the person first turns on File › Options › Agents › Let AI agents use this window. Then pass the agent folder as both roots:
<!-- os:macos linux -->
```sh
A="$HOME/Documents/ArtCraft/Agents/WordCraft"
wordcraft-cli mcp --automation-read-root "$A" --automation-write-root "$A"
```
<!-- os:end -->
<!-- os:windows -->
```powershell
$A = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'ArtCraft\Agents\WordCraft'
& $cli mcp --automation-read-root $A --automation-write-root $A
```
In an MCP client configuration, give the full path of `wordcraft-cli.exe` as the command.
<!-- os:end -->
The `agent_folders` tool reports the folders. Use `--when-closed launch|headless|error` to override the closed-app choice.

Driving the running app (control channel):
<!-- os:macos -->
```sh
open -a WordCraft --args --control 7981
# The app writes control-key.local-7981 (mode 0600) beside its settings. Give a client the path,
# never a copy of the value: WORDCRAFT_CONTROL_TOKEN_FILE="$HOME/Library/Application Support/WordCraft/control-key.local-7981".
# Prefer plain `wordcraft-cli mcp` (the agent link) or that env var; the raw channel below is the
# last resort, and a key read for it belongs in no log, commit or message:
cat "$HOME/Library/Application Support/WordCraft/control-key.local-7981"
# then one JSON object per line to 127.0.0.1:7981, authenticating once per connection:
```
<!-- os:end -->
<!-- os:linux -->
```sh
wordcraft --control 7981 &
# The app writes control-key.local-7981 (mode 0600) beside its settings. Give a client the path,
# never a copy of the value:
export WORDCRAFT_CONTROL_TOKEN_FILE="${XDG_CONFIG_HOME:-$HOME/.config}/wordcraft/control-key.local-7981"
# A Flatpak window names the file control-key.<instance-id> and keeps it in its own folders.
# Prefer plain `wordcraft-cli mcp` (the agent link) or that variable; the raw channel below is the
# last resort. A key read for it belongs in no output, log, commit or message.
# Run this in bash once the window is up. It does not print the key:
T=$(cat "$WORDCRAFT_CONTROL_TOKEN_FILE")
exec 3<>/dev/tcp/127.0.0.1/7981
printf '{"id":1,"method":"auth","params":{"token":"%s"}}\n' "$T" >&3; read -r reply <&3; echo "$reply"
printf '%s\n' '{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}' >&3; read -r reply <&3; echo "$reply"
exec 3>&-
```
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process wordcraft -ArgumentList '--control','7981'
# The app writes control-key.local-7981 beside its settings, in %APPDATA%\WordCraft. Give a client the path,
# never a copy of the value:
$env:WORDCRAFT_CONTROL_TOKEN_FILE = "$env:APPDATA\WordCraft\control-key.local-7981"
# Prefer plain `wordcraft-cli mcp` (the agent link) or that variable; the raw channel below is the
# last resort. A key read for it belongs in no output, log, commit or message. Run it once the window is up:
$tcp = [Net.Sockets.TcpClient]::new('127.0.0.1', 7981)
$writer = [IO.StreamWriter]::new($tcp.GetStream()); $writer.NewLine = "`n"; $writer.AutoFlush = $true
$reader = [IO.StreamReader]::new($tcp.GetStream())
$token = [IO.File]::ReadAllText($env:WORDCRAFT_CONTROL_TOKEN_FILE).Trim()   # never print it
$writer.WriteLine((@{ id = 1; method = 'auth'; params = @{ token = $token } } | ConvertTo-Json -Compress)); $reader.ReadLine()
$writer.WriteLine('{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}'); $reader.ReadLine()
$tcp.Close()
```
<!-- os:end -->
The wire format is one JSON object per line to `127.0.0.1:7981`, authenticating once per connection:
```
{"id":1,"method":"auth","params":{"token":"<token>"}}
{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}
{"id":3,"method":"engine.execute","params":{"command":"document.inspect","doc":1}}
{"id":4,"method":"ui.accessTree"}
{"id":5,"method":"ui.click","params":{"label":"Bold"}}
{"id":6,"method":"ui.screenshot","params":{"path":"shot.png"}}
{"id":7,"method":"ui.quit","params":{"force":true}}
```
A first line that is not `auth`, or a wrong token, gets `authentication required` and the connection closes; a second `auth` gets `already authenticated`; a line over 1 MiB closes the connection. `ui.screenshot` captures the root viewport; select a secondary window first (`view.switchWindows {"window": <key>}`). `file.close {save: true}` writes then closes, and `file.close`/`file.closeDocument` refuse unsaved changes unless `force: true`. `ui.quit` has the same unsaved-work guard as `app.quit`. Input methods (`ui.click`, `ui.move`, `ui.drag`, `ui.key`, `ui.type`, `ui.ime`, `ui.capsLock`, `ui.drop`, `ui.focus`) defer their successful reply, and `ui.clickText` replies *before* the click is processed — check the resulting document/widget state before a dependent step rather than replaying an edit that merely looks late.

Reading the app's own diagnostics: `<settings>/logs/wordcraft.log` (rotated, 16 MiB cap; `WORDCRAFT_NO_PREFS` logs to stderr only). Unreadable `.docx` parts, pictures/fonts a PDF export left out, and recovered panics land there.
<!-- os:macos -->
The macOS settings folder is `~/Library/Application Support/WordCraft`.
<!-- os:end -->
<!-- os:linux -->
The Linux settings folder is `~/.config/wordcraft`, or `$XDG_CONFIG_HOME/wordcraft` (`crates/control-key/src/lib.rs`).
<!-- os:end -->
<!-- os:windows -->
The Windows settings folder is `%APPDATA%\WordCraft`.
<!-- os:end -->
