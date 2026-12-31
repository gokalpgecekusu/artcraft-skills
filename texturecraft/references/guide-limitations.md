# texturecraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

Do not assign these:

- **No `.spp` reader.** Read-only Substance project import is a 0% feasibility track; `.tcraft` is
  the only project format (`ROADMAP.md`).
- **Color management is partial (~35%).** No OpenColorIO; the project form shows those settings
  disabled; project/display transforms remain open (`ROADMAP.md`).
- **Hardware ray tracing is not used.** Bake and path tracing run on compute shaders; wgpu's ray
  queries need `unsafe`, which the workspace forbids (`ROADMAP.md`).
- **Alembic HDF5 is unsupported (Ogawa only)**, animation reads the first sample, and large-save/
  recovery work remains open (`ROADMAP.md`).
- **Auto-rebake is a desktop/web Bake-mode behavior.** `bake.autoRebake` only records the setting;
  headless `bake`, MCP `bake` and the CLI `bake` make every map in one pass and never re-bake.
- **The live preview is app/control-channel only.** There is no MCP tool for `ui.bake.start`, and
  `bake.preview` reports `{active: false}` when no bake is running.
- **`textureSet.meshMap.import` is desktop-only and refused through `command_run`** because it takes
  host paths; import one image per map with `resource_import` + `textureSet.meshMap.set`.
- **`project.autosaves` / `project.autosave.discard` are refused through automation** (`command_run`,
  MCP and the control channel) because without `dir` they read the window's own autosave folder;
  run them in the app or through a trusted local `texturecraft-cli run`
  (`crates/automation/src/workspace.rs`).
- **Projects are not backward-compatible.** This build writes `format_version: 4`; older files load
  (v1 bent normals are dropped and the settings kept for a re-bake), newer files are refused
  (`crates/core/src/project.rs` `FORMAT_VERSION`, `crates/formats/src/project_file/mod.rs`). A
  project whose fields no longer parse opens with defaults and a recovery warning
  (`crates/formats/src/project_file/recovery.rs`).
- **Opening has a decompressed-size budget**: 8 GiB by default, raised with
  `ui.set {"prefs":{"project_open_limit_gib":16}}` (1 GiB minimum); per-entry caps and the overlap
  check still apply (`crates/formats/src/project_file/project_open_limit.rs`). Save is parallel on
  native targets with a cores/RAM budget (`crates/formats/src/project_file/entries.rs`).
- **Only 21 of 64 menu items are headless-reachable** (`docs/parity.md` Headless column: 21 yes,
  39 no — 33 window-only, 5 OS-only, 1 engine-gap — 4 partial). Window-only actions (layout, mode
  switches, dialogs) need `ui.*` on the control channel; Save and Reduce File Size is not
  implemented at all (`ui.saveReduced`).
- **The `--bridge` MCP mode is deprecated**; use the open-window link or `--headless` with roots.
- **Agent sessions are confined.** In the open window an agent may open/save only in the agent
  folders, cannot `ui.set` preferences, cannot invoke library-writing commands or menu items, and
  cannot replace/close a project with unsaved changes (`docs/control-protocol.md` §Agents in the
  open window).
- **Pen tilt is not exposed**, and translations have had no native-speaker review
  (`ROADMAP.md` Languages: native review pending for every catalog).
- **Sheen and anisotropy do not export through USD** (UsdPreviewSurface has no such inputs; GLB and
  OpenPBR maps carry them); standard-surface MaterialX inputs remain open (`ROADMAP.md`).
- **`ui.set`'s `prefs` object replaces the whole prefs object** — omitted fields take their
  defaults, so send every pref you need to keep (`crates/ui-egui/src/state.rs`).
