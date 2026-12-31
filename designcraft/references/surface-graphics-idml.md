# DesignCraft — Placed PDFs, graphic layers and IDML loss guard

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 7. Placed graphics, placed PDFs, layer options and Save as IDML

### Placed-PDF layer visibility

| Command | Params / result |
|---|---|
| `object.pdfLayers` | `{id?}` → `[{name, visible, default, overridden}]`; with no explicit id, the first placed PDF anywhere in the selection |
| `object.layerOptions` | `{ids?, hidden: [layer name], useDefaults?: bool}` → `{hidden, useDefaults}` |

- `useDefaults: false` with an empty `hidden` list means **explicitly all on**; legacy `hidden: []`
  (no `useDefaults`) resets to the file defaults; `useDefaults: true` cannot be combined with a
  non-empty `hidden` (`crates/engine/src/cmd/pdflayers.rs`). `object.pdfLayers` with an explicit
  non-PDF `id` is an error; `object.layerOptions` filters its targets down to placed PDFs and
  errors only when none of them is one.
- Every explicit choice is validated by one real visibility rewrite per distinct source **before**
  any item is edited or an undo step recorded, so a mixed selection stays atomic; a layerless or
  unrewritable PDF is refused with a message telling you to use the file defaults or replace it.
  Resetting to defaults needs no rewrite and is always allowed.
- Output: plain and PDF/X-4 export keep vector artwork and optional content with the file defaults
  or per-placement overrides, including independent states for repeated placements, booklet output
  and book merging. PDF/A-2b prepares an export-only 300 ppi raster copy with the choices applied.
  Embedded IDML export stores a separate PDF variant per placement; external-only IDML export is
  rejected when a choice would be lost, and `file.package`'s report names a placement whose choice
  the packaged IDML copy cannot carry (`docs/pdf-layer-visibility.md`,
  `crates/pdf/src/optional_content.rs`).

### Retained IDML graphic-layer options (not rendered)

- IDML `GraphicLayerOption`/`GraphicLayer` settings are kept on each `Graphic.layer_options`, per
  placement, not on the shared asset; scalar attributes, layer order, parent/child links, IDs,
  names, original/current visibility, link-update policy and view/export/print flags survive import,
  native save/reopen and IDML export. Native files that hold them require **format version 4**, so
  older readers refuse them instead of silently dropping the field (`crates/doc/src/assets.rs`,
  `docs/graphic-layer-options.md`).
- This is preservation, **not layer-aware rendering**: the renderer and PDF exporter use the asset's
  composite/default appearance. Changed visibility or explicit view/export/print states produce an
  import warning, a persistent `unsupportedGraphicLayers` preflight issue and a PDF export warning.
  Do not promise appearance fidelity from a retained IDML layer choice.

### Save as IDML

| Command | Params / result |
|---|---|
| `file.save` | `{path?, allowLoss?}` → `{path, bytes, warnings}`; a `.idml` path writes IDML with images embedded, anything else gets `.designcraft` added |
| `file.saveAs` | `{path, allowLoss?}` → `{path, bytes, warnings}`; same routing |
| `file.saveACopy` | `{path, embedLinks?, allowLoss?}` → `{path, bytes, warnings}`; leaves the open document and its unsaved state alone |
| `file.idmlLosses` | `{}` → `{editorialNotes, endnotes}`; what an IDML save would lose |
| `prefs.set` | `{saveFormat?: designcraft\|idml}` — "Save documents as"; also `rtlFeatures?: bool\|null` |

- IDML holds no editorial notes and only flattened endnotes, so a save is refused while either
  count is non-zero unless `allowLoss: true`; the error starts
  `saving as IDML would lose content` and names both counts
  (`crates/engine/src/cmd/file/bytes.rs` `LOSSY_IDML_SAVE`, `bytes_for_path`).
- The save route is by extension, case-insensitively (`crates/engine/src/lib.rs`
  `SaveFormat::of_path`); a name with neither extension gets the chosen save format's extension.
- Under `saveFormat: idml`, opening an `.idml` makes it the document's file, so Save writes IDML
  back; a converted `.indd` or any other name still opens unsaved
  (`crates/engine/src/cmd/interchange.rs`).
- During a data-merge preview, Save and Export IDML write the unfilled template — the preview's
  fill is session state (`crates/engine/src/cmd/interchange.rs` `export_idml`, `preview_stash`).
- The UI asks before a lossy IDML save with Save Anyway / Save in DesignCraft's format / Cancel and
  a session-only Don't Ask Again; a headless caller must opt in with `allowLoss`
  (`crates/ui-egui/src/menus/run.rs` `guard_idml_loss`).
