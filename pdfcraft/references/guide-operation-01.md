# pdfcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
### Launch (macOS)
- App: `PdfCraft.app` as installed by the ArtCraft Launcher (bundle id `ai.storyteller.pdfcraft`, minimum macOS 11.0). The binary is `Contents/MacOS/PdfCraft` inside the bundle.
- `open -a PdfCraft` or `open -a PdfCraft FILE.pdf`; pass flags with `open -a PdfCraft --args --control 4777 --control-token-file ~/.pdfcraft-control-token`.
- The bundle's `Contents/MacOS/PdfCraft --version` prints `pdfcraft 0.23.2` and `-h`/`--help` prints usage, both without opening a window.
- Logs: `logs/pdfcraft.log` under the user's Application Support/PdfCraft folder.
<!-- os:end -->
<!-- os:windows -->
### Launch (Windows)
- App: `pdfcraft.exe` in `%LOCALAPPDATA%\Programs\ArtCraft\PdfCraft` (MSI for the current user, the default), in `%ProgramFiles%\ArtCraft\PdfCraft` (MSI for everyone), or where you unpacked the portable zip.
- `& "$env:LOCALAPPDATA\Programs\ArtCraft\PdfCraft\pdfcraft.exe" FILE.pdf`; pass flags the same way, for example `--control 4777 --control-token-file "$HOME\.pdfcraft-control-token"`.
- `pdfcraft.exe` is a windowed program. Read the version from `ProductVersion`, not from `--version` output.
- Installed copy: settings in `%APPDATA%\PdfCraft\config.toml`, logs in `%APPDATA%\PdfCraft\data\logs\pdfcraft.log`, crash recovery in `%LOCALAPPDATA%\PdfCraft\Recovery`.
- Portable copy: `portable.txt` keeps settings, logs, crash recovery and new digital IDs in `PdfCraftData` beside `pdfcraft.exe`.
<!-- os:end -->
<!-- os:linux -->
### Launch (Linux)
- `pdfcraft` or `pdfcraft FILE.pdf` after a `.deb` or `.rpm` install. A tarball copy starts as `bin/pdfcraft`, a Flatpak as `flatpak run ai.storyteller.pdfcraft`, and an AppImage by running the file.
- `pdfcraft --version` prints `pdfcraft 0.23.2` and `-h`/`--help` prints usage, both without opening a window.
- Preferences: `$XDG_CONFIG_HOME/pdfcraft/`, else `~/.config/pdfcraft/`.
- Logs and crash recovery: `$XDG_DATA_HOME/pdfcraft/`, else `~/.local/share/pdfcraft/`. The log is `logs/pdfcraft.log`.
<!-- os:end -->

- Launch parsing: explicit flags are `--version`, `-h`/`--help`, `--control <PORT>`, `--control-token <TOKEN>`, `--control-token-file <FILE>`, `--create-images [images…]`, `--combine files…`, `--two-paged`, `--new-window`; **every other `--key value` is a view/preference key** handed to `set_option` (**62** keys). An unknown key is refused by `set_option` and logged; the app still opens.
- View keys: `--page N`, `--zoom 150`, `--layout single|continuous|two-up|two-page`, `--page-gaps on|off`, `--cover on|off`, `--rotate 0|90|180|270`, `--select <ranges>`, `--find <text>`, `--comment PAGE:INDEX`, `--layer "Name=on|off"`, `--grid-zoom 50..300`, `--thumbnail-zoom 50..150`, `--organize on|off`, `--fields on|off`, `--always-default-view on|off`, `--rulers on|off`.
- Panels/mode/tools: `--panel comments|bookmarks|pages|fields|layers|attachments|signatures|accessibility|tags|search|compare|none`, `--mode all|read|edit|convert|sign`, `--tool <catalogue id>`, `--quick <quick tool>`, `--tools full|expanded|collapsed`, `--tools-side left|right`, `--palette <query>`, `--dialog properties|security|fonts|custom|…|none`.
- Preferences: `--theme light|dark|system`, `--language auto|<code>`, `--author <name>`, `--date-format …`, `--ui-scale auto|50..300`, `--recent-files 0..50`, and more; keys are taken verbatim.
- One window, several documents as tabs; split view adds a second pane (`view.split`), and panels can be floated, tab-stacked or split. On Windows and Linux/BSD a launch that only names files hands them to the running instance; `--new-window` starts an independent window.

<!-- os:macos -->
### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `PdfCraft.app`; it does not put `pdfcraft-cli` on your `PATH`. It ships **no** CLI binary inside the bundle — the bundle holds only `PdfCraft` — so a launcher-only install has no `pdfcraft-cli` at all. The CLI is published on the app's GitHub release, `pdfcraft-cli-0.23.2-macos-universal.zip`, so `pdfcraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v pdfcraft-cli`. If it answers, `pdfcraft-cli --version` must report 0.23.2, the pin. A different version means the CLI and the app have drifted: re-check `pdfcraft-cli tools` before trusting names.
2. **Bundle copy** — Skip it: `find "/Applications/PdfCraft.app" -name 'pdfcraft-cli'` finds nothing, so go to step 3.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.23.2
REL="https://github.com/storytold/pdfcraft/releases/download/v$APP_VER"
ASSET="pdfcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/pdfcraft-cli" && cd "$HOME/Downloads/pdfcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ -n "$expected" ] && [ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "pdfcraft-cli-$APP_VER-macos-universal/pdfcraft-cli" "$HOME/.local/bin/pdfcraft-cli"
"$HOME/.local/bin/pdfcraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill: `export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `pdfcraft-cli` of a different version without telling the user.
<!-- os:end -->
<!-- os:windows -->
### Getting the CLI (it ships with the Windows app)

The MSI and the portable zip both put `pdfcraft-cli.exe` beside `pdfcraft.exe`. Neither adds it to
`PATH`, so *command not found* means "look in the app folder", not "not supported".

Find it, in this order:

1. **Installed copy.** The default folders are `%LOCALAPPDATA%\Programs\ArtCraft\PdfCraft` (current user)
   and `%ProgramFiles%\ArtCraft\PdfCraft` (everyone). The registry names the folder:

```powershell
$dir = (Get-ItemProperty HKCU:\Software\PdfCraft, HKLM:\Software\PdfCraft -ErrorAction SilentlyContinue).InstallDir | Select-Object -First 1
if ($dir) { $cli = Join-Path $dir 'pdfcraft-cli.exe'; & $cli --version }
```

2. **On `PATH`**: `Get-Command pdfcraft-cli -ErrorAction SilentlyContinue`.
3. **Unpack the portable zip** from the release:

```powershell
$v = '0.23.2'; $a = "pdfcraft-$v-windows-x64-portable.zip"
$rel = "https://github.com/storytold/pdfcraft/releases/download/v$v"
$dir = "$HOME\Downloads\pdfcraft-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter pdfcraft-cli.exe | Select-Object -First 1).FullName
& $cli --version
```

`pdfcraft-cli --version` must report 0.23.2, the pin. A different version means the CLI and this skill
have drifted: re-check `pdfcraft-cli tools` before trusting names.

The rest of this skill writes `pdfcraft-cli`. In the same PowerShell session, run
`Set-Alias pdfcraft-cli $cli` first.

Rules: never unzip into `Program Files`, and never replace an existing `pdfcraft-cli.exe` of a different
version without telling the user. Building from source (`cargo install --path apps/pdfcraft-cli --locked`)
is a developer path only; prefer the release binary above.
<!-- os:end -->
<!-- os:linux -->
### Getting the CLI (it ships with the Linux app)

Find it, in this order:

1. **Installed package or `PATH`**: `command -v pdfcraft-cli`. The `.deb` and `.rpm` install
   `/usr/bin/pdfcraft-cli`. `pdfcraft-cli --version` must report 0.23.2, the pin. A different version means
   the CLI and this skill have drifted: re-check `pdfcraft-cli tools` before trusting names.
2. **Flatpak**: `flatpak run --command=pdfcraft-cli ai.storyteller.pdfcraft --version`. The Flatpak sandbox
   reaches your Documents and Downloads folders, so keep PDFs there. The AppImage starts only the app, so
   use the tarball below with it.
3. **Unpack the CLI-only release tarball**, user-local, no `sudo`. The binary needs glibc 2.35 or newer:

```sh
V=0.23.2; ARCH=$(uname -m)   # x86_64 or aarch64
A="pdfcraft-cli-$V-linux-$ARCH.tar.gz"
REL="https://github.com/storytold/pdfcraft/releases/download/v$V"
mkdir -p "$HOME/Downloads/pdfcraft-cli" && cd "$HOME/Downloads/pdfcraft-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name pdfcraft-cli -type f -perm -u+x | head -1)
"$CLI" --version
export PATH="$(dirname "$CLI"):$PATH"   # for this shell, so `pdfcraft-cli` works below
```

The CLI-only tarball holds no OCR models. For OCR, use the `.deb`, the `.rpm` or the full
`pdfcraft-0.23.2-linux-$ARCH.tar.gz`, or set `PDFCRAFT_MODELS` to a folder that holds the models.

Rules: never unpack into `/usr`, and never replace an existing `pdfcraft-cli` of a different version
without telling the user.
<!-- os:end -->

### Headless CLI

Documented subcommands: `info`, `render`, `text`, `edit`, `combine`, `extract`, `split`, `check`, `audit`, `batch`, `tools`, `run`, `ui`, `mcp`; the internal `check-one` worker is spawned by `check`.

<!-- os:macos linux -->
```sh
pdfcraft-cli info report.pdf          # + declared pdfa/pdfua, output_intents, xfa
pdfcraft-cli text paper.pdf --page 3
pdfcraft-cli render paper.pdf --page 1 --dpi 144 --out p1.png    # .png/.jpg/.tif/.pam
pdfcraft-cli edit in.pdf --rotate 1,2:90 --delete 5 --title "Q3" --out out.pdf
pdfcraft-cli combine a.pdf b.pdf --out combined.pdf
pdfcraft-cli extract report.pdf --pages 1,3,5-8 --out highlights.pdf
pdfcraft-cli split report.pdf --every 10 --out-dir parts/
pdfcraft-cli batch scans --recursive --steps ocr,optimize --out-dir out --root .
pdfcraft-cli tools | jq '.[].name'
pdfcraft-cli run text_find doc=1 query=invoice
pdfcraft-cli run --script steps.json --root ./work --report
pdfcraft-cli audit maybe-redacted.pdf      # exits non-zero on findings
```
<!-- os:end -->
<!-- os:windows -->
Quote any value that holds a comma, or PowerShell splits it into several arguments.

```powershell
pdfcraft-cli info report.pdf          # + declared pdfa/pdfua, output_intents, xfa
pdfcraft-cli text paper.pdf --page 3
pdfcraft-cli render paper.pdf --page 1 --dpi 144 --out p1.png    # .png/.jpg/.tif/.pam
pdfcraft-cli edit in.pdf --rotate '1,2:90' --delete 5 --title "Q3" --out out.pdf
pdfcraft-cli combine a.pdf b.pdf --out combined.pdf
pdfcraft-cli extract report.pdf --pages '1,3,5-8' --out highlights.pdf
pdfcraft-cli split report.pdf --every 10 --out-dir parts
pdfcraft-cli batch scans --recursive --steps 'ocr,optimize' --out-dir out --root .
(pdfcraft-cli tools | ConvertFrom-Json).name
pdfcraft-cli run text_find doc=1 query=invoice
pdfcraft-cli run --script steps.json --root .\work --report
pdfcraft-cli audit maybe-redacted.pdf      # exits non-zero on findings
```
<!-- os:end -->

A script is a JSON array of `{"tool": "...", "args": {...}}` steps; one session keeps document ids stable (`doc_open` → 1). With `--root DIR` every read/write path must resolve inside DIR. `--report` prints one JSON document with per-step status/result. `doc_open` accepts Adobe open parameters on the path (`#page=12`, `#nameddest=Intro`, `#Intro`).
<!-- os:windows -->

Save a script as UTF-8 without a byte order mark, because the reader rejects one. In Windows PowerShell 5.1 use `[IO.File]::WriteAllText((Join-Path $PWD 'steps.json'), $json)`. `Set-Content -Encoding utf8` adds the mark.
<!-- os:end -->

### MCP (opt-in, stdio, no port)
<!-- os:macos -->
Add `{"command":"pdfcraft-cli","args":["mcp","--root","work/pdfs"]}` to the agent's MCP config.
<!-- os:end -->
<!-- os:windows -->
Add `{"command":"C:\\Users\\<you>\\AppData\\Local\\Programs\\ArtCraft\\PdfCraft\\pdfcraft-cli.exe","args":["mcp","--root","C:\\Users\\<you>\\Documents\\pdfs"]}` to the agent's MCP config. Use the folder where your copy sits.
<!-- os:end -->
<!-- os:linux -->
Add `{"command":"/usr/bin/pdfcraft-cli","args":["mcp","--root","/home/<you>/Documents/pdfs"]}` to the agent's MCP config. With a tarball, give its full path. With Flatpak, use `"command":"flatpak"` and `"args":["run","--command=pdfcraft-cli","ai.storyteller.pdfcraft","mcp","--root","/home/<you>/Documents/pdfs"]`.
<!-- os:end -->
`--compact` makes `tools/list` return 15 core tools plus `tool_search` and `tool_call` (17 entries); `tools/call` still accepts any of the 217 names. For least privilege use `--automation-read-root` and `--automation-write-root` instead of one broad `--root`. Resources: `pdfcraft://document`, `pdfcraft://commands` and the templates `pdfcraft://doc/{doc}/info`, `…/text`, `…/page/{page}/text`, `…/page/{page}/image{?dpi}`; resources/list also enumerates info, text and (for documents of 50 pages or fewer) each page image (`crates/automation/src/mcp.rs`). Request lines over 16 MiB get a JSON-RPC error instead of memory growth.
