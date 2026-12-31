# deckcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Conventions that prevent most automation bugs
- Coordinates are **points** on a 960×540 (16:9) slide unless the deck says otherwise; a rect is `[x, y, width, height]`.
- **Slide indices are 0-based**; `render --all` names files from 1 (`slide-01.png`), while `file.export all` names `stem1.png`, `stem2.png`.
- **Shape ids are looked up on the page being edited** — the current slide in Normal view, the master/layout/notes page in Master views — never another slide; `slide.go {index}` changes the current slide; `slide.new` inserts after it and selects the new slide (pass `at` for an index), and rejects a nonempty `title`/`body` when the layout has no matching placeholder. **A freshly opened file has slide 0 current**, so separate CLI runs that each add a slide without `at` all insert at index 1 and the deck ends up in reverse order — pass `at`, or `slide.go` to the last slide first, when scripting across runs.
- Commands that add a shape select it; `format.*` acts on the selection, while many shape commands take `ids` directly — **`ids` entries that don't resolve are an error, not a silent fall back to the selection**.
- Text bodies use `\n` for a new paragraph and a leading tab per level for bullets.
- **Every index parameter is strict:** a negative or fractional `index`/`from`/`at`/`master`/`layout` is an error; a valid index past the last slide is also an error; `review.spellingChange` rejects an overflowing `start`; `text.replace`'s `at` must be a complete valid match location; `comment.next`/`comment.prev` reject a malformed `index`; animation remove/move/timing/options reject invalid indexes; table row/column and `cells` commands reject invalid cells and out-of-table entries, and column inserts refuse a non-bool `keepWidth`; `shape.adjust`/`shape.quickStyle` reject a negative/fractional `index` (values past 16/41 clamp); `format.margins`, `format.paragraph`, `picture.adjust` and `shape.effects` need at least one key.
- **`format.align` also accepts `thaiDist`**, although its parameter doc string lists only left/center/right/justify/justifyLow/distributed, and **an unknown `align` name still falls back to left**; `format.paragraph` and `format.paragraphDialog` accept the same names (plus `centre`, `justifyLow`) and **error** on anything else.

### Documents, open/save/export
- One process can hold several presentations; `file.new`/`file.open` add documents, `file.list` lists them, `window.next` cycles the active one, and `view.newWindow` opens a second, non-editing window on the same deck. **Opening a file already open brings its document forward and returns `alreadyOpen: true`** instead of loading a second copy.
- **Open:** `file.open {path}` — native `.deckcraft`, `.pptx`/`.potx`/`.ppsx`, `.ppt`/`.pot`/`.pps` (97–2003, import only), and `.txt`/`.md`/`.rtf` outlines (RTF by content sniffing, not only extension; UTF-8/UTF-16LE/UTF-16BE BOMs honoured), plus `.thmx`/`.pptx`/`.potx` through `design.browseTheme`. Open is lenient for PPTX and PPT: unknown records/parts skipped or kept, unreadable slides reported in `lostSlides`, damaged files open as a repaired copy, and media lengths/sizes are filled in from headers.
- **Save:** `file.save {path?, format?: deckcraft|pptx|potx|ppsx}` / `file.saveAs {path, format?}` / `file.saveTemplate {path}`; the format follows the extension, which must be `.deckcraft`, `.pptx`, `.potx` or `.ppsx`, and an explicit `format` must match it. **Export-only and unknown formats are refused: use `file.export`.** Writes go to a hidden `.deckcraft.<pid>.<n>.saving` sibling (also checked against the automation write root) renamed over the target, so a failed save never truncates the old file.
- **Export:** `file.export {path, format?, ...}`; `path` must have a writable extension or an explicit `format` (an explicit `format` must match the extension; `txt`/`outline` and `jpg`/`jpeg` agree). PNG/JPEG: `slide?`/`all?`/`scale?`/`transparentBackground?` (the extension is appended to a single-slide path with none); PDF: `layout`, `perPage` (handouts only, exactly 1/2/3/4/6/9), `paper`, `orientation`, `dpi`, `slides`, `includeHidden`, `textLayer`, `frame`; GIF: `width`, `secondsPerSlide`, `loop`, `slides`, `includeHidden`; outline: `outline`/`txt` (`.txt` CRLF)/`rtf`. All requested image indices are validated before any file is written.
- **Native format as source of truth:** keep the `.deckcraft` master and treat `.pptx` as an exchange copy. Native save is lossless for DeckCraft's model (chart payloads included); PPTX has the known losses above.

### Drive a running app
Start `deckcraft --control 7990 --control-token-file PATH` (it creates the token file owner-only if missing, or use `--control-token TOKEN` for 64 hex characters; with neither, the app generates a token and prints `control token: …` on stderr). Then either `deckcraft-cli app --control-token-file PATH …` or raw JSON lines:
<!-- os:macos -->
```sh
deckcraft-cli app --port 7990 --control-token-file "$HOME/.config/deckcraft.token" --method ui.screenshot '{"path":"shot.png"}'
deckcraft-cli app --port 7990 --control-token-file "$HOME/.config/deckcraft.token" shape.insert '{"preset":"star5","rect":[100,100,200,200]}'
```
<!-- os:end -->
<!-- os:linux -->
```sh
deckcraft-cli app --port 7990 --control-token-file ~/.config/deckcraft.token --method ui.screenshot '{"path":"shot.png"}'
deckcraft-cli app --port 7990 --control-token-file ~/.config/deckcraft.token shape.insert '{"preset":"star5","rect":[100,100,200,200]}'
```
<!-- os:end -->
<!-- os:windows -->
```powershell
Start-Process deckcraft -ArgumentList '--control', '7990', '--control-token-file', "$env:APPDATA\DeckCraft\control.token"
& $cli app --port 7990 --control-token-file "$env:APPDATA\DeckCraft\control.token" --method ui.screenshot '{\"path\":\"shot.png\"}'
& $cli app --port 7990 --control-token-file "$env:APPDATA\DeckCraft\control.token" shape.insert '{\"preset\":\"star5\",\"rect\":[100,100,200,200]}'
```
<!-- os:end -->
The lines on the wire authenticate first (the token is a 64-character hex string; a challenge-response exchange via `auth.challenge` avoids sending it):
```json
{"id":1,"method":"auth","params":{"token":"<64 hex characters>"}}
{"id":1,"ok":true,"result":{"authenticated":true}}
{"id":2,"method":"engine.execute","params":{"command":"shape.insert","params":{"preset":"star5","rect":[100,100,200,200]}}}
{"id":3,"method":"ui.screenshot","params":{"path":"shot.png"}}
```
Use `ui.inspect` first to learn the window, `canvasRect`, `slideRect` and `canvasScale`, the active tool, dialogs and documents; `ui.pointer` takes **slide points**, while `ui.move`/`ui.click`/`ui.drag` take **window points** (egui coordinates, as `ui.inspect` reports them). The MCP equivalent is plain `deckcraft-cli mcp` (open window while AI agents are allowed) or the deprecated `deckcraft-cli mcp --connect 7990 --control-token-file PATH`. For headless MCP:
<!-- os:macos -->
```json
{"mcpServers":{"deckcraft":{"command":"deckcraft-cli",
  "args":["mcp","--automation-read-root","work/deck","--automation-write-root","work/deck/out"]}}}
```
<!-- os:end -->
<!-- os:linux -->
```json
{"mcpServers":{"deckcraft":{"command":"deckcraft-cli",
  "args":["mcp","--automation-read-root","work/deck","--automation-write-root","work/deck/out"]}}}
```
<!-- os:end -->
<!-- os:windows -->
```json
{"mcpServers":{"deckcraft":{"command":"C:\\Users\\YOU\\AppData\\Local\\Programs\\ArtCraft\\DeckCraft\\deckcraft-cli.exe",
  "args":["mcp","--automation-read-root","work/deck","--automation-write-root","work/deck/out"]}}}
```
Replace `YOU` with the account name. An all-users install is under `C:\Program Files\ArtCraft\DeckCraft`.
<!-- os:end -->
Paths outside the roots are refused with ordinary tool errors; a root left out grants none of its access, `--flag=DIR` works, each flag may be repeated (multiple roots per kind), and roots cannot be combined with `--connect`. Giving either root makes plain `mcp` headless; without roots plain `mcp` uses the open window while the launcher's AI agents switch allows it (the window confines to its Preferences › AI Integrations folders) and otherwise follows the closed-app choice in Preferences (`--when-closed launch|headless|error` overrides it). `--headless` always stays without a window.

### Drive a web build from its page
A web build (embedded or standalone) installs `window.deckcraft`; calls are promises over the same methods, so `execute("shape.insert", …)` is exactly the desktop `engine.execute`:
```js
await window.deckcraft.execute("shape.insert", { preset: "roundRect", rect: [100, 100, 240, 120], text: "Hello" });
const doc = await window.deckcraft.docInspect();
const { data } = await window.deckcraft.screenshot();   // base64 PNG
```
A call rejects if the app does not answer within 30 s (`packaging/web/README.md`); the shared craft-libs `web-api` contract also refuses a 65th call waiting at once and releases a call the page gave up on. This is a page-local surface, not a network one — there is no port to connect to.

### Environment and logs
<!-- os:macos -->
- Settings/logs: `~/Library/Application Support/DeckCraft/` (`ui.json`, `prefs.json`, `agents.json`, `logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB; while the launcher's AI agents switch allows agents, `agent-connection.json` and `agent-control.token`); recovery: `…/DeckCraft/Recovery/`.
<!-- os:end -->
<!-- os:linux -->
- Settings/logs: `~/.config/deckcraft/` or `$XDG_CONFIG_HOME/deckcraft/` (`ui.json`, `prefs.json`, `agents.json`, `logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB; agent link: `agent-connection.json`, `agent-control.token`); recovery: `~/.local/share/deckcraft/recovery/` or `$XDG_DATA_HOME/deckcraft/recovery/`.
<!-- os:end -->
<!-- os:windows -->
- Settings/logs: `%APPDATA%\DeckCraft\` (`ui.json`, `prefs.json`, `agents.json`, `logs\deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB; agent link: `agent-connection.json`, `agent-control.token`); recovery: `%APPDATA%\DeckCraft\Recovery\`.
<!-- os:end -->
- `DECKCRAFT_CONTROL_PORT` sets the control port; `DECKCRAFT_CONTROL_TOKEN` / `DECKCRAFT_CONTROL_TOKEN_FILE` supply the control token when the flags are absent; `DECKCRAFT_LANGUAGE` overrides the interface language for a run; `DECKCRAFT_NO_AUDIO=1` plays silently; `DECKCRAFT_NO_PREFS=1` skips preferences (and the agent link); `DECKCRAFT_NO_RECOVERY=1` skips AutoRecover; `DECKCRAFT_DICTIONARIES` adds dictionary folders; `RUST_LOG` sets log levels.
