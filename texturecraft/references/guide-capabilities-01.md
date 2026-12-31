# texturecraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

**Counts**: engine ids **257**; menu items **63/64** live; control methods **16** (plus
`agent.folders`); MCP tools **23**; CLI **10** subcommands; serve **17** methods; channels **72**
(21 shaded); generator kinds **16**; procedurals **43**; filters **47**; export presets **17**;
texture formats **11**; UI languages **11**; project `format_version` **4**; 24 smart masks; 72
procedural + 21 smart materials; 6 environments; 67 brush alphas; 32 blend modes; 10 baked maps;
12 mesh import / 5 mesh export formats; 9 built-in meshes; brush presets **17**.

### One command registry, five surfaces

- **Engine registry: 257 unique command ids** (every `cmd!`/`query!` registration with a string id
  across `crates/engine/src`, tests excluded; `texturecraft-cli commands [--filter] [--json]` prints
  the live set for the build in front of you). Read `references/automation-surfaces.md` when you need
  exact method/tool/flag names or the per-family command split. Menu parity: **63/64 live**; the only
  missing item is File › More Save Options › Save and Reduce File Size (`ui.saveReduced`,
  `docs/parity.md`).
- **CLI** `texturecraft-cli` — **10 subcommands** (`apps/texturecraft-cli/src/args.rs`): `info`,
  `commands [--filter] [--json]`, `run <input> <command-id> [params-json] [-o out] [--in-place]`,
  `batch <script.json> [--in-place]`, `bake <input> [-o out] [--resolution] [--maps] [--in-place]`,
  `export <input> <dir> [--preset --format --padding --size]`, `render <input> <out.png> [--size
  --view 3d|2d|uv --camera --yaw --pitch --samples --bounces --cpu]`, `new <input> <out.tcraft>
  [--resolution] [--sample]`, `mcp [--headless --when-closed launch|headless|error --read-root
  --write-root]`, `serve [--port --read-root --write-root]`. clap-based; global flags
  `--no-prefs`, `--data-folder`, `--threads`, `--reserved-cores`, `--ram-percent`,
  `--open-limit-gib`, `--cache-budget-mib`, `--undo-steps`, `--gpu-raytracing`. Read-root aliases:
  `--automation-read-root` / `--automation-write-root`.
- **Control channel** — `TextureCraft --control <port>`, loopback TCP, one JSON object per line,
  8 MiB request cap. **Token-authenticated**: the first request on every connection must be
  `{"id":0,"method":"auth","params":{"token":"…"}}`; the token is `TEXTURECRAFT_CONTROL_TOKEN`
  (16–1024 printable ASCII characters) or a fresh random 256-bit token the app writes to
  `<temp>/texturecraft-control-<port>.token` (owner-only) and prints to stderr. One auth attempt,
  10 s deadline, 16 connections, 600 s idle (`docs/control-protocol.md`,
  `crates/automation/src/security.rs`, `apps/texturecraft/src/control_server.rs`). **16 methods**
  (`crates/ui-egui/src/control.rs`): `ping`, `command.run`, `command.list`, `session.inspect`,
  `ui.inspect`, `ui.menu.list`, `ui.menu.invoke`, `ui.reset`, `ui.bake.start`, `ui.bake.cancel`,
  `ui.set` (layout/dock/prefs/keymap), `viewport.screenshot {view: 3d|2d}`, `ui.screenshot`,
  `ui.resize` (640–7680 points), `debug.paintTest {from,to,frames}`, `debug.frames` (frame timing
  with `strokeEnd`). The open-window agent link adds `agent.folders` (agent scope only), so a
  desktop agent can reach **17**. Scripted runs set `TEXTURECRAFT_NO_PREFS` to start from defaults.
- **MCP server** `texturecraft-cli mcp` — **23 tools** (`crates/automation/src/server.rs`): `session_inspect`, `command_list`, `command_run`, `command_batch`
  (stops at first error, ≤256 steps), `project_new` (9 built-in meshes incl. `udim_plane`, plus
  `template`), `project_open`, `project_save`, `mesh_import`/`mesh_reimport`/`mesh_export`,
  `bake_mesh_add` (high poly + cage), `resource_import`, `material_save`/`material_load` (`.tcmat`,
  MaterialCraft `.mcmat`/`.mcraft`), `textures_export`, `bake`, `paint_stroke`, `viewport_render`
  (PNG, optional path-traced `samples` 1–16384), window-only `viewport_screenshot`/`ui_screenshot`/
  `ui_inspect`/`ui_menu_invoke`, and **`agent_folders`** (`{read_folder, write_folder, confined}`).
  **Three routing modes**: plain `mcp` follows the open window while agents may use it (found via
  `agent-connection.json`, no port/token in client config); `--headless` runs an in-process session
  and **requires both roots**; plain `mcp` needs them too whenever no window is usable (the suite
  AI-MCP flag relaxes only that plain case); `--bridge <port>` drives a `--control` app but is
  **deprecated** — use the open-window link or `--headless` with roots instead. `--when-closed
  launch|headless|error` decides what happens while the app is closed. **No MCP tool starts the live
  preview bake**; use the control channel for `ui.bake.start`.
- **Headless JSON-lines server** `texturecraft-cli serve` — **17 methods**
  (`crates/automation/src/rpc.rs`): `ping`, `methods`, `session.inspect`,
  `command.list`, `command.run`, `command.batch`, `project.open`, `project.save`, `mesh.import`,
  `mesh.reimport`, `mesh.export`, `bake.mesh.add`, `resource.import`, `material.save`,
  `material.load`, `textures.export`, `render`.

### Painting, layers and materials

- **Paint on the 3D mesh or the 2D UV view**: brush (size/flow/spacing/hardness/angle, jitters,
  tangent or camera alignment, backface culling, lazy mouse, X/Y/Z mirror + radial symmetry with a
  movable plane and angle span, pen pressure), eraser, **projection with image stencils**, polygon
  fill (triangle/source polygon/UV island/mesh, box hit test, 2D points/boxes), **path and lasso
  fill**, **particle brush**, smudge, clone (V + click sets source; `tool.clone.relative` keeps the
  source offset across strokes, `tool.clone.absolute` starts each stroke at the selected source),
  colour picker, Shift+click straight lines (Ctrl+Shift snaps to 15°), **quick mask**
  (`viewport.quickMask.toggleEdit` starts one if needed and toggles editing, `viewport.quickMask.clear`
  discards it and disables the mask), **geometry decals** and **text**
  (`docs/features.md` §Paint in 3D). **67 procedural brush alphas** (31 shapes + 36 glyphs,
  `crates/paint/src/alphas.rs`) and **17 built-in brush presets** plus a user `.tcbrush` library
  (`crates/paint/src/presets.rs`, `crates/engine/src/brush_preset_cmds.rs`).
- **Layer stack**: paint, fill, folder and **instance** layers; **32 blend modes per channel** with
  per-channel opacity (`crates/core/src/blend.rs`); white/black/painted/bitmap masks, **mask with
  height**, smart masks, generators, **solo layer** (`view.solo`, view-only), **pick the layer under
  the cursor** (`layer.pickAt`, `layer.layersAt`), multi-row selection, **flatten folder/all
  instances**, **copy/paste mask** (`mask.copy`/`mask.paste`), **47 library filters**
  (`crates/engine/src/filter_lib.rs` `FILTERS`: adjustments, blur/sharpen, bevel, glow, edge
  detect, warps, mosaic, baked lighting, material finishes); **levels** on a live histogram;
  **effect.set** swaps a filter's type in place; effect move up/down and
  `effect.filter.restoreDefaults`; **24 smart masks** (`crates/engine/src/smart_masks.rs`).
  **Anchor points** and generator micro-detail; `mask.export` writes a 16-bit grayscale PNG.
- **Channels**: **72** per texture set — **21 the shader reads** (the PBR metallic/roughness and
  specular/glossiness set plus clear coat, sheen, anisotropy, subsurface and transmission), 19
  stored/exported material channels (base weight through transmissive, including IOR, displacement
  and a blending mask) and **User0–User31** (`crates/core/src/channel.rs` `Channel::ALL`,
  `SHADED_COUNT` 21). `textureSet.channels {add,remove,allSets}` edits them,
  `textureSet.channel.format` sets the composite format, `textureSet.resolution` resizes to
  128–8192 px (square or with a height).
- **Bundled library**: **72 procedural materials and 21 smart materials** (93 shelf entries), **24
  smart masks**, **43 procedurals**, **6 procedural environments** plus imported HDR/EXR panoramas
  (`crates/engine/src/materials.rs` `MATERIALS`, `crates/core/src/layer.rs` `ProceduralKind::ALL`,
  `crates/core/src/project.rs` `ENVIRONMENTS`). **16 generator kinds** (`GeneratorKind::ALL`:
  edge wear, dirt, thin areas, curvature, AO, position, direction, exposed glass fibres, world-space
  normals, 3D distance, 3D linear gradient, UV border distance, grayscale conversion, dripping rust,
  UV random colour, UV checker). User smart materials (`.tcmat`) and smart masks (`.tcmask`) are
  saved from the layer menu; MaterialCraft `.mcmat`/`.mcraft` load as linked fill layers.

### Bake and export

- **Bake mesh maps** — **10 baked maps** (normal, world-space normal, ID, ambient occlusion,
  curvature, position, thickness, height, bent normal, opacity;
  `crates/core/src/bake/baked_map.rs` `BakedMap::ALL`). GPU ray tracing (~12× the CPU path per the
  repo) or all CPU cores; high-poly meshes with cage, frontal/rear distances, average normals,
  match by mesh name, **automatic fitted cages**; 2D cage and skew paint (`bake.cage.paint`/
  `bake.cage.reset`, `bake.skew.*`); mesh maps can be baked or imported as images
  (`textureSet.meshMap.set`). Bent normals bake in tangent space (format 3+).
- **Auto-rebake (app-side only)**: `bake.autoRebake {ts?, map}` records one map per set;
  while the desktop or web app is in Bake mode an out-of-date map re-bakes in the background once
  its inputs settle (`crates/engine/src/bake/auto_rebake.rs`, `docs/control-protocol.md`). The
  headless CLI/MCP never re-bake by themselves — call `bake.run`. **`bake.log`** returns the Baking
  Log map by map, high-poly load states and name matching (`crates/engine/src/bake_log_cmds.rs`);
  each set reports `outOfDate` per map. **`bake.sync`** shares a settings group across sets and
  **`bake.copy`** copies settings/checked maps (`crates/engine/src/bake/sync_command.rs`).
- **Live bake preview (app/control channel only)**: `ui.bake.start {ts?}` opens Bake mode and bakes
  the selected sets in the background, one map at a time, showing each finished map raw on the
  model (`crates/engine/src/bake/streamed_bake.rs`, `crates/engine/src/bake_preview.rs`);
  `bake.preview {show?: follow|material|map:<id>}` reads or pins what the view shows; `ui.bake.cancel`
  stops; painting is refused while a preview shows; each set's bake is one undo step.
- **Per-set bake settings**: `bake.settings` reads/edits the nested per-map `BakeSettings` with
  `model`, `patch`, `preserveEnabled` and flat parameters; `bake.run` takes the same plus `ts`/`cpu`
  and returns `{baked, tracer}`; `bake.tile.set` excludes one UV tile and `session.inspect` reports
  each tile's `bakeEnabled` (`crates/engine/src/bake/mesh_map_command.rs`,
  `crates/engine/src/bake/tile_command.rs`). Target several sets with `ts: [indices]`; add
  `exactTargets: true` to edit only those sets without propagating to sync partners (a distance-unit
  change then clamps each set's omitted distances to fit), `outputSizeLinked: false` to unlock height
  from width per set, `positionOneAxis` for the position map's axis, and `invertMaps: true` to flip
  each target's checked maps.
  **Batch mesh-map import**: `textureSet.meshMap.import {files:[{path,map?}]}` places many images
  by file name (`Body_ao.png`, `Body_ao.1001.png`) into their set and slot, within the “Max RAM for
  file work” budget, and lists `assigned`/`unmatched`
  (`crates/engine/src/meshmap_import_cmds.rs`, `crates/engine/src/meshmap_file_name.rs`); it takes
  host paths, so `command_run` refuses it — use `resource_import` + `textureSet.meshMap.set` through
  MCP.
- **Export presets**: **17 built-ins** — default `Document channels + Normal + AO (No Alpha)`,
  glTF PBR, Unreal (Packed), Unity HDRP/Standard/URP, USD Preview Surface, Blender, Godot 4 (ORM),
  OpenPBR, Unreal Subsurface, glTF Specular Glossiness (archived), Redshift, Roblox, Sketchfab,
  Separate maps and Mesh maps — plus user output templates (per-channel packing, converted maps,
  JSON shareable) (`crates/formats/src/presets.rs`). **11 texture formats**: PNG, JPEG, JNG, PGM,
  TGA, TIFF, BMP, WEBP, PSD, EXR, HDR with per-format depth (TIFF 8/16/32, PNG/PGM/PSD 8/16, EXR
  16/32 float, HDR 32, the rest 8), UV padding, size override, OpenGL/DirectX normals and `$udim`
  tiles (`crates/formats/src/export/mod.rs`). Desktop export can also write a companion **USD
  asset** and **OpenPBR MaterialX** document; mesh export is OBJ (+MTL/maps), textured GLB or USD —
  **5 formats** (`crates/engine/src/file_cmds.rs` `MESH_EXPORT_FORMATS`).
