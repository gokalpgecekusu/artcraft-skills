# materialcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

### One command registry, several ways in

- **137 engine command ids over 43 registry modules** (`crates/engine/src/commands.rs`
  `command_specs()`; 137 unique `cmd!` literals, and the bundled CLI prints the same set):
  `graph.*` 66, `view.*` 20, `file.*` 14, `edit.*` 13, `library.*` 8, `folder.*` 5, `package.*` 3,
  `explorer.*` 3, `session.*` 3, `material.*` 2. Also in the set: `file.saveAll`,
  `graph.grid.size`, `library.cache.clear`/`configure`, `material.cook`/`info`,
  `view.2d.copyImage` and eleven `view.3d.*` camera/light/state/render ids. Read
  `references/commands.md` for the full index; `materialcraft-cli commands --filter <text>` prints
  params, menu paths, shortcuts and enabled state.
- **CLI `materialcraft-cli` — 12 subcommands** (`apps/materialcraft-cli/src/main.rs` `SUBCOMMANDS`):
  `info`, `publish`, `commands [--filter]`, `nodes [--filter] [--category]`, `run <input>
  <command-id> [params] [-o out]`, `batch <script.json>`, `new <template> <out> [--size --name]`,
  `cook [--graph --graph-path --set --size --input --preset --full]`, `export <input> <dir> [--graph
  --graph-path --set --format --depth --size --pattern --profile --input --preset --out
  --displacement-scale --normal-format]`, `render <input> <out.png> [--size --view 3d|2d --scene
  --node --yaw --pitch --graph --graph-path --set --tiling --displacement --full --hq]`,
  `mcp [--headless --when-closed launch|headless|error --read-root --write-root --automation-*-root
  --bridge --token]`, `serve [--port --read-root --write-root …]`.
- **Control channel** `materialcraft --control <port>` — loopback TCP, one JSON object per line,
  `{"id","method","params"}` → `{"id","ok":true,"result"}`. **The first request must authenticate**,
  directly (`auth` with the token) or through the framework's challenge handshake (`auth.challenge`,
  then `auth` with the proof), which never sends the token. The desktop app accepts **only a 64-hex
  token** (`MATERIALCRAFT_CONTROL_TOKEN`) or the per-launch token file
  `<temp>/materialcraft-control-<port>.token`. One auth
  attempt in 10 s; 16 connections; 30 s idle close; 60 s reply timeout; 1 MiB request line
  (`docs/control-protocol.md`, `apps/materialcraft/src/control_server.rs`,
  `crates/automation/src/security.rs`). The token grants full command authority, including host
  file access.
<!-- os:macos linux -->
  Make a token with `openssl rand -hex 32`. The token file is created owner-only (0600) after
  bind and refused when it is a symlink, not a regular file, foreign-owned or group/other readable.
<!-- os:end -->
<!-- os:linux -->
  `<temp>` is `$TMPDIR`, or `/tmp` when that is unset.
<!-- os:end -->
<!-- os:windows -->
  The token file is `%TEMP%\materialcraft-control-<port>.token`. The owner and mode checks are
  Unix only, so on Windows the user's `TEMP` folder permissions protect it. To supply your own
  token, generate it without printing it:
  `$b = New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($b); $env:MATERIALCRAFT_CONTROL_TOKEN = -join ($b | ForEach-Object { $_.ToString('x2') })`.
<!-- os:end -->
- **JSON-lines server** `materialcraft-cli serve` — **12 methods** (`crates/automation/src/rpc.rs`
  `METHODS`): `ping`, `methods`, `session.inspect`, `command.list`, `command.run`, `command.batch`,
  `package.open`, `package.save`, `bitmap.import`, `outputs.export`, `material.export`, `render`.
  On `--port` it takes 16–1024 printable-ASCII tokens; its headless transport caps a line at 8 MiB.
- **MCP server** `materialcraft-cli mcp` — **21 tools**
  (`crates/automation/src/server/material_craft_mcp.rs`): `session_inspect`, `command_list`,
  `command_run`, `command_batch`, `library_list`, `graph_new`, `node_add`, `node_connect`,
  `node_param`, `package_open`, `package_save`, `bitmap_import`, `outputs_export`, `material_export`,
  `view_render`, `view_screenshot`, `ui_screenshot`, `ui_inspect`, `ui_menu_invoke`, `ui_input`, and
  **`agent_folders`**. **Two modes**: plain `mcp` follows the open window while *Preferences
  ▸ AI Agents ▸ Let AI agents use this window* is on (the CLI reads the window's
  `agent-connection.json`, so the client config holds no port/token; files are confined to the agent
  folders, default `Documents/ArtCraft/Agents/MaterialCraft`); `mcp --headless --read-root <dir>
  --write-root <dir>` runs without a window, and without roots has no file access. `--bridge <port>`
  is **deprecated** (`docs/control-protocol.md` “Set up MCP”).
- **The app's control table** adds 10 methods beyond the framework's transport
  (`crates/ui-egui/src/control.rs` `dispatch` + `handle_inner`): `command.run`, `command.list`,
  `session.inspect`, `ui.inspect`, `ui.menu.list`, `ui.menu.invoke`, `ui.set`, `ui.input`,
  `view.screenshot`, `ui.resize`; the framework supplies `auth`/`auth.challenge`, the
  `ui.click`/`focus`/`move`/`wheel`/`key`/`type`/`release`/`drop` input methods, `ui.dialog.*` and
  `ui.screenshot`. `ui.input` sends synthetic mouse/keyboard events frame by frame — the fallback
  when no command fits.

### Packages, Explorer, linked graphs

- **Native `.sbs`** — SBS XML with functions, pattern graphs, typed value ports, frames, comments,
  pins, parameters, and bitmaps/SVGs embedded or under an adjacent `resources/` directory
  (`crates/formats/src/sbs/`); saving writes XML plus resources atomically.
- **Native `.mcraft`** — a MaterialCraft Project ZIP holding exactly one root SBS (`package.sbs`)
  and `resources/`, no manifest and no private graph payload; cross-package references become
  `mcraft://<identity>!/…` inside the archive (`crates/formats/src/project.rs`). `file.save`/
  `saveAs`/`saveCopyAs` pick the container from the path; autosaves are `.mcraft`, kept as numbered
  versions (`crates/ui-egui/src/autosave_versions.rs`). Archives validate traversal, duplicate
  entries, symlinks and malformed data; limits are 100 000 entries, 256 MiB per member and 1 GiB of
  expanded bytes.
- **Several packages open at once** — `package.activate` switches without losing selection, views or
  undo; `package.close`/`closeAll` refuse modified packages unless `discard: true`; `file.saveAll`
  saves every modified package; `session.inspect.documents` lists each package's id, path,
  active/modified state and graphs (`crates/engine/src/{package_commands,save_all_commands,inspect}.rs`).
- **Explorer** — graph and folder trees, resources and context menus:
  `folder.create/rename/remove/attributes/properties`, `explorer.copy/paste/move`; empty folders
  persist as SBS groups; the root Resources name is reserved; copies retarget references between
  copied graphs. Enter/F2/Delete act on the hovered Explorer selection
  (`crates/engine/src/{folder_commands,explorer_clipboard_commands}.rs`,
  `crates/formats/tests/explorer_folders.rs`).
- **Linked graph instances** — `graph.instance.add {document, graph, at?}` instances a compatible
  graph from another open package (it must have an output); cycles are rejected and the target
  stores a file reference plus connector metadata, not a copy. `graph.instance.reference` resolves a
  source without editing; a missing source keeps cached connectors and reports a cook error
  (`crates/engine/src/{graph_instance_commands,linked_packages}.rs`).
- **Undo is configurable** — `session.history {undoLimit?}` sets retained steps per package,
  1–10 000, default 200; `edit.undo`/`redo` take `{document?}`; multi-command gestures merge into
  one undo entry (`crates/engine/src/{history_prefs,document_history_commands}.rs`).

### Nodes, functions, patterns, library

- **Primitive catalog — 29 entries**: 24 `Atomic nodes` + five `Graph items`
  (`crates/nodes/src/atomic/catalog.rs::defs()`; live split from `materialcraft-cli nodes`).
  Atomic: bitmap, blend, blur, channels shuffle, curve, directional blur/warp, distance, emboss,
  FX-Map (`fx_map`), gradient (dynamic), gradient map, grayscale conversion, HSL, levels, normal,
  pixel processor, sharpen, SVG, text, transformation 2D, uniform color, value processor, warp.
  Graph items: Dot (reroute), input color, input grayscale, input value, output. Repo docs count Dot
  as a primitive (25 + 4); the registry and CLI put it under Graph items (24 + 5).
- **Functions — 85 operations** (`crates/nodes/src/function/catalog.rs`): constants/variables by
  type, vectors/swizzles, samplers, casts, operators, logical/comparison, 18 math functions and
  control (`sequence`, `ifelse`, `while`, `passthrough`). Function graphs are package items with a
  flat operation menu, editable constants and a designated output node
  (`crates/core/src/function_graph.rs`, `crates/nodes/src/function/`).
- **Bundled SBS library — 549 packages, 954 functions, 869 entries.** Every `.sbs` under
  `assets/sbs` (or `MATERIALCRAFT_SBS_DIR`) loads once per process
  (`crates/engine/src/node_library.rs`); `library.functions` returns **954** function definitions
  and `library.tree` lists **869** addable entries across 14 top-level categories (Filters 197,
  Functions 184, Texture generators 154, Function nodes 84, MCF functions 47, Mesh-based generators
  43, Material filters 38, Spline & Path tools 36, PBR materials 26, 3D view 16, Values 9, Atomic
  nodes 28, Graph items 4, FxMap nodes 3 — the tree's UI grouping differs from the node catalog:
  Dot, comment, frame and pin sit under Graph items there). The converted `functions.sbs` holds
  **171 functions / 2 334 function nodes** (`crates/formats/tests/function_library.rs`). Discover
  with `library.functions`/`library.tree`; insert with `library.function.add` (default
  `sbs://functions.sbs`) or `library.add {entry}`. Function instances are capped at 8 levels /
  4 096 nodes per graph / 8 192 across expanded calls
  (`crates/engine/src/function_library.rs`, `crates/nodes/src/function/resolve_instances.rs`).
- **Patterns (FX-Map) — 4 kinds**: Quadrant (`paramset`), Switch (`markov2`), Iterate (`addnode`),
  Dot (`passthrough`), with iterative traversal, cycle detection and node/execution budgets
  (`crates/nodes/src/pattern/`, `crates/core/src/pattern_node_kind.rs`).
- **Graph editing** — wires, reroute dots, frames, comments, navigation pins, node enable/disable,
  base parameters (size, format, seed, tiling), duplicate/paste with or without links, align,
  rename, upstream/downstream selection, `graph.createFromSelection` and presets. Wires are
  first-class: click/Shift-click/Ctrl-click to select, Delete to remove, `X` to swap two, drag or
  double-click to insert a reroute dot, right-click wire menu (`graph.wire.insertDot`/`swap`/
  `delete`, `crates/engine/src/wire_cmds.rs`, `docs/wires-and-alpha.md`).
- **Exposed inputs and parameter functions** — `graph.exposed.add/set/delete` build typed inputs,
  `graph.exposed.prepare` previews without changing the graph; `graph.node.function`/`bind` attach
  an owned function or typed input driver to a parameter, `graph.node.reset` removes it; `graph.function.variables` suggests typed system
  variables; `session.environment` supplies time, UV tile and normal-format values without editing;
  `graph.context` edits physical size, pixel ratio and tiling
  (`crates/engine/src/{exposed_input,parameter_function,evaluation_environment,graph_property}_commands.rs`).
