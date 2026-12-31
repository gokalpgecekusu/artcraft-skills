# materialcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

Do not claim any of these:

- **No GPU renderer** — the 3D view is CPU-only (BVH ray casts, CPU displacement); no GPU
  tessellation, no path tracer, and large/fine views cost tens of milliseconds a frame
  (`docs/gaps.md` #2).
- **No mesh-map baker inside the app** — MaterialCraft does not derive curvature, AO or position
  maps from a mesh. Bundled mesh-based generator graphs take those maps as image inputs (bind input
  previews, e.g. baked in TextureCraft); without them they cook empty masks.
- **SBS import is not lossless for arbitrary files**: some native parameter variants and
  package/editor metadata are unsupported and reported as warnings; missing nodes stay as
  placeholders (`docs/atomic-workflow.md` “Current limits”).
- **Reference parity is unverified** — 494 exact cases out of 546 measured roots; reference reopen,
  arbitrary SBS interoperability and numerical parity (pattern shapes, blending, sampling, random
  sequences) are not established (`ROADMAP.md`, `docs/gaps.md`). Corrected SBS conventions can
  change renders of documents authored against earlier behavior; keep originals.
- **`.mcmat` is version 3 only** — v1/v2 archives are rejected, and v3 carries no cooked maps, so a
  consumer must know how to re-cook the embedded `source.sbs` (TextureCraft is the intended
  consumer).
- **Export is narrower than import**: TIFF, DDS, GIF and PGM are import-only; the Export window
  lists DDS as planned (`crates/ui-egui/src/export/export_format.rs`).
- **No visibility conditions** on graph inputs; **one graph in the canvas at a time** (packages
  switch, graphs do not tab), no minimap. The Shortcuts list is read-only; only node-creation keys
  are remappable in Preferences ▸ Shortcuts (`docs/gaps.md` #6/#9,
  `crates/ui-egui/src/preference/shortcuts_page.rs`).
- **Text renders the built-in stroke font**; external font references load as resources but the
  Text cook does not rasterize them and errors. SVG supports vector geometry only — no external
  images or fonts (`docs/architecture.md`, `crates/nodes/src/atomic/text.rs`).
- **The Explorer's dependency tools are incomplete**: `Link ▸ Bitmap/Vector graphics`,
  `Export with dependencies…` and `Dependency manager…` are disabled menu rows; `Export material…`,
  `Send to TextureCraft`, `Open dependencies`, `Export outputs`, `Compute outputs` and
  `Show in folder…` work (`crates/ui-egui/src/menus.rs` `EXPLORER_*`).
- **Function authoring is SBS-graph-bound**: reusable functions come from SBS graphs rather than a
  separate function-library editor; library aliases are read-only save destinations, an edited
  library must be saved to a local path, and redistribution rights for the converted standard
  library are not established (`ROADMAP.md`).
- **`ui.screenshot` may time out**: `docs/gaps.md` #7 reports the window-capture callback never
  firing on its test machine (not retested here); `view.screenshot` is the safer capture.
- **Doc drift to ignore**: `docs/atomic-workflow.md` says `.mcraft` support was removed and `.mcmat`
  uses manifest version 2 (both wrong); `ROADMAP.md` and `docs/node-catalog-parity.md` count 25
  primitives + 4 items (registry/CLI: 24 + 5); export help says sizes start at 16 (code clamps
  1..8192); `docs/gaps.md` still says English only, 227 nodes and no signed release;
  `docs/file-format-parity.md` describes `.mcmat` as cooked maps plus a manifest. Code wins.
- **Programmatic calls never open dialogs**: every command runs with defaults; only
  `ui.menu.invoke` behaves like a menu click (and errors while a dialog or prompt is open). Headless
  `command.run` refuses **every** `file.*` command and any host path; use the file tools
  (`package_open`, `package_save`, `bitmap_import`, `outputs_export`, `material_export`).
