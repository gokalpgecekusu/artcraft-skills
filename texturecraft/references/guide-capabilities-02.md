# texturecraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Files, viewport and interface

- **Open/import 12 mesh formats** — glTF/GLB, FBX (binary+ASCII), COLLADA, USD, Alembic, OBJ, PLY,
  STL (`crates/formats/src/mesh_import/mod.rs` `MESH_EXTENSIONS`); UVs are generated when missing and
  can be rebuilt and persisted. **`file.changeMesh`** moves a project onto another mesh keeping
  layers (`crates/engine/src/file_cmds.rs`); `mesh_reimport` re-projects paint with
  `preserveStrokes: true`. **Project templates** (`project.templates`, `project.template.save`),
  `.tcraft` single-file projects, autosave and a data folder for presets/brushes/templates.
  **Autosave copies**: `project.autosaves {dir?}` lists the copies in a folder, newest first, each
  with the saved project it was made from and whether it may hold work that file lacks;
  `project.autosave.discard {path, dir?, ifVersion?}` deletes one copy and its record
  (`crates/engine/src/autosave_cmds.rs`). Both work with no project open, but automation clients are
  refused them — use the app or a trusted local `texturecraft-cli run`.
  **Resource updater**: `resource.status`/`update`/`relink`/`export`/`rename`
  (`crates/engine/src/resource_update_cmds.rs`); **PBR folder/ZIP import**
  (`file.importPbrFolder`/`file.scanPbrFolder`).
- **Viewport**: PBR with IBL, ACES/linear tone mapping, depth of field, displacement, 4× MSAA + idle
  temporal accumulation, channel/mesh-map/mask/UV-checker views, **free or constrained rotation**,
  front/back/left/right/top/bottom views, **camera bookmarks** (`camera.bookmark1`…`9`; no default
  shortcut — assign one in Settings › Shortcuts) plus next/previous camera,
  `viewport.frameSelection`, saved cameras (also imported from glTF/FBX/COLLADA/USD), a draggable
  3D/2D divider, and **Rendering mode (F10)** — a progressive path tracer on GPU compute or CPU with
  environment importance sampling and an edge-aware denoiser. The drag-zoom axis is a preference:
  `ui.set` `prefs.zoom_axis` is `"vertical"` (default) or `"horizontal"` for the 3D view's zoom drag
  and both views' Zoom button (`crates/ui-egui/src/zoom_axis.rs`, `crates/ui-egui/src/state.rs`).
- **Interface**: dockable/tabbed/floating panels with saved layouts, **11 UI languages** (en, fr,
  de, es, pt-BR, it, ru, ja, zh-Hans, ko, ar; `crates/ui-egui/src/i18n.rs` `COUNT = 11`), four
  brightness levels, seven accents, a Settings window, undo history and log panels, a Shortcuts
  page that records keyboard, mouse-button and modifier combinations per action, and the web
  build (`apps/texturecraft-web`). Dropping images into the window opens Import Resources.
