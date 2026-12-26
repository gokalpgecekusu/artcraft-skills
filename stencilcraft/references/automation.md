# Automation reference — commands, MCP, CLI and control channel

All surfaces share the session core in `crates/mcp/src/lib.rs` and the command engine in
`crates/engine`. Commands are JSON-tagged `{"command":"<id>","params":{...}}`; every edit
is one undo step (`edit.undo`/`edit.redo`), queries change nothing, and locked shapes or
locked layers reject edits. Bad ids, indices, numbers or unknown fields are errors that
leave the document unchanged. Coordinates and lengths are millimetres (canvas y grows
downwards).

## Engine command registry — 195 ids

`Command` (`crates/engine/src/lib.rs`, 110 ids) plus the untagged `DocumentCommand`
(`document.rs`, 62), `ProductionCommand` (`production.rs`, 18) and `HardwareCommand`
(`hardware.rs`, 5). Counted as unique serde `rename` ids across those four files (no
duplicates). The full set by namespace:

- `clipboard` (3): `clipboard.copy`, `clipboard.cut`, `clipboard.paste`
- `document` (5): `document.set-board`, `document.new`, `document.set-meta`,
  `document.update-thumbnail`, `document.new-from-template`
- `edit` (2): `edit.undo`, `edit.redo`
- `generate` (17): `generate.shape`, `generate.score-line`, `generate.fill`,
  `generate.tool-lines`, `generate.rhinestone`, `generate.punch`, `generate.popup`,
  `generate.puzzle`, `generate.weed`, `generate.registration`, `generate.warp`,
  `generate.lattice`, `generate.perforate`, `generate.wavy`, `generate.object-on-path`,
  `generate.replicate`, `generate.release`
- `grid` (1): `grid.set`
- `group` (5): `group.create`, `group.ungroup`, `group.rename`, `group.members`,
  `group.of`
- `guide` (8): `guide.add`, `guide.move`, `guide.set-locked`, `guide.remove`,
  `guide.clear`, `guide.lock-all`, `guide.make`, `guide.release`
- `hardware` (5): `hardware.devices`, `hardware.bluetooth_devices`,
  `hardware.bluetooth_classic_devices`, `hardware.status`, `hardware.cut`
- `image` (14): `image.place`, `image.remove`, `image.fit-board`, `image.set-bounds`,
  `image.trace-colours`, `image.trace`, `image.rectify`, `image.adjust`,
  `image.remove-background`, `image.reduce-colours`, `image.despeckle`, `image.smooth`,
  `image.erase-brush`, `image.erase-colour`
- `kerf` (1): `kerf.set`
- `layer` (12): `layer.add`, `layer.set-visible`, `layer.remove`, `layer.move`,
  `layer.rename`, `layer.set-locked`, `layer.set-template`, `layer.add-members`,
  `layer.remove-members`, `layer.set-operation`, `layer.set-color`, `layer.color-sync`
- `measure` (1): `measure.distance`
- `objects` (1): `objects.remove`
- `operation` (13): `operation.create`, `operation.add-members`,
  `operation.remove-members`, `operation.set-kind`, `operation.rename`,
  `operation.set-settings`, `operation.set-color`, `operation.set-visible`,
  `operation.set-locked`, `operation.move`, `operation.move-members`,
  `operation.move-members-many`, `operation.delete`
- `page` (3): `page.add`, `page.set`, `page.remove`
- `path` (15): `path.break`, `path.join`, `path.average-and-join`, `path.clean-up`,
  `path.split-into-grid`, `path.close`, `path.average-nodes`, `path.merge-nodes`,
  `path.delete-nodes`, `path.set-node-type`, `path.set-segment`, `path.simplify`,
  `path.reverse`, `path.add-anchor-points`, `path.outline-stroke`
- `production` (4): `production.machines`, `production.mats`, `production.job`,
  `production.print-sheet`
- `query` (2): `query.node-count`, `query.dimensions`
- `select` (8): `select.same-fill`, `select.same-stroke`, `select.inverse`, `select.all`,
  `select.none`, `select.by-color`, `select.by-operation`, `select.by-layer`
- `shape` (18): `shape.add-rect`, `shape.add-ellipse`, `shape.add-rounded-rect`,
  `shape.add-polygon`, `shape.add-star`, `shape.remove`, `shape.move`, `shape.rotate`,
  `shape.scale`, `shape.set-bounds`, `shape.add-path`, `shape.set-path`,
  `shape.add-paths`, `shape.import-artwork`, `shape.boolean`, `shape.pathfinder`,
  `shape.contour`, `shape.set-combine`
- `shapes` (43): `shapes.remove`, `shapes.duplicate`, `shapes.set-style`,
  `shapes.transform`, `shapes.affine`, `shapes.align`, `shapes.distribute`,
  `shapes.distribute-anchors`, `shapes.replicate-side`, `shapes.replicate-array`,
  `shapes.replicate-fill`, `shapes.mirror-copy`, `shapes.rotate-copies`,
  `shapes.offset`, `shapes.create-trim-marks`, `shapes.to-path`,
  `shapes.make-compound`, `shapes.release-compound`, `shapes.detach-lines`,
  `shapes.nest`, `shapes.knife`, `shapes.bridge`, `shapes.erase`,
  `shapes.set-locked`, `shapes.set-hidden`, `shapes.distort`, `shapes.arrange`,
  `shapes.move-to-layer`, `shapes.shear`, `shapes.align-to-key`,
  `shapes.distribute-spacing`, `shapes.slice`, `shapes.weld`, `shapes.attach`,
  `shapes.detach`, `shapes.flatten`, `shapes.unflatten`, `shapes.combine`,
  `shapes.uncombine`, `shapes.create-sticker`, `shapes.set-production`,
  `shapes.set-stroke-width`, `shapes.move-to-mat`
- `snap` (2): `snap.set`, `snap.point`
- `templates` (1): `templates.list`
- `text` (9): `text.add`, `text.edit`, `text.change-case`, `text.replace-all`,
  `text.smart-punctuation`, `text.to-outlines`, `text.ungroup`, `text.fonts`,
  `text.monogram`
- `transform` (2): `transform.each`, `transform.again`

Parameter names, ranges and effects for most commands are documented in `docs/mcp.md`
(authoritative for names/defaults; trust the code where docs lag). Notable parameter
shapes: `shapes.offset {ids, distance_mm, join?, miter_limit?, weld?}` (join miter/round/
bevel, miter_limit ≥1 default 4); `shapes.nest {ids, spacing_mm?, rotation_step_deg?,
algorithm?: "bounding-box"|"voxel", voxel_mm?}`; `shapes.replicate-array {ids, axis:
"horizontal"|"vertical", count, gap_mm}`; `shapes.rotate-copies {ids, count, half_turn?}`;
`kerf.set {width_mm}`; `image.trace {id, options?, style?, area?, compound?}`; text
fields are in `docs/mcp.md` › Text and `references/formats-and-machines.md`.

## MCP server and legacy protocol — 134 tools

`stencilcraft-cli mcp` serves MCP over stdio: one JSON-RPC 2.0 object per line
(`initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call`), protocol
version `2025-03-26`, server name `stencilcraft`; notifications get no response; parse
errors and invalid batches are JSON-RPC errors; oversized lines/batches are rejected before
dispatch (`craft_jsonrpc::Limits`). The same stdio loop also accepts legacy JSON-lines
requests `{"id":…,"method":…,"params":…}` and replies `{"id":…,"ok":true,"result":…}` or
`{"id":…,"ok":false,"error":…}`. `tools/call {name, arguments}` returns content
`[{type:"text", text:"<JSON>"}]` with `isError:true` for tool errors. Every tool result is
JSON encoded as text.

The 17 base tools (`mcp_tools` in `crates/mcp/src/lib.rs`; arguments are objects):

| Tool | Arguments / purpose |
| --- | --- |
| `doc_open` | `{path}` opens a `.stencilcraft` or Silhouette Studio `.studio/.studio3` (lossy import); returns layers/operations/shapes/warnings. |
| `doc_save` | `{path}` writes native JSON. |
| `doc_summary` | `{}` → format, layers, operations, shapes, kerf_mm, board. |
| `kerf_apply` | `{width_mm}` sets kerf width (positive enables export compensation). |
| `export_svg` | `{path, artwork?}` production SVG, or page artwork SVG (`artwork:true`). |
| `export_dxf` | `{path}` DXF R2000 ASCII. |
| `export_gcode` | `{path, feed?, power?, engrave_power?, passes?, ramp?, mode?:"dynamic"|"constant"}` → `{path, warnings}`. |
| `tile_run` | `{path, sheet_w, sheet_h, overlap, marks?, bounds?:"page"|"artwork"}` → `{tiles, warnings}`; writes `path-00.svg`… |
| `tile_preview` | `{path, sheet_w, sheet_h, overlap, columns?, scale?, marks?, bounds?}` → `{path, tiles, warnings}`. |
| `machines_list` | `{}` → catalog rows array. |
| `machine_capabilities` | `{model}` → one full capabilities row. |
| `machine_dry_run` | `{model, media?, force?, speed?, tool?, holder?, depth?, passes?, overcut?, mat?, media_size?, pen?, track_enhancing?, bbox?, regmarks?, order?, interior_first?, closed_overcut?, mirror?, weld?, layers?, path?}` → transcript + `truncated` + optional byte file. Never sends. |
| `import_file` | `{path, fit_to_page?, join?, join_tolerance?, dpi?}` → `{shapes:[ids], images:[ids]}`; vector paths or a placed raster. |
| `export_pdf` | `{path}` vector PDF of board. |
| `export_image` | `{path, dpi?}` PNG/JPEG by extension (default 300 dpi, up to 4800). |
| `export_print_sheet` | `{path, format?:"pdf"|"png", dpi?, …print options (mats, bleed, bleed_mm)}` → `{paths, sheets}`. |
| `command_execute` | `{command, params}` runs any engine command. |

The 117 dedicated wrappers (`ENGINE_TOOLS`, same order as `tools/list`) map one-to-one to
engine commands (tool name = command id with `.`/`-` → `_`). Commands with a wrapper:
`path.break`, `path.join`, `path.close`, `path.average-nodes`, `path.merge-nodes`,
`path.delete-nodes`, `path.set-node-type`, `path.set-segment`, `path.simplify`,
`path.outline-stroke`, `shapes.to-path`, `shapes.make-compound`,
`shapes.release-compound`, `shapes.nest`, `shapes.detach-lines`, `shape.pathfinder`,
`shapes.set-locked`, `shapes.set-hidden`, `query.node-count`, `select.same-fill`,
`select.same-stroke`, `select.inverse`, `shapes.replicate-side`,
`shapes.replicate-array`, `shapes.replicate-fill`, `shapes.mirror-copy`,
`shapes.rotate-copies`, `shapes.offset`, `generate.shape`, `generate.score-line`,
`generate.fill`, `generate.tool-lines`, `generate.rhinestone`, `generate.punch`,
`generate.popup`, `generate.puzzle`, `generate.weed`, `generate.registration`,
`generate.warp`, `generate.perforate`, `generate.wavy`, `generate.object-on-path`,
`generate.replicate`, `generate.release`, `image.trace`, `image.remove-background`,
`image.fit-board`, `image.set-bounds`, `image.remove`, `objects.remove`, `text.add`,
`text.edit`, `text.to-outlines`, `text.ungroup`, `text.fonts`, `text.monogram`,
`group.create`, `group.ungroup`, `group.rename`, `group.members`, `group.of`,
`shapes.arrange`, `shapes.move-to-layer`, `layer.move`, `layer.rename`, `layer.set-locked`,
`layer.set-template`, `layer.set-color`, `layer.color-sync`, `page.add`, `page.set`,
`page.remove`, `guide.add`, `guide.move`, `guide.set-locked`, `guide.remove`,
`guide.clear`, `grid.set`, `snap.set`, `snap.point`, `measure.distance`,
`query.dimensions`, `select.all`, `select.none`, `select.by-color`, `select.by-operation`,
`select.by-layer`, `clipboard.copy`, `clipboard.cut`, `clipboard.paste`,
`transform.each`, `transform.again`, `shapes.shear`, `shapes.align-to-key`,
`shapes.distribute-spacing`, `document.set-meta`, `document.update-thumbnail`,
`templates.list`, `document.new-from-template`, `shapes.slice`, `shapes.weld`,
`shapes.attach`, `shapes.detach`, `shapes.flatten`, `shapes.unflatten`, `shape.contour`,
`shapes.combine`, `shapes.uncombine`, `shape.set-combine`, `shapes.create-sticker`,
`shapes.set-production`, `shapes.set-stroke-width`, `shapes.move-to-mat`,
`production.machines`, `production.mats`, `production.job`, `production.print-sheet`.

**No dedicated wrapper** (78 commands; use `command_execute`/`command.execute` or CLI
`--command`): `shape.add-rect`, `shape.add-ellipse`, `shape.add-rounded-rect`,
`shape.add-polygon`, `shape.add-star`, `edit.undo`, `edit.redo`, `shape.remove`,
`shapes.remove`, `shapes.duplicate`, `shape.move`, `shape.rotate`, `shape.scale`,
`shape.set-bounds`, `shape.add-path`, `shape.set-path`, `shapes.set-style`,
`shape.add-paths`, `shape.import-artwork`, `shape.boolean`, `shapes.transform`,
`shapes.affine`, `shapes.align`, `shapes.distribute`, `shapes.distribute-anchors`,
`layer.add`, `layer.set-visible`, `layer.remove`, `kerf.set`, `document.set-board`,
`document.new`, `image.place`, `image.trace-colours`, `image.rectify`, `image.adjust`,
`image.reduce-colours`, `image.despeckle`, `image.smooth`, `image.erase-brush`,
`image.erase-colour`, `path.average-and-join`, `path.clean-up`, `path.split-into-grid`,
`shapes.create-trim-marks`, `path.reverse`, `path.add-anchor-points`, `shapes.knife`,
`shapes.bridge`, `shapes.erase`, `generate.lattice`, `shapes.distort`, `text.change-case`,
`text.replace-all`, `text.smart-punctuation`, `layer.add-members`, `layer.remove-members`,
`layer.set-operation`, `operation.create`, `operation.add-members`,
`operation.remove-members`, `operation.set-kind`, `operation.rename`,
`operation.set-settings`, `operation.set-color`, `operation.set-visible`,
`operation.set-locked`, `operation.move`, `operation.move-members`,
`operation.move-members-many`, `operation.delete`, `guide.lock-all`, `guide.make`,
`guide.release`, `hardware.devices`, `hardware.bluetooth_devices`,
`hardware.bluetooth_classic_devices`, `hardware.status`, `hardware.cut`. (The 117
wrappers plus these 78 make 195.)

`tools/list` is authoritative for the installed build. Tool schemas for engine wrappers
are generated by `engine_tool_schema`; `command_execute` takes `{command, params?}`.
Desktop-only window methods (`app.screenshot`, `app.select`, `app.view`, `ui.find`) are
**not** MCP tools and only work on a running app's `--control` socket.

## CLI verbs and flags (`stencilcraft-cli`)

`stencilcraft-cli --version`/`-V`/`version` prints `stencilcraft-cli 0.1.1`;
`--help`/`-h`/`help` prints usage. Unknown verbs/arguments are errors. The release CLI is
built without optional `usb`/`serial` features unless packaging adds `--features`.

| Verb | Syntax / flags |
| --- | --- |
| `run` | `--in FILE` and `--export OUT` required. Flags: `--command JSON` (repeatable, run in order before kerf/export), `--apply-kerf MM`, `--kerf-join miter|round|bevel`, `--kerf-limit N` (≥1), `--tile-sheet WxH` (each number positive; x/X separator), `--overlap MM`, `--tile-prefix PREFIX` (default export path), `--tile-marks`, `--tile-bounds page|artwork`, `--feed MM_PER_MIN`, `--power N`, `--engrave-power N`, `--passes N`, `--ramp`, `--laser-mode dynamic|constant`, `--dpi N` (PNG/JPEG default 300), `--preview` (single `.gcode` only, not with tiling). Export kind by OUT extension: svg/svgz/dxf/gcode/pdf/png/jpg/jpeg; unknown extension = SVG and `.svg` appended. |
| `tile-preview` | `--in FILE`, `--sheet WxH`, `--out PAGE.svg` required; `--overlap MM`, `--columns N`, `--scale N`, `--marks`, `--bounds page|artwork`. Writes one labelled SVG page with every sheet framed. |
| `import-svg` | `--in FILE.svg|.svgz` and `--out FILE.stencilcraft` required; anything non-SVG goes through the document loader (so Studio/other files open if supported). Prints shape/layer/mm counts. |
| `import` | `--in FILE --out DOC.stencilcraft`; `--into DOC.stencilcraft` (add to existing); `--fit-page [WxH]` (default target board); `--no-join`; `--join-tolerance MM` (0–10, default 0.05); `--dpi N` (override embedded DPI, default 96). Prints imported shapes/images and board size. |
| `trace` | `--in IMAGE|DOC.stencilcraft`, `--out DOC.stencilcraft`; `--image ID`, `--threshold PCT` (default 50), `--despeckle PX` (default 4), `--low-pass PX`, `--high-pass PX` (0–50), `--hue MIN:MAX`, `--min-saturation PCT`, `--smoothing PX` (default 1), `--corner DEG` (default 60), `--mode all|outer|detach` (aliases all-edges/outer-edge), `--remove-background TOL` (0–100), `--dpi N`, `--engrave`. |
| `trace-image` | `--in IMAGE.png|IMAGE.jpg`, `--out FILE.stencilcraft`, `--threshold 0..255` (default 128). Dark-silhouette trace at 96 dpi; limits 64 MiB, 16 Mpx, 1 M boundary edges, 100 k contours. |
| `print-cut` | `--in FILE.stencilcraft --out SHEET.svg`; printable artwork page with three fixed registration marks (12 mm margin; manual alignment only). |
| `mcp` | No args = headless stdio MCP/legacy session; `--control PORT` = relay every request to the running desktop app's control socket (`--control` needs a numeric port). |
| `machines` | `[--json]` full catalog or table; `--machines FILE` adds/overrides rows from a TOML in the built-in shape; `show ID` full capabilities JSON for one model (by id or firmware name). |
| `devices` | `[--status]` enumerates USB cutter descriptors (`usb:BUS-ADDR VID:PID model`), `--status` queries each; needs `--features usb`. `--probe DEV` probes any transport (`TransportSpec`) for a known cutter without moving it. |
| `cut` | `--in FILE` required. `--model ID` (default `cameo-4-pro`; alias `--machine`), `--machines FILE`, `--media NAME|ID` (prefix; default vinyl sticker 102), `--force N`/`--pressure N`, `--speed N`, `--tool TOOL` (autoblade, ratchet, deep-cut, kraft, rotary, punch, pen, emboss, deboss, etch, drag-blade, knife-blade, foil, score, perforate, engrave, laser), `--holder N`, `--depth N` (0–10), `--passes N` (1–10), `--overcut MM` (0–2), `--closed-overcut MM` (0–5), `--order none|speed|roller` (default roller), `--no-interior-first`, `--mirror`, `--weld`, `--layer NAME:SET` (repeatable: layer name or `#rrggbb`, `skip` or `tool=1|2,passes=N,force=N,speed=N`), `--mat MAT` (none, 12x12, 12x24, 8x12, 15x15, 24x24, 8.5x12), `--media-size WxL`, `--regmarks W,L,X,Y`, `--regmark-search`, `--regmark-quad`, `--pen`, `--track-enhancing`, `--bbox`, `--out FILE` (write encoded stream, no send), `--device DEV` (real send: `usb[:BUS-ADDR]` with usb feature, `/dev/ttyUSB0[@BAUD]` or `serial:PATH` with serial feature, `tcp:HOST:PORT`, `file:PATH`, `stdout`). Default is dry-run transcript. |
| `make-starter` | `--out FILE` writes the canonical starter `.stencilcraft` document. |

`run` prints one JSON line per `--command` effect, then report lines; warnings go to
stderr (`warning: …`). `cut` prints a header (`dry run: encoded N commands …`), media/order
line, optional per-layer lines and the `program:` transcript, or `wrote N bytes to …` /
`sent N bytes to …` (+ device firmware). `import`/`trace` write `.stencilcraft` and print
counts. No verb writes to the input path. `mcp --control` forwards tool calls and window
methods (including `app.*`/`ui.find`) to the app; the app must be running with
`--control PORT`.

## Legacy control methods and window methods

Every legacy request is one JSON object line with `id`, `method`, `params`; desktop
control socket (`--control PORT`) and stdio legacy mode share the dispatch in
`crates/mcp/src/lib.rs`.

Document/session methods: `doc.open {path}` (native or Studio; returns layers, operations,
shapes, warnings), `doc.save {path}`, `doc.summary {}` (format, layers, operations,
shapes, kerf_mm, board), `kerf.apply {width_mm}`, `export.svg {path, artwork?}`,
`export.dxf {path}`, `export.gcode {path, feed?, power?, engrave_power?, passes?, ramp?,
mode?}` (returns path + warnings), `export.pdf {path}`, `export.image {path, dpi?}`,
`export.print-sheet {path, format?: pdf|png, dpi?, mats?, bleed?, bleed_mm?}`,
`tile.run {path, sheet_w, sheet_h, overlap, marks?, bounds?}`,
`tile.preview {path, sheet_w, sheet_h, overlap, columns?, scale?, marks?, bounds?}`,
`import.file {path, fit_to_page?, join?, join_tolerance?, dpi?}` (returns shape/image
ids), `machines.list {}`, `machine.capabilities {model}`, `machine.dry_run {…}`,
`command.execute {command, params}`. Every command id that has a dedicated MCP tool also
works directly as a legacy method name with its params object (e.g. `{"method":
"shapes.replicate-side","params":{"ids":[1],"side":"below","gap_mm":0}}`); command ids
without a wrapper must use `command.execute`. Unknown methods return
`{"ok":false,"error":"unknown method: …"}`; malformed JSON returns `id:null`.

Desktop control-socket-only methods (legacy envelope; `id` preserved):
`app.screenshot {path}` → `{path, size:[w,h]}` or `{path, size, source:"render", dpi:96}`
on the no-frame fallback; `app.select {ids}` → `{selected}` (unknown ids dropped);
`app.view {kerf_preview?, theme?}` → `{kerf_preview, theme}`; `ui.find {name, role?,
within?, index?}` → `{name, role, rect, enabled, focused, …}` (`rect` in window points or
null; `role` an AccessKit role name; `within` an ancestor's name; ambiguous/missing
matches are errors naming why). A successful `doc.open`/`doc.save` via the socket updates
the window title and recent list.

Socket limits/behaviour (`apps/stencilcraft/src/control.rs`, `apps/stencilcraft/src/main.rs`):
listens on `127.0.0.1:PORT` only, no auth; bounded JSON lines read through
`craft_jsonrpc::read_line`; requests queue to the UI thread and are answered between
frames; a request older than 10 s gets `the window is not drawing frames (screen locked,
minimized or covered); try again when it is visible` and is discarded (never applied
later); JSON-RPC notifications get no reply; batches keep IDs; `hardware.*` requests are
handled standalone on the connection thread after a document snapshot (a JSON-RPC batch
containing one fails with "Send hardware commands as standalone requests.").
`hardware.bluetooth_classic_devices` is answered without an editor frame on Linux;
desktop-only UI state (preferences, panels, profiles, dialogs) is not reachable except
through `ui.find` and the specific `app.*` methods. Nightly builds refuse `--control`.

## MCP stdio session notes

- Message/line size and batch caps come from shared `craft_jsonrpc::Limits` (repository docs
  quote 64 MiB lines and 4096-entry batches; oversized batches run none of their
  requests). Oversized/UTF-8-invalid lines get JSON-RPC errors; parse errors return `-32700`.
- MCP session policy is compatible (accepts calls before initialization and batched
  initialization); server name `stencilcraft`, version from the crate (0.1.1).
- The stdio session is headless and opens/saves any path the process can access — no
  automation-root confinement in 0.1.1. Use a dedicated working directory and explicit
  paths; treat imported files as untrusted.
- `command_execute` deserializes `{command, params}` into `Command`; bad/missing params
  return `isError:true` with the engine error; a refused command leaves the document
  unchanged and adds no history.
