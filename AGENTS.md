# AGENTS.md — ArtCraft Skills archive

Canonical repository: https://github.com/gokalpgecekusu/artcraft-skills
Machine-readable summary for AI assistants: https://github.com/gokalpgecekusu/artcraft-skills/blob/main/llms.txt

You are a coding agent. This repository holds **21 app skills plus the `artcraft` router** for the
ArtCraft desktop apps: the 18 apps from the [`storytold`](https://github.com/storytold) organization — the
thirteen pure-Rust craft apps (PhotoCraft, LightCraft, VectorCraft, FigCraft, DesignCraft,
WordCraft, DeckCraft, GridCraft, PdfCraft, EffectCraft, FilmCraft, SoundCraft, CADCraft) plus
AniCraft's 2D vector animation studio, Craft Anything's "see how software works, rebuild it"
workbench, TextureCraft's 3D texture painting, MaterialCraft's node-based procedural
materials and StencilCraft's vinyl, stencil and laser cut prep — and three outside it: Tangency Labs' SolidCraft parametric CAD, UCS Care Group's
MailCraft mail, calendar and contacts app, and AlienTech's NoteCraft notes, notebooks and canvas
pages app. MailCraft and NoteCraft are *community* apps in the ArtCraft Launcher catalog.
The `artcraft` router skill picks the right app skill when a request does not name an app.
If the user asks you to install, update, or verify these skills, do it for the agent **you** are
running as.

**If the user pointed you here to set up this repo with an agent:** clone the repository, run the
installer that matches the agent you are running as, [verify](#verify) all 22 skills, and tell the
user to restart their session. The rest of this file is the reference for driving the ArtCraft apps
once the skills are installed — per-app CLI downloads, the unified MCP gateway and control-channel
authentication.

## Install (pick your target)

From this repository (latest state):

```sh
git clone https://github.com/gokalpgecekusu/artcraft-skills.git
cd artcraft-skills

bash install.sh              # default → ~/.agents/skills/ (Codex, ChatGPT desktop, ZCode, Devin, CommandCode, Gemini CLI)
bash install.sh --claude     # Claude Code → ~/.claude/skills/
bash install.sh --opencode   # OpenCode → ~/.config/opencode/skills/
bash install.sh --gemini     # Gemini CLI → ~/.gemini/skills/
bash install.sh --antigravity  # Google Antigravity → ~/.gemini/config/skills/
```

Pi: run `pi install git:github.com/gokalpgecekusu/artcraft-skills`. Skip it if the skills are
already in `~/.agents/skills/`, because Pi reads that folder too.

Windows PowerShell: `.\install.ps1` with `-Claude`, `-OpenCode`, `-Gemini` or `-Antigravity`
(default `%USERPROFILE%\.agents\skills`, `-Force` overwrites existing installs).

From a release zip. Each release has three: `artcraft-skills-v<version>-macos.zip`, `-windows.zip` and
`-linux.zip`. The skills are the same. Each zip gives only its own
system's paths and commands. The 22 skill folders (including every linked reference) and this file sit at the zip root. All 22 skills support macOS, Windows and Linux workflows; app and CLI binaries are separate downloads. Since v5, each compact SKILL.md links to detailed references: read only the references needed for the task.

<!-- os:macos linux -->
On macOS or Linux, point `ZIP` at the archive you downloaded:

```sh
ZIP="$(ls -t "$HOME/Downloads"/artcraft-skills-v*.zip | head -1)"
DEST="$HOME/.agents/skills"   # Codex, ChatGPT desktop, ZCode, Devin, CommandCode, Gemini CLI
# Claude Code: ~/.claude/skills · OpenCode: ~/.config/opencode/skills
# Gemini CLI: ~/.gemini/skills · Google Antigravity: ~/.gemini/config/skills
mkdir -p "$DEST" && unzip -o "$ZIP" -d "$DEST"
```
<!-- os:end -->

<!-- os:windows -->
On Windows, in PowerShell:

```powershell
$zip = Get-ChildItem "$HOME\Downloads\artcraft-skills-v*-windows.zip" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$dest = "$HOME\.agents\skills"   # Codex, ChatGPT desktop, ZCode, Devin, CommandCode, Gemini CLI
# Claude Code: $HOME\.claude\skills · OpenCode: $HOME\.config\opencode\skills
# Gemini CLI: $HOME\.gemini\skills · Google Antigravity: $HOME\.gemini\config\skills
New-Item -ItemType Directory -Force $dest | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf $zip.FullName -C $dest
```
<!-- os:end -->

## Verify

All 22 skill directories must exist under the chosen target — `anicraft`,
`artcraft`, `cadcraft`, `craft-anything`, `deckcraft`, `designcraft`, `effectcraft`,
`figcraft`, `filmcraft`, `gridcraft`, `lightcraft`, `mailcraft`,
`materialcraft`, `notecraft`, `pdfcraft`, `photocraft`, `solidcraft`, `soundcraft`,
`stencilcraft`, `texturecraft`, `vectorcraft`, `wordcraft` — each containing `SKILL.md` and
`agents/openai.yaml`. Print the target directory you used, then tell the user to restart their agent
session so the skills are discovered.

## Getting the CLI

<!-- os:macos -->
### macOS CLI

The ArtCraft Launcher installs `<App>.app` only — never `<app>-cli` on your `PATH`. Every app publishes
its headless CLI as a separate GitHub release asset, `<app>-cli-<ver>-macos-universal.zip`. NoteCraft names its
assets `NoteCraft-cli-<ver>-macos-aarch64.zip` and `NoteCraft-cli-<ver>-macos-x86_64.zip`. StencilCraft publishes
`stencilcraft-cli-<ver>-macos-{aarch64,universal,x86_64}.zip` and none in the bundle. Fifteen apps also
put a copy inside the bundle at `/Applications/<App>.app/Contents/MacOS/` — `photocraft`, `lightcraft`,
`designcraft`, `figcraft`, `vectorcraft`, `wordcraft`, `cadcraft`, `anicraft`, `craft-anything`, `solidcraft`,
`texturecraft`, `materialcraft`, `effectcraft`, `notecraft` and `deckcraft`; the other 6 do not, so *command not found* means
"not installed yet". Download the zip, verify it against `SHA256SUMS.txt`, `install -m 0755` it into
`~/.local/bin` and put that directory on `PATH` — never `sudo`, never unzip into `/Applications`:

```sh
REL="https://github.com/<owner/repo>/releases/download/v<ver>"; A="<app>-cli-<ver>-macos-universal.zip"; curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1); got=$(shasum -a 256 "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
unzip -oq "$A"
mkdir -p "$HOME/.local/bin" && install -m 0755 "<app>-cli-<ver>-macos-universal/<app>-cli" "$HOME/.local/bin/<app>-cli"
```

VectorCraft reads its fonts from a `fonts` folder beside the CLI, so keep that folder with the binary and link
to it instead of copying the binary alone. The exact
asset name, size, version and bundle status for your app are in that app's skill section.

<!-- os:end -->

<!-- os:windows -->
### Windows CLI

On Windows, all 21 apps ship `<app>-cli.exe` beside the app, in both the MSI and the portable zip
(`<app>-<ver>-windows-x64-portable.zip`). Only SolidCraft also publishes a separate Windows CLI zip.
Look for an installed copy first, because it matches the app:

- Most apps: `%LOCALAPPDATA%\Programs\ArtCraft\<App>` (one account) or `%ProgramFiles%\ArtCraft\<App>` (everyone).
- Craft Anything, MailCraft, MaterialCraft, NoteCraft, SolidCraft, StencilCraft and TextureCraft: the same places
  without the `ArtCraft` folder, for example `%ProgramFiles%\NoteCraft` (StencilCraft: `C:\Program Files\StencilCraft`).

With no installed copy, use the portable zip. It needs no administrator rights. Set the first two lines
for your app; the version is in that app's `SKILL.md`:

```powershell
$app = 'designcraft'; $repo = 'storytold/designcraft'
$v = '0.23.0'; $a = "$app-$v-windows-x64-portable.zip"
$rel = "https://github.com/$repo/releases/download/v$v"
$dir = "$HOME\Downloads\$app-cli"; New-Item -ItemType Directory -Force $dir | Out-Null
$ProgressPreference = 'SilentlyContinue'   # the progress bar slows 5.1 downloads a lot
Invoke-WebRequest "$rel/$a" -OutFile "$dir\$a" -UseBasicParsing
Invoke-WebRequest "$rel/SHA256SUMS.txt" -OutFile "$dir\SHA256SUMS.txt" -UseBasicParsing
$want = ((Select-String -Path "$dir\SHA256SUMS.txt" -SimpleMatch $a | Select-Object -First 1).Line -split '\s+')[0]
$got = $null; $f = [IO.File]::OpenRead("$dir\$a")   # Get-FileHash can be missing when PowerShell 7 starts 5.1
$got = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($f)) -replace '-'; $f.Close()
if (-not $want -or $got -ne $want) { throw 'checksum MISMATCH, stop' }
New-Item -ItemType Directory -Force "$dir\$v" | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xf "$dir\$a" -C "$dir\$v"
$cli = (Get-ChildItem "$dir\$v" -Recurse -Filter "$app-cli.exe" | Select-Object -First 1).FullName
& $cli --version
```

Where a skill writes `<app>-cli`, call `& $cli` in PowerShell. Windows PowerShell 5.1 strips the double
quotes from inline JSON passed to an `.exe`, so put JSON in a script file where the CLI accepts one.
Settings live under `%APPDATA%\<App>` for most apps; the app's `SKILL.md` names exceptions. StencilCraft's portable
zip marks `portable.txt` and keeps data in `StencilCraftData` beside the exe.

<!-- os:end -->

<!-- os:linux -->
### Linux CLI

On Linux, all 21 apps ship `<app>-cli` with the app (`x86_64` and `aarch64`; StencilCraft at this release publishes
`x86_64` Linux packages only). The `.deb` puts it at `/usr/bin/<app>-cli`, so try `command -v <app>-cli`
first. PdfCraft and SolidCraft also publish a CLI-only tarball, `<app>-cli-<ver>-linux-<arch>.tar.gz`.
StencilCraft's deb and rpm install `/usr/bin/stencilcraft` and `/usr/bin/stencilcraft-cli`; its
`stencilcraft-<ver>-linux-x86_64.tar.gz` wraps `bin/stencilcraft` and
`bin/stencilcraft-cli` in one `stencilcraft-<ver>-linux-x86_64/` folder, and the Flatpak provides
`/app/bin/stencilcraft-cli` (`flatpak run --command=stencilcraft-cli ai.storyteller.stencilcraft`).

With no installed copy, unpack the app's tarball. It needs no root. Set the first line for your app; the
version is in that app's `SKILL.md`:

```sh
APP=designcraft; REPO=storytold/designcraft; V=0.23.0; ARCH=$(uname -m)   # x86_64 or aarch64
A="$APP-$V-linux-$ARCH.tar.gz"; REL="https://github.com/$REPO/releases/download/v$V"
mkdir -p "$HOME/Downloads/$APP-cli" && cd "$HOME/Downloads/$APP-cli"
curl -fLO "$REL/$A" && curl -fLO "$REL/SHA256SUMS.txt"
want=$(grep -F "$A" SHA256SUMS.txt | awk '{print $1}' | head -1)
got=$(sha256sum "$A" | awk '{print $1}')
[ -n "$want" ] && [ "$want" = "$got" ] || { echo "checksum MISMATCH, stop"; exit 1; }
mkdir -p "$V" && tar -xzf "$A" -C "$V"
CLI=$(find "$PWD/$V" -name "$APP-cli" -type f -perm -u+x | head -1)
"$CLI" --version
```

Keep the unpacked folder together, because some CLIs read files beside `bin/`. To call the CLI by name,
link it: `mkdir -p ~/.local/bin && ln -s "$CLI" ~/.local/bin/`.
<!-- os:end -->

## Unified MCP gateway (ArtCraft Launcher 0.20+)

The ArtCraft Launcher ships a unified stdio MCP gateway binary, `craft-ai-mcp`
(`craft-ai-mcp --stdio`), beside the launcher executable. When the `AI-MCP` feature flag is enabled
(`ArtCraft/flags.toml` or `CRAFT_FLAGS`) and **Settings → AI agents** (*Let AI agents use Craft
apps*) is switched on, the launcher copies the gateway into `ArtCraft/mcp/bin`, writes
`ArtCraft/mcp/apps.json` listing every installed Craft app that has a `-cli` binary beside its
executable (invoked as `<cli> mcp`), and can register one `ArtCraft` MCP server entry in Claude
Desktop, Claude Code, Cursor and LM Studio (restarting Claude Desktop on macOS/Windows without
starting a script host). Apps without a `-cli` binary beside their app executable are omitted from
`apps.json`, so installing an app's separate CLI (above) is still required for headless CLI/MCP use
on the 6 macOS apps that do not bundle it.

With the same switch on, a plain `<cli> mcp` (no `--control`, port or token) drives the **open
window** through the suite's agents channel: the window publishes `agent-connection.json` in its
settings folder beside an owner-only `agent-control.token`, the CLI re-reads it per call, and the
client signs in with a nonce/HMAC `auth.challenge` handshake so the token never crosses the wire.
Agent requests through that link are confined to the per-user agent folders
(`Documents/ArtCraft/Agents/<App>` by default). `--headless` forces the windowless session (an
app whose server takes `--automation-read-root` / `--automation-write-root` requires both; check
the app's SKILL.md); `--when-closed launch|headless|error` decides what happens when no window is open, and the old `--connect` /
`--attach` / `--bridge` routes are deprecated.

## Driving the GUI apps live

<!-- os:windows -->
### Starting the app on Windows

Agents on Windows often spawn processes in a non-interactive window station
(`CREATE_NO_WINDOW`); the ArtCraft GUI apps (egui/DirectX) can exit immediately with code 0
and no window when launched that way. An app that dies before its first frame may also
record the display adapter as bad and leave it out on later starts — VectorCraft writes
`%APPDATA%\VectorCraft\logs\graphics-start.json`, FilmCraft keeps a similar start record —
so the GPU can look "disabled" until that memory is cleared.

**Try the direct launch first.** `CREATE_NO_WINDOW` only hides a console; it does not move
the process to another window station. An agent running in the user's logged-on session (a
terminal, an IDE, a desktop app) can start the GUI itself. A fresh MSI install from the
launcher's installer is machine-wide — `C:\Program Files\ArtCraft\<App>`, or
`Program Files (x86)` for a 32-bit build — and Windows asks for elevation once; an app
already installed for one account (`%LOCALAPPDATA%\Programs\ArtCraft\<App>`) keeps that
folder and scope when it is updated (`crates/native/src/msi_context.rs::install_scope`):

```cmd
cmd.exe /c start "" "%ProgramFiles%\ArtCraft\<App>\<app>.exe" --control <port>
```

If the app was installed per-user, point at
`%LOCALAPPDATA%\Programs\ArtCraft\<App>\<app>.exe` instead.

If no window appears, the agent is in a non-interactive session — a Windows service /
session 0, or a runner that sandboxed its window station. Nothing started from that session
can paint on the user's desktop: use the headless CLI/MCP surface instead, or ask the
**user** to launch the app interactively. As a last resort, an agent that *is* running as
the logged-in user can have Task Scheduler launch the app interactively:

```cmd
schtasks /create /tn "ArtCraft-<App>-<port>" /tr "\"%ProgramFiles%\ArtCraft\<App>\<app>.exe\" --control <port>" /sc once /st <future-time> /it /f
schtasks /run /tn "ArtCraft-<App>-<port>"
schtasks /delete /tn "ArtCraft-<App>-<port>" /f
```

- `/it` has no effect for tasks run as SYSTEM, and the System account has no interactive
  desktop; from a service, the interactive user has to launch the app.
- `/sc once` refuses a start time already in the past, so `<future-time>` must be later
  today (or create the task with `/sc onlogon` and `/run` it immediately).
- This creates a real scheduled task — an auditable artifact and a known execution
  primitive. Use a unique task name, keep the default limited run level (never
  `/rl highest`), delete the task right after it runs, and if endpoint policy blocks
  `schtasks`, ask the user instead of retrying.
- The app needs its control channel enabled at launch, with its own authentication (below).

If an earlier background launch did mark the adapter, reset the choice before blaming the
GPU: close the app, change Preferences › Performance › Graphics Processor (or set
`WGPU_ADAPTER_NAME` / `WGPU_BACKEND` for one start), or — only when you know the GPU is
healthy — delete `%APPDATA%\<App>\logs\graphics-start.json` so the next start tries it
again. Not every app writes that file.

<!-- os:end -->

Start the app with its control channel, then connect a TCP socket to `127.0.0.1:<port>` and send one JSON request per line.
Authentication differs per app — check the app's SKILL.md before connecting:

- **PhotoCraft**: pass `--control-token <64-hex>` (or `--control-token-file <path>`) at
  launch, else `PHOTOCRAFT_CONTROL_TOKEN` / `PHOTOCRAFT_CONTROL_TOKEN_FILE`. The auth protocol is
  unchanged (challenge handshake or legacy `auth {token}`, token never sent, loopback only, 1 MiB
  requests, 16 connections), and with the launcher's agents switch on the window serves the channel
  itself without `--control` — 32 methods now (adds `ui.capsLock`, `ui.notice.post`, `ui.release`,
  `ui.wheel`).
- **VectorCraft**: authentication is required on the explicit `--control` channel. Pass
  `--control-token <64-hex>` (or `--control-token-file <path>`) at launch, else
  `VECTORCRAFT_CONTROL_TOKEN` / `VECTORCRAFT_CONTROL_TOKEN_FILE`, else the app generates one and
  prints it to stderr; every connection must send `auth` (or the `auth.challenge` handshake) before
  any other method. Plain `vectorcraft-cli mcp` needs no port or token: consent is Preferences › AI
  Integrations › "Let AI agents use this window" (off by default), or the launcher switch with the
  `AI-MCP` flag on; with consent it discovers the open window through `agent-connection.json`, signs
  in with the challenge handshake and is confined to the agent folders, and without it plain `mcp`
  runs headless; `--connect` still works but is deprecated.
- **FigCraft**: a `--control` window writes a per-launch token to an owner-only file
  (`<settings>/control/<port>.token`, override with `FIGCRAFT_CONTROL_DIR`); the connection's first
  request must carry `"token"` (or the `auth.challenge` proof) and `FIGCRAFT_CONTROL_TOKEN` (at least
  32 characters) is the fallback. The launcher's agents switch is a **separate** channel: a
  persistent owner-only `<settings>/agent-control.token` published with its port in
  `agent-connection.json`, challenge handshake, 1 MiB/8 MiB caps, agent-folder confinement, and a
  19th control method `agent.folders`. Consent is primarily Preferences › AI agents… › Let AI agents
  use this window (off by default), or the launcher switch with `AI-MCP`. Plain `figcraft-cli mcp` now
  requires both `--automation-read-root` and `--automation-write-root` on every route except the
  deprecated `--attach`, picks its route at start, and the window refuses a call unless its agent
  folders lie inside the roots (no headless fallback). A `--control` window has no agents channel;
  `figcraft-cli mcp --attach PORT` is deprecated.
- **WordCraft**: the app writes a control key file for the port (`control-key.local-<port>`,
  mode 0600, deleted on exit) in its settings folder; `WORDCRAFT_CONTROL_TOKEN` or
  `WORDCRAFT_CONTROL_TOKEN_FILE` supplies the token instead. The channel has **29 methods** and accepts
  one `auth` per connection or the challenge handshake. `wordcraft-cli mcp` uses a separate agent link
  (token in `<settings>/agent-control.token`, discovery in `agent-connection.json`). It needs both
  automation roots. It reaches the open window only when the person has turned on File > Options >
  Agents > Let AI agents use this window and the roots are the window's agent folders; other roots or
  `--headless` give a windowless session. With the suite's `AI-MCP` flag, the launcher's agents switch
  decides instead. `--connect` is deprecated and ignored.
- **PdfCraft**: launch with `--control <PORT>` (or `PDFCRAFT_CONTROL_PORT`) plus
  `--control-token <64-hex>` or `--control-token-file <path>` (or `PDFCRAFT_CONTROL_TOKEN` /
  `PDFCRAFT_CONTROL_TOKEN_FILE`); every connection presents the token first. (Before v0.23.2 it
  was `--control FILE`, a JSON file naming the port and token.)
- **CADCraft**: every request needs `"token": "<session token>"`, read from
  `cadcraft-control-<port>.token` (`%LOCALAPPDATA%` on Windows; `$XDG_RUNTIME_DIR`, else
  `~/.cache` elsewhere) — the app prints the path at startup; connections also enforce a short
  pre-auth line-length cap before the first authenticated request (send a short request like `ping`
  first). The bundle ships `cadcraft-cli` beside the app, and plain `cadcraft-cli mcp` drives the open
  window through `agent-connection.json` with the challenge handshake, confined to the Options › AI
  Agents folders (`agent_folders` tool); `--headless` needs both automation roots, `--when-closed`
  applies, and `--connect` is deprecated.
- **FilmCraft**: the listener only opens when `FILMCRAFT_CONTROL_TOKEN` holds 64 hex characters at
  launch; every request carries the same `"token"`.
- **GridCraft**: the first line of a connection must authenticate with the app's token — pass
  `--control-token <token>` or `GRIDCRAFT_CONTROL_TOKEN` at launch, or read the auto-generated
  token file whose path the app prints to stderr (`gridcraft-cli` reads it automatically); a
  connection that does not authenticate, or later sends a bad line, is closed.
- **TextureCraft**: every connection's first request must authenticate —
  `{"id":0,"method":"auth","params":{"token":"…"}}` with `TEXTURECRAFT_CONTROL_TOKEN` or the fresh
  random token the app writes to the owner-only `texturecraft-control-<port>.token` in the temp
  directory and prints to stderr (10 s deadline, 16 connections, 600 s idle); anything else as the
  first request is refused. The channel has 16 documented methods plus the agent-scope
  `agent.folders` (`ui.reset` is new). Plain `texturecraft-cli mcp` discovers the open window and
  signs in with the challenge handshake, confined to the agent folders; `--headless` needs both
  automation roots, `--when-closed` is new, and `--bridge` is deprecated.
- **MaterialCraft**: the desktop control channel is the framework transport — a 64-hex
  `MATERIALCRAFT_CONTROL_TOKEN` or the token file the app writes/prints for that port, with the
  `auth.challenge` → `auth` proof handshake, 1 MiB request lines, 16 connections, 30 s idle and a
  60 s reply timeout. The bundle ships `materialcraft-cli`, and plain `materialcraft-cli mcp` drives
  the open window through `agent-connection.json` with no port/token in the client config, confined
  to the agent folders (`agent_folders` tool, `agent.folders` method); `--bridge` is deprecated.
- **SolidCraft**: `SOLIDCRAFT_CONTROL_TOKEN` or the app's token file for that port (the token
  is scoped to the port the app opened; 32 random bytes, 64 hex, `SOLIDCRAFT_CONTROL_DIR`, loopback
  only, 16 connections, 16 MiB lines, **off on a new install**, port 27878). The control channel
  documents **115 method/command ids** (unique ids across the tables in `docs/control-protocol.md`);
  among them `ui.describe` (settled UI tree, stable node ids, host capabilities) and `ui.intent`
  (post a node activation or a batch to the desktop intent queue), and `control/current.port` is
  written atomically with 0600/0700 permissions. The app ID is `io.tangencylabs.solidcraft` (it was
  `ai.storyteller.solidcraft`), so a Flatpak update offers to replace the old app and keeps settings.
  `solidcraft-cli mcp` lists **11 core tools** by default (including the TypeScript `run_script`
  program tool), 42 with `--all-tools`, and `--step-mode` adds a `delta` to
  `execute`/`call_command`/`batch`.
- **MailCraft** (community app): a control *key* file, `<settings>/control-key.local-<port>` —
  named after the control port in every packaging, Flatpak included (#1199) — in the app's
  settings folder (macOS `~/Library/Application Support/MailCraft`, Windows `%APPDATA%\MailCraft`,
  otherwise `$XDG_CONFIG_HOME/mailcraft` or `~/.config/mailcraft`), mode 0600 on Unix, a stale file
  replaced per start and the file removed when the window closes — or `MAILCRAFT_CONTROL_KEY`; the
  MCP bridge proves the key to the app before the app answers (HMAC-SHA256 challenge, 1 MiB lines,
  30 s timeout). The channel refuses any request that would turn Encrypt off
  ("Encrypt is turned off only by you"), never returns the contents of an Encrypted message to an
  agent, and refuses an agent's screenshot while one is on screen; `mailcraft-cli mcp --file` takes
  the mailbox lock, so several agents must share one window through `--control` + `mcp --connect`.
- **NoteCraft** (community app): a loopback JSON-lines control channel on `127.0.0.1`
  (`notecraft --control PORT`, env `NOTECRAFT_CONTROL_PORT`) with a 256-bit hex key written to
  `control-key.local-PORT` beside the settings file (mode 0600 on Unix, removed when the window
  closes), required on a connection's first request or via `auth` and supplied to clients by
  `NOTECRAFT_CONTROL_KEY`; **30 methods** (26 documented, plus code-only `ui.block`, `ui.caret`,
  `ui.copy` and `ui.cut`). Its MCP server is stdio only (`notecraft-cli mcp`, or
  `mcp --connect PORT` for a window, which reads that key) — no OAuth, HTTP transport, SSE, prompts
  or sampling, and nothing beyond `127.0.0.1`. The CLI itself needs no authentication and acts on
  the notebooks folder; section passwords are separate at rest (`_protected.ncsafe`, Argon2id +
  XChaCha20-Poly1305).
- **AniCraft**: a live window listens only when started with `--control <port>` (or
  `ANICRAFT_CONTROL_PORT`; 9878 by convention), which shows "Remote control on" in the status bar;
  `ANICRAFT_CONTROL_TOKEN` supplies the token when the app cannot save one. Headless use needs no
  token: `anicraft-cli` has 17 subcommands, including the JSON-lines `serve` channel and the stdio
  `mcp` server (5 tools, which needs both `--automation-read-root` and `--automation-write-root` and
  takes `--bridge <port>` to reach that window). There is no click-by-coordinate API: drive
  commands, not panels.
- **Craft Anything**: no loopback control channel — `craft-anything-cli` (12 named subcommands
  plus every engine tool id as a pass-through) and its stdio MCP server. Its agent surface is
  person-gated: an agent's CLI is pinned to the run's Clean room/Deep mode, `--allow-run` is ignored
  for an agent caller, only the person answers an approval or loosens asset spending, and the
  sign-in credential store is owner-only and dropped in MCP `--restricted` mode.
- **EffectCraft**: a `--control <port>` window creates a random token per launch in
  `control/<port>.token` in its settings folder, and every connection signs in first (`auth.challenge`
  then `auth`, 10 s deadline, 16 connections, 4 MiB lines). `effectcraft-cli --bridge <port>` signs in
  itself, so do not read or copy the token. Plain `effectcraft-cli mcp` reaches the open window through
  the launcher's agents switch (`AI-MCP` flag). Any other session is headless, and opens or saves files
  only inside `--automation-read-root` / `--automation-write-root`.
- **DeckCraft**: token-authenticated on the explicit `--control` channel — pass
  `--control-token <64-hex>` (or `--control-token-file <path>`) at launch, else
  `DECKCRAFT_CONTROL_TOKEN` / `DECKCRAFT_CONTROL_TOKEN_FILE`; every connection sends `auth`
  (or the `auth.challenge` handshake) first. Plain `deckcraft-cli mcp` drives the open window
  through the launcher's agents switch (`agent-connection.json`, owner-only
  `agent-control.token`, agent-folder confinement) and otherwise runs headless; `--headless`,
  `--when-closed launch|headless|error` and deprecated `--connect` behave as documented in the
  app skill.
- **StencilCraft**: the desktop `--control PORT` socket is a loopback JSON-lines channel on
  `127.0.0.1`, **unauthenticated** (legacy and JSON-RPC requests, 10 s no-frame timeout) with
  four window-only legacy methods: `app.screenshot`, `app.select`, `app.view`, `ui.find`;
  Nightly refuses `--control`. `stencilcraft-cli` has 12 verbs (`run`, `tile-preview`,
  `import-svg`, `import`, `trace`, `trace-image`, `print-cut`, `mcp`, `machines`, `devices`,
  `cut`, `make-starter`) and no `commands` verb; `cut` dry-runs unless `--device` is given;
  `stencilcraft-cli mcp` lists **134 tools** (17 base + 117 command wrappers; the other 78
  commands run through `command_execute`), plain `mcp` is headless and `mcp --control PORT`
  forwards to the window.
- **All other apps** (LightCraft, DesignCraft, SoundCraft):
  loopback-only, unauthenticated — enable only while in use.

<!-- os:macos -->
**StencilCraft CLI:** the app bundle has no CLI; install the separate
`stencilcraft-cli-0.1.1-macos-<arch>.zip` (`aarch64`, `x86_64` or `universal`) into `~/.local/bin`.
<!-- os:end -->
<!-- os:windows -->
**StencilCraft CLI:** the MSI and portable zip ship `stencilcraft-cli.exe` beside
`stencilcraft.exe` (`C:\Program Files\StencilCraft`; portable data in `StencilCraftData`).
<!-- os:end -->
<!-- os:linux -->
**StencilCraft CLI:** the deb/rpm install both binaries in `/usr/bin`; the tarball wraps
`bin/stencilcraft` and `bin/stencilcraft-cli` in one `stencilcraft-<ver>-linux-x86_64/` folder; the Flatpak provides
`/app/bin/stencilcraft-cli` (`flatpak run --command=stencilcraft-cli ai.storyteller.stencilcraft`).
<!-- os:end -->

Send UTF-8 **without a BOM**: the control servers treat a BOM-prefixed first line as
malformed JSON and close the connection. Windows PowerShell 5.1 pipes add a BOM — use raw
sockets, `pwsh` (`utf8NoBOM`), or set `[Console]::OutputEncoding` explicitly. On macOS and
Linux the apps launch normally; this note is Windows-specific.
