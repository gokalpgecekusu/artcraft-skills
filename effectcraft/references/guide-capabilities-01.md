# effectcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

### Project and document model

- **Native `.ecproj`** is versioned, pretty-printed JSON headed by `savedBy` and `schema` (**2**, re-exported from the pinned `craft-ecproj-format` crate through `crates/project/src/settings.rs`), with `activeComp`/`openComps`/`compTimes`, `settings`, `items`, `nextId`, `renderQueue`, render templates and preferences (`crates/project/src/lib.rs`). Saving re-reads the text before writing and writes atomically; a project whose `savedBy` is a newer version still opens, with a warning.
- **XML project copy `.ecprojx`** is the same data as `EffectCraftProject` XML (lossless); Save a Copy As XML writes it, `file.open` reads it back (`crates/engine/src/cmd/file.rs`).
- **Autosave, crash recovery and MCP checkpoints**: `mcp --autosave` writes a checkpoint after each mutating call (`crates/engine/src/settings/autosave.rs`, `docs/agents.md`). Out-of-range values are repaired on open and reported in the result's `repaired` list, not rejected (`crates/project/src/limits.rs`).
- **One project per app process**, with compositions open as tabs in the timeline group's tab row (overflow menu for the rest). **34 panel kinds** in `PanelKind::ALL` plus the parameterised `Viewer(u32)` and `ScriptPanel(u32)`, **15 named workspaces** (`crates/ui-egui/src/dock.rs`), and any panel can move to its own native window.

### After Effects project interchange

- **Import** `file.importAep {path, allowLosses?, dryRun?, applySettings?}` reads `.aep` (RIFX) or `.aepx` and adds its items in a folder named after the file, in one undo step, returning `{folder, comps, items, report}`; the first composition opens. `file.import` hands an `.aep`/`.aepx` to the same importer and reports it under `projects`. Covered areas include the project tree, project settings, compositions, layer/footage/text/precomp/solid layers with switches and blend modes, transforms and keyframes with eases, expressions, cameras and lights, track mattes, masks, shape groups, text documents and text animators, markers, time remapping, layer styles, image sequences, placed `.ai`/`.pdf` pages, and a table of effects that includes Lumetri Color, Curves, Mesh Warp, Apply Color LUT (with its embedded LUT), Remove Grain, CC Toner (as Multi-Tone Tint) and the quick-win and third-party blocks (`docs/aep-import.md`, `crates/aep/src/import`, `crates/aep/src/container/effect_map.rs`). Everything else is counted in the report (up to 20 example lines per category plus an `unlisted` count); **without `allowLosses` an import that would lose anything is refused and changes nothing**. `applySettings` defaults to true only when the project has no compositions.
- **Export** `file.exportAep {path, allowLosses?, dryRun?}` writes an `.aep` that After Effects 2026 opens, every chunk built in code (no template file is read), returning `{path, bytes, report}` (`docs/aep-export.md`, `crates/aep/src/export`). The same loss rule applies: unsupported items are reported, and without `allowLosses` nothing is written.
- Details, the report categories and a round-trip recipe are in **`references/after-effects-projects.md`**.

### PhotoCraft documents

- **`.pcraft` import** is one command path, two shapes. `file.import {paths, importAs}` with `footage` reads the saved composite as a still; with `composition` it builds one composition plus a precomposition per group, and reports warnings for skipped layer kinds and unsupported blend modes (`crates/engine/src/cmd/file.rs`, `crates/engine/src/interchange/pcraft_import.rs`). Numbered `.pcraft` documents import individually, never as an image sequence (`docs/photocraft-import.md`).
- The importer is metadata-only: layer pixels decode lazily from the source document as media, so the `.pcraft` must stay reachable. CMYK or Lab layer data is refused with an instruction to import Footage; native effects, vector/group masks and embedded colour profiles are reported, not converted. A layered import can therefore look different from PhotoCraft's own composite — **choose Footage when appearance matters**.
- The dialog offers Footage and Composition; `compositionLayerSizes` is accepted by the command API but the layers keep full canvas bounds and a warning says so.

### Composition, animation, expressions

- **Compositions** use exact integer `Tick` time at 254,016,000,000 ticks/s; `comp.new` defaults to 1920×1080, 29.97 fps, 10 s, and accepts `renderer: classic3D|advanced3D` (`crates/engine/src/cmd/comp.rs`). Layer kinds cover footage, precomp, solid, text, shape, null, camera, light, 3D model and parametric primitive; adjustment layers are solids with the adjustment switch.
- **Parenting, track mattes, all 38 blend modes and motion blur** are in the document model (`crates/color/src/blend.rs`).
- **Keyframes**: linear/Bezier/hold, per-side speed and influence (Easy Ease), auto/continuous Bezier, roving keys, Keyframe Velocity/Interpolation, and a Graph Editor with value and speed graphs. Time remap/stretch/reverse/freeze are `layer.*` commands; a stretch is held to ±1 % … ±9900 % (`crates/project/src/limits.rs`).
- **Expressions** run on `boa` with the AE object model (`thisComp`, `thisLayer`, `thisProperty`, `valueAtTime`, `velocityAtTime`, `wiggle`, `temporalWiggle`, `smooth`, `loopIn/Out`, `sampleImage`, `sourceRectAtTime`, `nearestKey`, `propertyGroup`, text style API) and AE legacy array maths (`crates/expr/src/lib.rs`).
- **Layer operations**: `layer.unprecompose`, `layer.quickSetAnchor {point, layers?}` (nine content points, compensates Position and its keys; 3D, locked and expression-driven layers are skipped), precompose, time remap/stretch and the rest of `layer.*` (`crates/engine/src/cmd/layer.rs`).

### Effects, text, shapes, masks

- **308 registered effects, 3283 parameters, 280 GPU-capable, all 32-bit float, 21 categories, 1 marked partial** (`docs/effects.md`, generated from the registry and enforced by the `effects_doc_is_current` test in `crates/effects/src/catalog.rs`). The partial one is Particle Emitter 3D (`ec.sim.ccparticleworld`): Rotation Axis X/Y is approximated and Texture Time offers only Current and Birth. Effects are addressed by id (`ec.<category>.<name>`) or display name; the 72 renamed effects kept their ids and every earlier name resolves (`crates/effects/src/display_names.rs`, `crates/effects/src/lib.rs`).
- **76 built-in presets**: 8 text animators, 23 backgrounds, 23 transitions and 22 behaviors (`crates/engine/presets/*.json`, applied with `anim.applyBuiltinPreset`), plus `.ecpreset` save/apply.
- **Text, shapes and masks**: point/paragraph text with style runs, variable fonts, text animators; a text layer's name follows its first line until the user renames it (`crates/project/src/layer.rs`); shape operators (trim, repeater, round corners, offset, zig zag, twist, wiggle, merge, gradient stroke); masks with **7 modes**, feather, expansion, vertex editing, Mask Interpolation and `mask.setRoundness`.
- **Cryptomatte**: `effect.pickCryptomatte` replaces/edits the effect's Selection with the ID under a point, in one undo step; `effect.cryptomatteAt` only reports.

### 3D, tracking, roto and paint

- **Classic 3D and Advanced 3D**: 3D layers, one/two-node cameras with depth of field, Parallel/Spot/Point/Ambient/Environment lights, ray-cast shadows; Advanced 3D adds PBR materials, six primitives, imported models and environment lighting.
- **Camera tools** carry After Effects' Orbit/Pan/Dolly variants; the commands take `mode`, `cursor` and `point` and return `pivot`, which is what a drag feeds back for the next step (`crates/engine/src/cmd/three_d.rs`). `layer.resetCameraPose` resets a camera's position, point of interest, orientation and rotation at a given time.
- **Tracking**: point/transform tracking, stabilize, affine/perspective corner-pin tracks, mask tracking including face outline/detailed features, Warp Stabilizer, and a 3D Camera Tracker that creates cameras, solids, nulls, text and shadow catchers and reports how many frames a partial solve solved.
- **Roto Brush, Object Matte and SAM 2**: stroke/propagate/freeze with optional MobileSAM or a SAM 2.1 model, and a classical fallback when the tracker fails; frozen mattes (including Object Matte's) survive project import and stay usable in a session without the model file. `roto.model.select` takes `classical | mobilesam | sam2.1-hiera-tiny | sam2.1-hiera-small | sam2.1-hiera-base-plus | sam2.1-hiera-large` (`crates/engine/src/analysis/models.rs`). Face tracking can use the optional MediaPipe Face Landmarker.
- **Paint, Liquify and puppet pins** are commands; **Content-Aware Fill and Scene Edit Detection** run as background jobs with `wait` (Content-Aware Fill's PatchMatch and flow run on the GPU); **Auto-trace** is synchronous. `effectcraft-cli bench --roto` measures the trackers.

### Import formats (only what the code registers)

| Kind | Extensions / route | Source |
|---|---|---|
| Stills | `png jpg jpeg gif webp tif tiff bmp exr tga hdr psd psb pcraft svg pdf ai eps epsf epsi vectorcraft` (**21**; animated WebP as footage) | `crates/media/src/lib.rs` `STILL_EXTENSIONS` |
| PhotoCraft | `.pcraft` — footage (saved composite) or layered composition; 512 MiB input limit | `crates/media/src/pcraft.rs`, `crates/engine/src/interchange/pcraft_import.rs` |
| VectorCraft | `.vectorcraft` — read through the PDF it carries; the document must be saved with Create PDF-Compatible File | `crates/pdf/src/lib.rs` (`EXTENSIONS`, `Format::VectorCraft`) |
| Film scans | `dpx cin` (8/10/12/16-bit; log shown as stored) | `crates/media/src/dpx.rs` |
| Video | `mp4 m4v mov mkv webm mxf avi`; H.264, HEVC, VP9, AV1, ProRes, DNxHD, MPEG-2, MJPEG; MXF OP1a/OP-Atom; AVI import is partial (AVI 1.0/OpenDML: Motion JPEG, H.264, HEVC, uncompressed; no AVI output) | `crates/project/src/footage.rs`, `docs/file-format-parity.md` |
| Audio | `wav wave bwf aif aiff mp3 mp2 m4a aac flac ogg opus` — the list lives in the pinned shared media crate and is only re-exported here, so confirm on your install | `crates/media/src/lib.rs` (`AUDIO_EXTENSIONS`) |
| 3D models | `gltf glb obj stl fbx` (glTF: meshes/PBR/skins/animations; FBX 7.x: meshes/materials only) | `crates/media/src/lib.rs`, `crates/model/src/fbx.rs` |
| After Effects projects | `.aep`, `.aepx` via `file.importAep` or `file.import` (see above) | `crates/aep/src/import`, `docs/aep-import.md` |
| Data | `json csv tsv` as data footage (plain `file.import`; Lottie needs `file.importLottie`) | `crates/engine/src/cmd/file.rs` `DATA_EXTENSIONS` |
| Lottie | `.json`, `.lottie` via `file.importLottie`; export `file.exportLottie` | `crates/lottie/` |
| Timelines | `.xml` (FCP7), `.fcpxml`, `.otio`, `.edl`, `.aaf`, `.omf` | `crates/interchange/src/lib.rs` |
| Color / fonts | LUTs `.cube .3dl .csp .spi1d/.spi3d`, CDL; bundled + installed fonts, `EFFECTCRAFT_FONT_DIRS` | `docs/file-format-parity.md`, `crates/text/src/font_dirs.rs` |

Rec. 2100 HLG footage imports with Tone Map HDR to SDR on (`toneMapHdr`). Single-part OpenEXR tagged with ACES primaries imports as ACES2065-1 or ACEScg. Dolby Vision shows its base layer; profile 5 is refused (`docs/footage.md`).

`.json` through plain `file.import` is **data footage**, not Lottie. PSD/PDF/AI/EPS/PhotoCraft import as footage or as a composition (`importAs`). An image sequence is one numbered file with `sequence: true`, or a folder; a gap in the numbering holds the previous frame.

### Export formats

The Render Queue writes **14 formats** (`crates/project/src/render_queue.rs`, `OutputFormat::ALL`):

| Family | Formats |
|---|---|
| Video | H.264 MP4 (+AAC), HEVC MP4 (`hvc1`), AV1 MP4 (`av01`), ProRes MOV (Proxy→4444 XQ; 4444 with alpha), uncompressed 8-bit MOV, WebM (VP9 or AV1 + Opus) |
| Stills | PNG, JPEG, TIFF, OpenEXR (`exrCompression` × 10, `exrBitDepth` half/float — scan-line), Targa (24-bit RGB or 32-bit RGBA) sequences; animated GIF |
| Audio | WAV, AIFF (16-bit PCM) |

Render Settings/Output Modules cover quality, resolution, time span (**Work Area by default**), frame rate (a saved override is clamped to the supported rates), proxy use, overrides, colour depth, field rendering, motion blur, frame blending, skip existing frames, crop/ROI/resize (capped at 30 000 px per side), extra outputs, post-render actions and logs. The movie encoders tag the frames' own colour in the H.264/HEVC/AV1 bitstreams. **There is no Hardware Encoding output setting** — see the video-helper limitation.

- **Single frames** also export as a layered PSD (`comp.saveFrameAsPsd`) or a multi-layer OpenEXR (`comp.saveFrameAsExr`).
- **After Effects project** `.aep` via `file.exportAep` (subset with a loss report; `.aepx` is not written).
- **Lottie** `.json`/`.lottie` with a `warnings` list.
- **Timeline interchange** `.xml` (FCP7 default), `.fcpxml`, `.otio`, `.edl`, `.aaf`, `.omf` (OMF is audio-only). Pre-rendered layers land in an `EffectCraft-Media-*` folder beside the document; move them together. If the result's `hasTrimmedMedia` is true, the movies hold frames outside the trims (`docs/agents.md`).
- **Essential Graphics template `.ectemplate`** and **animation preset `.ecpreset`**.
