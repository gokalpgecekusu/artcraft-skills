# stencilcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

- **Early alpha; docs drift.** `README.md`/`ROADMAP.md` lag the code: v0.1.1 exists though README says "no published releases yet"; format is v2 not "v1"; catalog has 40
  rows not "32 machines"; desktop has tabs and on-canvas drawing/text despite older gap/README text. `docs/mcp.md`'s "each command has a dedicated MCP tool" is false for
  78 of 195 commands (117 wrappers; use `command_execute`/`--command`). `docs/gaps.md` is the maintained list.
- **SVG/vector import subset.** No SVG text-to-outline conversion on import (convert text in a vector editor first), no mask/filter application, no external
  `<use>`/stylesheets, no CSS `@media`, limited selectors/clips, fill colours not layer colours (strokes are); `<image>`/`<foreignObject>`/unknown drawables fail. Vector
  import reads path geometry only (fills/text/images/symbols dropped); desktop/MCP flatten layers, so per-colour layers survive best through CLI `import-svg`.
- **DXF/kerf/offset fidelity.** DXF export flattens curves to line segments (no ARC, no block/INSERT reuse); DXF import normalizes to extents so page offsets/margins do
  not round-trip. Kerf counter detection tests flattened vertices, so deeply nested or nearly touching contours can be misjudged; open contours are never kerf-offset;
  offset results are flattened polylines; welding multiple offsets is not automatic.
- **Tiling/Print & Cut gaps.** Clipped sheets are not re-joined (no overlap merge; closed contours crossing an edge become open runs, no cut along the material edge); cap
  4096 sheets. Registration marks are manual visuals; no sensor commands, printer scaling compensation or calibration.
- **G-code/profiles.** No material/machine preset table (operator supplies feed/power/speed), no separate first/last-pass settings, no Z-based knife/plotter mode,
  lead-in/out or corner power compensation. Profiles/Send settings are GUI-only (no control/MCP method); operations without a G-code driver (Score on creaser, Draw on
  pen, Punch, PrintThenCut) are skipped with warnings, passes >10 clamp with a warning, KissCut/DieCut emit their contour. G-code Preview is static; desktop G-code export
  uses CLI defaults.
- **Raster trace gaps.** No HEIC/HEIF, centreline tracing, OCR or bitmap text tracing; `image.trace-colours` has no MCP wrapper; desktop Trace panel lacks Scale and shows
  despeckle in pixels; erased pixels cannot be restored and processed uploads cannot be saved as printable images; no gradient/pattern fills or dashed stroke styles.
- **Studio import/read-only.** Only page size and page-coordinate outlines (line colours → layers) are read; groups, live-text parameters, fill colours, layers and
  metadata are dropped; protected/encrypted designs are rejected; writing `.studio`/`.studio3`, GSD/GSP, CDR and HEIC are unsupported. Cricut Design Space is
  export-only.
- **Hardware cautions.** Curio/Curio 2 are export-only, generic DMPL experimental, Cricut unsupported. Windows has no Bluetooth Classic and BLE is preview-only. USB/BLE
  outcomes report bytes/readiness, not physical completion; a quick return or failed write may still have moved the cutter — check the machine before retrying. macOS has
  no Classic; Linux Classic is experimental; no mat-free/pop-out cutting, roller calibration, sensor alignment or multi-cutter batching.
- **Agent-surface cautions.** `--control` is loopback-only and **unauthenticated** (no token): any local process can open/save files and edit the visible document. Stdio
  MCP reads/writes any process-accessible path (no folder fencing) and can run `hardware.cut`/`command_execute`. Headless commands have no live selection — pass explicit
  `ids`; desktop-only features (preferences, profiles, dialogs, printing, recovery/library helpers) are not engine commands. Limits: 64 MiB inputs, 200,000 paths, 10,000
  shapes per replicate/clipboard, 64 Mpx renders, 32 tabs, 100 undo steps. Font files are not stored in this repository; text uses installed system fonts, the built-in
  single-line font or a chosen font file.
