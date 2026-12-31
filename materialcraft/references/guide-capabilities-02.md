# materialcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Cook, export, portable materials

- **Cook** (`graph.cook`, `material.cook`, `cook`, `command.run`) with per-node timings and errors, a
  content-addressed cache across all cores, scheduling only downstream nodes, and cancellation of
  stale cooks (`crates/eval/src/cache.rs`, `crates/engine/src/preview_cook.rs`). Cook-worker panics
  are caught; the desktop UI cooks on a worker thread and keeps drawing the last results.
- **Map export** — `outputs.export`/`file.export` cooks at full size and writes selected outputs:
  **7 formats** — PNG, JPEG, TGA, BMP, WebP, EXR, HDR — at **8/16/32 bit** (`EXPORT_FORMATS`;
  `encode` in `crates/formats/src/image.rs`; 16-bit is PNG, EXR/HDR float). TIFF is **import-only**.
  `size` is the larger side or `[width, height]` (powers of two, clamped 1..8192; proportions kept
  for the larger-side form); `outputs` picks identifiers; `colorSpaces` maps them to `srgb`,
  `linear` or `raw`; `normalFormat` is `opengl` or `directx`; colliding and pre-existing names are
  rejected (`crates/engine/src/{export_request,export_size,color_space,file_cmds}.rs`).
- **MaterialX OpenPBR export** — `export --profile materialx` (or `file.export` with
  `profile: "materialx"`) bakes the graph and writes `material.mtlx` plus textures, honouring
  `displacementScale` and the source normal convention; it refuses when no selected output maps to
  OpenPBR (`crates/engine/src/material_bake.rs`, `craft-materialx`).
- **Portable materials `.mcmat` — version 3, procedural.** `publish <project.sbs|project.mcraft>
  <out.mcmat> --graph <path|index>` (also `file.exportMaterial` in the app and `material.export` over
  MCP/JSON-lines) copies the selected material graph, its reachable graph/function dependencies and
  resources into a ZIP: `material.json` `{"version":3}`, DEFLATE `source.sbs`, and `resources/`.
  **No cooked maps** — a consumer re-cooks at its own resolution, values and input images. `info`
  prints the published interface; `cook`/`export`/`render` accept a `.mcmat` directly. v1/v2
  archives are rejected — republish from the authoring project
  (`crates/formats/src/material/{archive,snapshot_builder}.rs`, `docs/control-protocol.md` “MCMAT”).
  `file.sendToTextureCraft` remains an app command.
- **Bitmap and vector import** — 16 bitmap extensions (DDS, WebP, GIF, HDR, EXR, JPEG/JIF/JPE, PGM,
  PNG, TIFF, TGA/TARGA, BMP) plus SVG (`BITMAP_EXTENSIONS`, `VECTOR_EXTENSIONS`;
  `crates/formats/src/image.rs`, DDS in `crates/formats/src/dds_image.rs`). GIF takes its first
  frame, DDS its first surface at the largest mip. Import creates a resource; dragging it onto the
  canvas creates the matching bitmap or SVG node. Mesh files (`obj`, `glb`, `gltf`) load only into
  the 3D view's `custom` scene (`crates/formats/src/mesh.rs`).
- **Render for review** — `render --size 1024x1024 --view 3d --scene material_ball` writes a PNG
  with no GPU, or `--view 2d --node <id>` renders one node; `--hq` is a beauty render (finer
  displaced mesh, ray-traced AO, shadowed key light, 3×3 supersampling) and `--displacement` sets
  its depth in scene radii. Headless/MCP renders are capped at 2048 px a side; local CLI renders at
  4096 (`crates/automation/src/{render_options,budgets}.rs`).
- **3D view** — **13 scenes** (`cube` … `torus`, plus `custom` after `view.3d.loadMesh`; the scene
  list and library/format tables are in `references/library.md`), 4 environments (`studio`,
  `sunset`, `overcast`, `night`),
  **two point lights plus ambient**, 9 shaders (`openPbr`, `blinn`, `lambert`, `meshInfo`,
  `metallicRoughness`, `metallicRoughnessCoated`, `metallicRoughnessSss`, `specularGlossiness`,
  `unlit`), tessellation/parallax height, AO rays, shadows, transparency, alpha view, DirectX
  normal maps, viewpoints, saved state and OBJ geometry export. Exposure/rotation,
  `heightScale`/`heightLevel`, and `view.3d.assign`/`outputs`/`clear` map image outputs to PBR
  channels (`crates/engine/src/{view_cmds,view3d_commands,material_preview_commands}.rs`,
  `crates/geom/src/view/{view3d,shader}.rs`). **CPU only**: the height output subdivides the mesh
  and moves vertices along normals (`crates/render/src/preview.rs`) — real geometry, no GPU
  tessellation.
- **2D view and Levels** — `view.2d` shows any node/port, channel (rgba/r/g/b/a), tiling,
  checkerboard, histogram with selection, UV overlay, pixel sampler and background image. The Levels
  node has a histogram editor with range handles and a transfer curve (`docs/levels-editor.md`,
  `crates/ui-egui/src/levels_editor.rs`).
- **Templates, locales, shell** — 3 templates, `empty`, `pbr`, `atomics`
  (`crates/engine/src/samples.rs`); 2 locales, English and Arabic RTL (`crates/ui-egui/src/i18n.rs`);
  eight dockable panels (Graph, Explorer, Library, 3D, 2D, Properties, Console, History), Home,
  preferences (including node-creation shortcuts), an AI Agents page and Help → Check for updates…
  (`crates/ui-egui/src/docking.rs`, `crates/ui-egui/src/menus.rs`,
  `crates/ui-egui/src/shortcuts_list.rs`, `crates/ui-egui/src/preference/`).
