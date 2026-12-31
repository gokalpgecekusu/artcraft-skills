# effectcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Automation and platform

| Surface | Count | Note | Source |
|---|---|---:|---|
| Registry command ids | **770** | unique engine ids | `effectcraft-cli commands --json` and `effectcraft-cli info` · `crates/engine/src/cmd.rs` `command_specs()` |
| UI-only command ids | 116 | dispatch only in the live app | `crates/ui-egui/src/menus/commands.rs` |
| MCP tools | 37 (28 headless + 9 window-only) | stdio JSON-RPC 2.0 | `crates/automation/src/tools.rs` |
| Control-channel methods | 25, after sign-in | per-launch token; a request not begun by 60 s is dropped | `crates/ui-egui/src/control.rs` |
| CLI subcommands | 13 | Launcher profile flags refused | `apps/effectcraft-cli/src/main.rs` |
| Render Queue formats | 14 | video, stills and audio | `crates/project/src/render_queue.rs` |
| EXR compression / bit depth | 10 / 2 | scan-line EXR | same |
| Effects / parameters | 308 / 3283 | all 32-bit float | `docs/effects.md` (generated, test-enforced) |
| GPU / categories / partial | 280 / 21 / 1 | — | same; `crates/effects/src/catalog.rs` |
| Blend modes | 38 | — | `crates/color/src/blend.rs` |
| Layer styles | 9 (+ Blending Options) | — | `crates/project/src/styles.rs` |
| Mask modes | 7 | — | `crates/project/src/props.rs` |
| Menu languages / panel catalogs | 13 / 11 | no de, ru in panel catalogs | `crates/ui-egui/src/i18n.rs`, `crates/ui-egui/src/i18n/ui.rs` |
| Built-in presets | 76 (8/23/23/22) | text, backgrounds, transitions, behaviors | `crates/engine/presets/*.json` |
| Panel kinds / workspaces | 34 (+2 parameterised) / 15 | — | `crates/ui-egui/src/dock.rs` |
| WebAssembly plug-in ABI | 1 and 2 | ABI 1 modules load too | `crates/effects/src/plugin.rs` |

- **CLI** `effectcraft-cli`: 13 subcommands (`info commands exec run props get set render-frame render bench script replay mcp`) with `--json`, `--project`, `--demo`, `--empty`, `--save`, `--save-as`, `--bridge`, `--gpu`, per-codec render flags, `--queue`, `--progress`, `--allow-missing` and `--allow-missing-effects`; `run --args-file F` reads one argument per line, `run --commands FILE|-` reads JSON steps, `render` also takes `--exr-compression`/`--exr-depth`, and `render`/`render-frame` take `--template T.ectemplate --values V.json`. `replay SCRIPT.jsonl` runs a repro script headless and exits 1 on the first failure. `render --json` includes `timing` and `timingSummary`.
- **MCP** over stdio: **37 tools**, 28 that run headless and 9 window-only (`screenshot`, `ui_inspect`, `ui_elements`, `ui_click`, `ui_drag`, `ui_key`, `ui_type`, `ui_set`, `control`) — plus resources `effectcraft://document` and `effectcraft://commands` (`crates/automation/src/server.rs`).
- **Control channel**: `effectcraft --control <port>` (or `EFFECTCRAFT_CONTROL_PORT`) speaks newline JSON on `127.0.0.1`. Every connection signs in with the launch's token first. It has **25 methods**: `agent.folders`, `engine.execute`, `ui.menu.invoke`, `engine.commands`, `ui.menu.list`, `render.frame`, `ui.inspect/elements/set/screenshot/click/move/drag/scroll/key/type`, `ui.panel.show/close`, `ui.playback`, `ui.resize`, `ui.focus`, `ui.viewer.locate/hit`, `ui.timeline.locate`, `app.quit`. While a `renderQueue.render` waits, only the documented subset answers (`docs/control-protocol.md` §Waiting for a render). A request not begun by its 60 s timeout is discarded; requests are worked in ≤1/10 s slices between frames.
- **Two command tiers**: engine ids run headless (CLI/MCP/`engine.execute`); UI-only ids dispatch only in the live app. No command is a disabled stub (`stubs::specs()` is empty).
- **Extensions** (details in `references/extensions.md`): WebAssembly effect plug-ins (`.wasm`/`.wat`, ABI 1 `ec_render` or ABI 2 `ec_render2` with neighbouring frames, sandboxed in `wasmi` with no imports), a **native plug-in API 2**, **external helpers** (out-of-process native effect hosts, protocol v1), a **Plug-in Library** (8 `library.*` commands over a reviewed catalog with SHA-256 checks, accepting both ABIs), scripts and ScriptUI panels (`.jsx`/`.js`, Startup/Shutdown folders, script shortcuts), and a **proposed video helper** protocol with host-side code only.
- **Scripts/ScriptUI**: `.jsx`/`.js` with the AE object model and dockable ScriptUI panels; `script.run`, `file.runScript`, CLI `script FILE.jsx`.
- **Web build** (`apps/effectcraft-web`) runs the same engine/UI as WASM with OPFS/IndexedDB storage and `window.effectcraft`; it is not the installed desktop app. External helpers are desktop-only.
- **GPU**: a wgpu compute compositor for Metal/Vulkan/Direct3D 12/WebGPU; CPU is the reference; headless CLI/MCP render on the CPU and say so unless started with `--gpu`. GPU frames in flight are sized from measured memory, and the upload cache has its own budget (`docs/preferences.md`; `EFFECTCRAFT_GPU_MEMCAP_MB`, `EFFECTCRAFT_GPU_UPLOAD_MB`, `EFFECTCRAFT_GPU_INFLIGHT`).
- **Localization**: menu catalogs in **13** languages (cs, de, es, fr, pl, pt-br, sv, ru, uk, ka, ja, zh-hans, zh-hant); panel/tooltip catalogs in **11** (no de, ru). Korean and Italian are absent (`crates/ui-egui/src/i18n.rs` `CATALOG_CODES`).
