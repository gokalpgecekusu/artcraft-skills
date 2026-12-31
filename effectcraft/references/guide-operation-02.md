# effectcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### MCP

`effectcraft-cli mcp` serves JSON-RPC 2.0 over stdio, one message per line. It has **37 tools**:

| Group | Tools |
|---|---|
| Commands | `list_commands`, `describe_command`, `execute_command`, `command_list`, `command_run`, `batch`, `command_batch` |
| Project / properties | `get_project`, `doc_inspect`, `get_comp`, `get_layer`, `get_property`, `set_property`, `add_keyframe`, `add_effect`, `list_effects`, `list_fonts`, `get_state` |
| Files / history / scripting | `open_project`, `save_project`, `undo`, `redo`, `history`, `run_script`, `script_ui`, `agent_folders` |
| Render | `render_frame`, `render_preview` |
| Window-only (9) | `screenshot`, `ui_inspect`, `ui_elements`, `ui_click`, `ui_drag`, `ui_key`, `ui_type`, `ui_set`, `control` |

Plain `mcp` reaches the open window while the ArtCraft Launcher's **Settings › AI agents** switch lets agents use EffectCraft (suite `AI-MCP` flag). Otherwise it runs headless. When the switch is on and the app is closed, it starts the app by default. `--when-closed launch|headless|error` overrides that, and `--headless`, `--autosave`, `--project`, `--demo` or `--empty` never use the window.

**Folders.** A session without a window is always confined. With the switch off, or with `--headless`, `--autosave`, `--project`, `--demo` or `--empty`, only the roots grant access. Without `--automation-read-root` / `--automation-write-root` such a session opens and saves no file. Pass the roots in the client's `args`, and keep a `--project` inside them. In the window, agents reach only the agent folders (default `Documents/ArtCraft/Agents/EffectCraft`). Call `agent_folders` to see what applies. A confined session refuses `run_script` and other script commands, `script_ui`, `ui_click`, `ui_drag`, `ui_key`, `ui_type`, `ui_set` and `control`. Use CLI `script` for scripts. The CLI `exec`, `run` and `render` are not confined.

<!-- os:windows -->
In an MCP client config on Windows, give the full path of the CLI. For a current-user install:

```json
{ "mcpServers": { "effectcraft": { "command": "C:\\Users\\<you>\\AppData\\Local\\Programs\\ArtCraft\\EffectCraft\\effectcraft-cli.exe", "args": ["mcp"] } } }
```
<!-- os:end -->
<!-- os:linux -->
In an MCP client config on Linux, for a `.deb` or `.rpm` install:

```json
{ "mcpServers": { "effectcraft": { "command": "/usr/bin/effectcraft-cli", "args": ["mcp"] } } }
```

With a tarball, use the full path in its `bin` folder. With Flatpak, use `"command": "flatpak"` and `"args": ["run", "--command=effectcraft-cli", "ai.storyteller.effectcraft", "mcp"]`.
<!-- os:end -->

Resources `effectcraft://document` and `effectcraft://commands`. `batch` is atomic (`$N.key` references); `command_batch` stops at the first error by default. A `renderQueue.render` call with `_meta.progressToken` emits progress notifications and can be cancelled. Poll `renderQueue.progress {}` for an asynchronous render.

For ids kept across calls, send `"@id"` for layers, effects, masks and text animators, so a stale id is refused. `undo`, `redo` and `history` accept `expect` (a history state id) and change nothing on a mismatch. `keys.delete`, `keys.velocity` and `keys.interpolation` accept `comp` and `keys` without opening the comp.

### Control channel

`effectcraft --control 9877` accepts one JSON object per line and replies per line. **Every connection signs in first** with the launch's random token, kept in `control/<port>.token` in the settings folder.
<!-- os:macos -->
On macOS that folder is `~/Library/Application Support/EffectCraft`.
<!-- os:end -->
<!-- os:windows -->
On Windows that folder is `%APPDATA%\EffectCraft`. A portable copy uses `EffectCraftData` beside the exe instead.
<!-- os:end -->
<!-- os:linux -->
On Linux that folder is `$XDG_CONFIG_HOME/effectcraft`, or `~/.config/effectcraft` when the variable is unset.
<!-- os:end -->
Use `effectcraft-cli --bridge PORT`, which signs in itself; do not read, print or copy the token file. A raw client must send `auth.challenge` then `auth {proof}`, or `auth {token}`, before anything else (`docs/control-protocol.md`).

**25 methods**: folders (`agent.folders`), engine/menus (`engine.execute`, `ui.menu.invoke`, `engine.commands`, `ui.menu.list`), render (`render.frame`), inspect (`ui.inspect`, `ui.elements`, `ui.set`, `ui.screenshot`), input (`ui.click`, `ui.move`, `ui.drag`, `ui.scroll`, `ui.key`, `ui.type`), panels/playback (`ui.panel.show`, `ui.panel.close`, `ui.playback`, `ui.resize`, `ui.focus`), viewer/timeline (`ui.viewer.locate`, `ui.viewer.hit`, `ui.timeline.locate`) and `app.quit`. `ui.elements` lists widgets drawn in the last frame `{id,label,rect}`; `ui.screenshot` returns a PNG. Layer snapping starts off: hold Ctrl (Command on macOS) during a drag to snap.

While a `renderQueue.render` (through `engine.execute`) or a scripted `renderQueue.render()` waits, the window stays responsive: inspection and command/menu listings still answer, other requests error, and the **Stop Render** button answers to `scriptRender.stop`. Drive Stop from a second connection — requests on one connection are answered in order — and remember the 60 s request timeout still applies; a request that has not begun by then is dropped, not queued.

### Document model and workflow

One project per app process in one main window; each open composition is a tab in the timeline group's tab row. Panels follow After Effects, dock/float on craft-ui's shared docking, and any panel can move to its own native window. Each layer carries a property tree addressed by paths such as `transform/position`, `effects/#1/blurriness` or `@<uid>`.

1. Create a composition (`comp.new`) and add layers (`layer.new*`, `file.import`, `layer.replaceSource`).
2. Animate (`prop.set`/`prop.addKey`) and ease (`keys.select` + `keys.easyEase`).
3. Apply effects (`effect.apply`), edit `effects/#1/...`, preview and save.
4. Export via `renderQueue.add` + `renderQueue.render`, or Lottie/timeline/template/AE-project commands.

<!-- os:macos linux -->
```sh
effectcraft-cli exec comp.new '{"name":"Main","width":1920,"height":1080,"frameRate":30,"duration":3}' --empty --save-as main.ecproj
effectcraft-cli exec layer.newText '{"text":"Hello","name":"Title","size":160,"fill":"#ffffff"}' main.ecproj --save
effectcraft-cli run main.ecproj \
  prop.addKey '{"layer":"Title","path":"transform/position","time":0,"value":[-400,540]}' \
  prop.addKey '{"layer":"Title","path":"transform/position","time":1,"value":[960,540]}' \
  keys.select '{"keys":[{"layer":"Title","path":"transform/position","time":0},{"layer":"Title","path":"transform/position","time":1}]}' \
  keys.easyEase '{"which":"both"}' --save
effectcraft-cli render main.ecproj --comp Main --out title.mp4 --format h264 --progress
effectcraft-cli exec file.importAep '{"path":"in.aep","allowLosses":true}' out.ecproj --save
effectcraft-cli exec file.import '{"paths":["artwork.pcraft"],"importAs":"composition"}' art.ecproj --save
```
<!-- os:end -->
<!-- os:windows -->
Windows PowerShell 5.1 drops the double quotes in inline JSON, so write them as `\"`. That form holds only while the JSON has no spaces. For longer steps or values with spaces, write a steps file and pass it to `run --commands`.

```powershell
effectcraft-cli exec comp.new '{\"name\":\"Main\",\"width\":1920,\"height\":1080,\"frameRate\":30,\"duration\":3}' --empty --save-as main.ecproj
effectcraft-cli exec layer.newText '{\"text\":\"Hello\",\"name\":\"Title\",\"size\":160,\"fill\":\"#ffffff\"}' main.ecproj --save
$steps = @'
{"command":"prop.addKey","params":{"layer":"Title","path":"transform/position","time":0,"value":[-400,540]}}
{"command":"prop.addKey","params":{"layer":"Title","path":"transform/position","time":1,"value":[960,540]}}
{"command":"keys.select","params":{"keys":[{"layer":"Title","path":"transform/position","time":0},{"layer":"Title","path":"transform/position","time":1}]}}
{"command":"keys.easyEase","params":{"which":"both"}}
'@
Set-Content -Path steps.jsonl -Value $steps -Encoding utf8   # --commands accepts the byte order mark
effectcraft-cli run main.ecproj --commands steps.jsonl --save
effectcraft-cli render main.ecproj --comp Main --out title.mp4 --format h264 --progress
effectcraft-cli exec file.importAep '{\"path\":\"in.aep\",\"allowLosses\":true}' out.ecproj --save
effectcraft-cli exec file.import '{\"paths\":[\"artwork.pcraft\"],\"importAs\":\"composition\"}' art.ecproj --save
```
<!-- os:end -->

Each headless CLI invocation is a new session: edits survive only if saved; group selection-dependent steps in one `run` (or one MCP session).

An open app watches its project file. A save from the CLI or another process reloads it once the app has no unsaved changes or active render. Otherwise the status line asks for File ▸ Revert, which discards the unsaved work. A reload clears the undo history.

### Open / save / export, exact formats

- **Open** `.ecproj`, `.ecprojx`, or `.xml` whose root is `EffectCraftProject`; `file.import` merges another EffectCraft project, an After Effects one, PhotoCraft, or footage; `file.importAep` merges an After Effects one. **Save** `.ecproj`, or XML when the path is `.ecprojx`/`.xml`; Save a Copy, Save a Copy As XML and Increment and Save exist.
- **Export** the 14 Render Queue formats, single-frame layered PSD or multi-layer OpenEXR, `.aep`, Lottie, timeline formats, `.ectemplate`, `.ecpreset`. A `.xml` path is ambiguous: `file.open` expects an EffectCraft XML project, `file.importTimeline` expects FCP7 XML — use `.ecprojx` for projects.
- **Rejected**: `.prproj`, `.ffx`, `.mogrt` and `.aex`; the AE exporter writes `.aep` only, never `.aepx`.

### Keyboard shortcuts

<!-- os:macos -->
These are the macOS forms. `Alt` is Option, so Replace Source is Cmd+Opt+/.
<!-- os:end -->
<!-- os:windows -->
On Windows read `Cmd` as `Ctrl`. `Option` is `Alt`.
<!-- os:end -->
<!-- os:linux -->
On Linux read `Cmd` as `Ctrl`. `Option` is `Alt`.
<!-- os:end -->
`Cmd+N` New Composition, `Cmd+K` Composition Settings, `Cmd+Shift+X` Trim Comp to Work Area, `Cmd+Alt+N` New Project, `Cmd+O` Open, `Cmd+S` Save, `Cmd+Alt+Shift+S` Increment and Save, `Cmd+Shift+S` Save As, `Cmd+I` Import, `Cmd+M` Add to Render Queue, `F9` Easy Ease, `Cmd+Alt+K` Keyframe Interpolation, `Cmd+Shift+K` Keyframe Velocity, `Cmd+Alt+H` Toggle Hold, `Cmd+Alt+T` Enable Time Remapping, `Cmd+G`/`Cmd+Shift+G` Group/Ungroup Shapes, `Cmd+Alt+/` Replace Source. Property reveals (`A/P/S/R/T/M/F/E/L/U`, the double presses and Alt+Shift) are documented in `docs/agents.md` §"Timeline: layer order, properties and shortcuts" and `docs/control-protocol.md` (`timeline.reveal.*`, `timeline.keyAt.*`). Shortcuts are command data; for anything else read `effectcraft-cli commands --json` — do not invent shortcuts.
