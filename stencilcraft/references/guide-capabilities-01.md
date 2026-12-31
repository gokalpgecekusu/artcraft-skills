# stencilcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

### Engine and automation surfaces

- **195 engine commands**: `Command` in `crates/engine/src/lib.rs` (110 ids) plus untagged `DocumentCommand`, `ProductionCommand` and `HardwareCommand` in
  `crates/engine/src/{document,production,hardware}.rs` (62 + 18 + 5 unique ids). They are JSON-tagged `{"command":"<id>","params":{...}}`; every edit is one undo step
  (`edit.undo`/`edit.redo`), queries change nothing, locked shapes/layers refuse edits. Coverage: shapes, transforms, Pathfinder/booleans, align/distribute,
  replicate/offset/nest, knife/eraser, bridges, path editing, groups/layers/operations/pages/guides/grid/snap/selection/clipboard, generators and effects (`generate.*`,
  warp/lattice/perforate/wavy/rhinestone/puzzle/popup/weed/registration/object-on-path…), images (place, trace, trace-colours, cleanup, rectify), live text (9 `text.*`
  ids), cut-production (`shapes.slice/weld/attach/detach/flatten/unflatten/combine/uncombine/create-sticker/set-production/set-stroke-width/move-to-mat`,
  `shape.contour/set-combine`, `production.machines/mats/job/print-sheet`) and hardware (`hardware.devices/bluetooth_devices/bluetooth_classic_devices/status/cut`). Full
  id list: `references/automation.md`.
- **MCP stdio server (`stencilcraft-cli mcp`)**: newline-delimited JSON-RPC 2.0 (protocol `2025-03-26`; `initialize`, `ping`, `tools/list`, `tools/call`); notifications
  get no reply, oversized lines/batches are rejected before dispatch (`crates/mcp/src/lib.rs`); legacy JSON-lines requests are also accepted on stdio. **134 tools** =
  **17 base tools** (`doc_open`, `doc_save`, `doc_summary`, `kerf_apply`, `export_svg`, `export_dxf`, `export_gcode`, `tile_run`, `tile_preview`, `machines_list`,
  `machine_capabilities`, `machine_dry_run`, `import_file`, `export_pdf`, `export_image`, `export_print_sheet`, `command_execute`) + **117 dedicated wrappers**
  (`ENGINE_TOOLS`). The other **78** commands (e.g. `operation.*`, `layer.add-members`, `image.adjust`, `image.trace-colours`, `text.replace-all`, `path.reverse`) have
  **no dedicated MCP tool**: run them via `command_execute {command, params}` (or legacy `command.execute`) or CLI `run --command JSON`. Tool arguments are the command's
  `params` object.
- **Desktop control channel (`stencilcraft --control PORT`)**: TCP JSON lines on `127.0.0.1:PORT`, loopback only, **no authentication/token** (trusted machine only).
  Accepts MCP JSON-RPC and the legacy envelope; each request queues to the UI thread and runs against the visible document (undoable, repaints). Plain `mcp` is headless;
  `mcp --control PORT` forwards every tool call to that socket. Requests answer between frames; if the window draws no frames (locked/minimized/covered) they fail after
  10 s with "the window is not drawing frames…", while `app.screenshot` falls back to a headless 96 dpi render of the last drawn document (`{path, size, source:"render", dpi:96}`). Four window-only legacy methods exist: `app.screenshot {path}`, `app.select {ids}`, `app.view {kerf_preview?, theme?}`, `ui.find {name, role?, within?, index?}`. Standalone `hardware.*` requests run on the connection thread after a snapshot; hardware inside a JSON-RPC batch is refused; Nightly builds refuse
  `--control`.
- **Legacy JSON-lines methods**: `doc.*`, `kerf.apply`, `export.{svg,dxf,gcode,pdf,image,print-sheet}`, `tile.{run,preview}`, `import.file`, `machines.list`,
  `machine.{capabilities,dry_run}`, `command.execute`, plus every command id with a dedicated wrapper. Unknown methods return `{"ok":false,"error":"unknown method: …"}`;
  malformed JSON returns `id:null`.
- **CLI `stencilcraft-cli` — 12 verbs**: `run`, `tile-preview`, `import-svg`, `import`, `trace`, `trace-image`, `print-cut`, `mcp`, `machines`, `devices`, `cut`,
  `make-starter` (plus `help`, `--version`). There is **no `commands` verb**; discover commands from `docs/mcp.md`, MCP `tools/list` or source. `run --in FILE [--command
  JSON]… [--apply-kerf MM] [--kerf-join miter|round|bevel] [--kerf-limit N] [--tile-sheet WxH] [--overlap MM] [--tile-prefix P] [--tile-marks] [--tile-bounds
  page|artwork] --export OUT` chooses export format by extension (unknown extension → SVG + `.svg`). `import`/`import-svg` write `.stencilcraft`; `trace`/`trace-image`
  trace rasters; `cut` validates/encodes a job (**dry run unless `--device DEV`**; `--out FILE` writes bytes only); `print-cut` writes a registration sheet;
  `machines`/`devices` inspect catalog/USB; `mcp [--control PORT]`. Full flags: `references/automation.md`.
- **Hardware safety**: `hardware.cut {…, send?: false}` validates the visible document and only physically submits with `send: true`; `cut --device DEV` is the only CLI
  hardware path. `hardware.devices/bluetooth_devices/bluetooth_classic_devices/status` never move a cutter. Never send from an agent without explicit user instruction;
  "sent bytes" is not proof the cut completed.

### Document, editing and formats

- **Native `.stencilcraft`**: pretty-printed JSON with `"stencilcraft":{"name": "stencilcraft","version":2}`; **v2 is the only supported version** (older/newer rejected).
  Stores board, kerf (`width_mm`, `apply_to_exports`), layers, operations, shapes (path + optional `text` + production fields), groups, pages, guides, grid/snap and
  embedded placed images; millimetres, canvas y down. Shared schema/document crates live in `craft-libs` at the pinned revision in `Cargo.toml`. Malformed input yields
  calm errors (no panics in shipped code). Desktop autosaves recovery snapshots every 30 s and has a local design library (`crates/doc/src/{recovery,library}.rs`), both
  desktop FS helpers, not engine commands.
- **Import**: SVG/SVGZ (paths, common basic shapes, groups, transforms, physical units/viewBox/preserveAspectRatio, local `<use>`/`<symbol>`, CSS subset incl. selectors/
  combinators/`:not`/child/sibling, `clip-path` via booleans, stroke colours → `Line #rrggbb` layers; text, masks, filters, `@media`, external refs and other CSS skipped
  with warnings or refused by strict import), DXF (LINE, LWPOLYLINE/bulges, POLYLINE, CIRCLE, ARC, ELLIPSE, SPLINE…; normalized to extents), PDF (vector paths from one
  page; fills/text/images/symbols dropped), EPS/PS and Illustrator `.ai` vector paths, rasters PNG/JPEG (incl. JPEG-LS)/BMP/GIF/TIFF/WebP placed to trace (HEIC/HEIF
  refused). Silhouette Studio `.studio` (v2)/`.studio3` (v3) import is **read-only and lossy**: page size and page-coordinate outlines, line colours → layers;
  groups/live-text parameters/fill colours dropped; protected/encrypted designs rejected; no writer; GSD/GSP/CDR unsupported.
- **Export**: production SVG/SVGZ (one layer per operation, cut/engrave classes/colours, mm viewBox; `export.svg {artwork:true}`/desktop Artwork SVG keeps visual strokes
  and unassigned paths), DXF R2000 ASCII (LWPOLYLINE, `$INSUNITS=mm`, red cut/blue engrave layers, Y reflected), G-code (`G21`/`G90`, feed/power/engrave
  power/passes/ramp, `M4` dynamic/`M3` constant, per-operation overrides, unsupported operations skipped with warnings), PDF (board-sized vector page, cut red/engrave
  blue, images embedded), PNG/JPEG at chosen dpi (white sheet, images, red/blue paths; dpi 1–4800, 64 Mpx cap). Also tiled SVG sheets (`PREFIX-00.svg`, ≤4096 sheets,
  optional marks, page/artwork bounds), one-page tile preview, Print & Cut print sheets (PDF/PNG with marks/bleed) and a printable three-mark registration sheet
  (`print-cut`).
- **Kerf and tiling**: kerf offsets every closed contour by kerf/2 (outer grow, counters shrink by nesting parity), joins `miter`/`round`/`bevel`, miter limit default 4,
  open contours/engrave untouched; thin features close instead of inverting and holes narrower than the kerf stay on their drawn line (`crates/kerf`). Stored on the
  document (`kerf.set`/`kerf.apply`; positive width enables exports) or per Cut operation (`settings.kerf_mm`); CLI `--apply-kerf MM` applies for one run. Tiling clips
  per sheet with overlap, skips empty sheets, caps at 4096; page scope warns about shapes past the page edge, `artwork` scope tiles visible artwork bounds; tiles are not
  re-joined and marks are manual alignment only.
- **Desktop editor**: one window, up to 32 document tabs (own undo/selection/view; `doc_tabs.rs`); pan/zoom (Fit F, Center C), zoom presets, rotate page; click/box/lasso
  selection; drag-to-create shapes and line/polyline/curve/arc/freehand/smooth freehand/knife/eraser tools; node editing/Points panel; Geometry/Operations/Profiles
  panels; bulk operations; Pathfinder, align/distribute, Transform panel/Again/Each, replicate, Offset (join/weld), Nesting (bounding-box/voxel), Warp/Lattice/Free
  Distort and Effects (rhinestone, fill, punch, puzzle, popup, weed, registration, perforate, wavy, object-on-path, bridges); live Text tool (font picker, built-in
  "StencilCraft Single Line", spacing, kerning, vertical, weld, curve/on-path, letter nudges, monogram), Edit Selected Text, Find & Replace, Spelling; image place/import,
  Trace panel, upload cleanup (erase colour/brush, reduce colours, despeckle, smooth, adjust); guides/grid/snap; layer lock/hide/rename/reorder, guide layers; Print & Cut
  sheet/preview/panel; Make/Send screens (model, mat, material, tool, holder, passes, mirror, force/speed, USB/BLE/Classic discovery and validation); kerf preview; G-code
  Preview; Actions recorder; graphic styles/swatches; Home/New Document presets and 25 templates (9 `wizard` + 16 `starter` ids from `templates.list`; list in
  `references/formats-and-machines.md`).
- **Live text and raster trace**: text stores laid-out outlines in `path` plus editable `text` parameters in the v2 file; fonts are system-installed families or an
  explicit TTF/OTF/TTC `file` (`text.fonts`; built-in single-line font drawn in code). `text.edit` keeps later shape moves/rotations/scales/mirrors; it refuses rather
  than discarding manual outline edits or a missing font (`text.to-outlines` keeps outlines). Raster tracing (`image.trace`) supports threshold, despeckle, low/high pass,
  hue range, smoothing, corner threshold, `all-edges`/`outer-edge`/`detach`, area and compound; `image.trace-colours` traces up to 16 `#rrggbb` colours into layers;
  cleanup adds background removal, erase colour/brush, reduce colours, despeckle, smooth, adjust and PixScan rectify. Not supported: HEIC/HEIF, centreline tracing, OCR,
  gradient/pattern fills, restoring erased pixels.

### Cutting machines and Print & Cut

- **Catalog: 40 rows** in `crates/machine/machines.toml` (mirrors pinned `craft-machine`): Silhouette legacy/cameo3/cameo4 families (Portrait 1–4, CAMEO 1–5 incl.
  Plus/Pro/Alpha, SD, Craft Robo), Graphtec CE6000/CE7000/CE LITE-50 (GP-GL), generic `gpgl`/`hpgl` plotters, Grbl G-code (`grbl-laser`), 1 experimental generic `dmpl`, 2
  export-only Curio rows, 7 `unsupported` Cricut slots (Joy, Joy Xtra, Explore Air 2, Explore 3, Maker, Maker 3, Venture — export SVG/DXF and cut in Design Space).
  Unknowns are absent/`null`, never guessed; table in `references/formats-and-machines.md`.
- **Machine commands**: `machines.list`/`machines`, `machine.capabilities {model}`, `machine.dry_run {model, …}` (transcript first 5000 commands, `truncated`, optional
  byte stream). Job options: cut order (`roller` default/`speed`/`none`), interior contours first (default on), closed-contour overcut (0–5 mm), line-segment overcut (0–2
  mm), mirror on mat (refused with registration marks), weld overlapping closed contours, per-layer/line-colour rows (`holder`/`tool`, `passes`, `force`, `speed`,
  `skip`), print-and-cut registration geometry. Out-of-range values are rejected, never clamped.
- **Transports/hardware status**: desktop builds default-enable USB (`nusb`) and Bluetooth (BLE `btleplug` macOS/Linux, Classic RFCOMM Linux-only; Windows BLE is opt-in
  preview `STENCILCRAFT_WINDOWS_BLE_PREVIEW=1`). Observed on hardware: Linux Cameo 4 BLE firmware/status and blade-up move; Linux Classic paired list + Cameo 4
  firmware/status queries; macOS Cameo 5 BLE discovery, firmware/status/tool queries and one Test Cut at the wrong scale/origin (#211). Windows BLE, USB bulk and
  print-and-cut sensor flow remain unconfirmed on hardware. No automatic registration sensing/calibration, mat-free/pop-out cutting, multi-cutter batching or Cricut
  protocol. Flatpak needs its manifest device/Bluetooth permissions; Linux USB may need `packaging/linux/grant-cutter-access.sh`.
- **Print & Cut**: print sheets carry registration marks, artwork and configurable bleed (PDF one page per sheet, PNG per sheet at 50–1200 dpi); `print-cut --out SHEET.svg` writes a printable sheet with three fixed marks. No automatic sensor alignment, printer scaling compensation, calibration or printer launch/setup.
