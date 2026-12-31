# lightcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

Read this before assigning work. Each item is the project's own admission or a code path that is absent.

**Raw and colour**

- **Camera colour is estimated, not measured.** Raws start from a per-file fit to the camera JPEG, the **13** bundled profiles, the user's own `.dcp` profiles, 52 spectral matrices, or a neutral fallback; measured ΔE against the camera JPEG is 2.9–10 (`docs/gaps.md` #1).
- **No bundled lens database.** In-file data plus a lensfun XML database downloaded on request (56 files, ~5 MB, pinned) or read from `LIGHTCRAFT_LENSFUN_DIR`; Adobe's 3,635 profiles are never used. lensfun matching is automatic (the by-hand `photo.chooseLensProfile` picker only offers what the database has for that mount), raws only, no fisheye, and not validated against real photos (`docs/gaps.md` #8; `docs/lens-profiles.md`).
- **Preview-only raws**: Nikon High-Efficiency (HE / HE★) NEF, several CRX variants, compressed Samsung SRW, ARQ pixel shift, IIQ / Hasselblad-compressed / X3F / KDC / DCR / GPR, PowerShot G5 and pre-CIFF CRW, and compressed ORFs the shared decoder cannot read (`docs/gaps.md` #2, #6, #7, #20; `docs/orf-compression.md`).
- **PSD/PSB import is the merged composite only** — no layers or layer styles; LightCraft writes flat PSDs (`crates/codecs/src/psd.rs`).
- **Render fidelity is partial**: tone, highlights, texture/clarity/dehaze, noise reduction and sharpening are tuned by eye or fitted to charts (V18 measures Whites, curves, mixer and grading against Camera Raw), so edits imported from Lightroom will not look identical (`docs/gaps.md` #1, #3). Blown-out samples are excluded before white balance and smart previews of out-of-date raws are rebuilt once, so existing edits can shift slightly along sharp white edges (`docs/whats-new.md`).

**AI and enhancement**

- **AI masks**: Sky, Subject and Background use SAM 3 when installed or a remote worker is configured, and fall back to legacy heuristics otherwise (People and Landscape kinds are heuristics); **Object**, **Describe** and Lens Blur's Find Subject need SAM 3. The 3.44 GB model is **not bundled**; the default download-mirror list is empty (`crates/segment/src/fetch.rs:46`), so the in-app download needs `LIGHTCRAFT_SAM3_MIRRORS` (or `models/sam3-mirrors.txt`) or a manually installed folder. SAM 3 can use the GPU (`segment.settings {runOn}`); without weights Sky/Subject/Background keep the legacy estimates (`docs/ai-masks.md`; `docs/gaps.md` #5).
- **AI Defringe ships no model either.** It only works after the user installs a compatible ONNX file in Settings ▸ AI Defringe; there is no bundled or downloadable defringe model, no GPU path, and the correction is per photo (Auto Sync does not copy it) (`crates/engine/src/aidefringe.rs`; `docs/ai-defringe.md`).
- **AI Denoise ships no trained-network weights**: it works out of the box only because the default is a **built-in classical BM3D** filter; an installed ONNX model or the pinned RawNIND Bayer download (**CC BY 4.0**, model ID `rawnind-bayer-rawmakase`, consent first; `rawnind-bayer` darktable installs keep their assignments) can replace it per photo or as the default. Bayer RAW only, no X-Trans, and not on merged linear DNGs (`docs/denoise.md`; `docs/gaps.md` #11, #29).
- **Convert Negative is CPU-only**: the panel, menu, commands and 24 controls exist, and GPU renders run that stage on the CPU; there is no `section.negative` command; a scan with no tonal range converts without a measurement and is reported in `notMeasured` (`docs/convert-negative.md`).
- **Lens Blur is partial**: no AI depth map (so no Focal Range, focus picker or Visualize Depth), no bokeh shapes, and no `crs:` XMP mapping; the blur is a distance-from-focus stand-in, not depth (`docs/parity-checklist.md` `LR-EDIT-LENSBLUR`).
- **Absent: Super Resolution, Raw Details, content-aware/generative remove, reflections and distraction removal** (`docs/gaps.md` #11, #12).

**Output and interchange**

- **Print** lacks identity plate / watermark / photo-info overlays (beyond Page Options), Cut Guides, Auto Layout for *Custom* Package, printer-driver Page Setup, direct printer output and JPEG output; it produces a colour-managed PDF (`docs/gaps.md` #15).
- **HDR display (EDR / Windows HDR) is not implemented**: HDR editing works but you edit blind on an HDR monitor (`docs/gaps.md` #14).
- **Slideshow** has playback, layouts, overlays, titles, templates and PDF/JPEG/AV1 export, but no music and no dedicated module editor (`docs/gaps.md` #16).
- **Lightroom catalog migration is one-way and approximate**; backup `.zip` import and `fileTypes` filtering are supported, but unsupported Adobe profiles/AI settings are archived (`docs/lightroom-catalog-import.md`; `docs/gaps.md` #13).
- **No custom ICC output profile**, and **Render to DNG** exists only as the export format `rendereddng`, not as a catalog command; **AVIF exports carry no XMP** (Exif only) (`docs/gaps.md` #25; `docs/xmp-interop.md`).
- **AVIF import is native-only** (wasm/web has no AV1 decoder, and the shared web picker hides `.avif`); the in-repo format table lists AVIF import as missing — the code disagrees (`docs/file-format-parity.md:23`; `crates/codecs/src/avif_decode.rs`).

**Do not assign**

- Video (playback, trim, edits, export): a `Video` media kind exists in the catalog model, but the importer's extension list is stills-only and there is no playback or editing path (`crates/catalog/src/model.rs`; `crates/engine/src/import/files.rs`; `docs/gaps.md` #18).
- Book module, publish services, tethered capture, Lightroom plug-ins / SDK; no HDR display. The **Map module** is partial: the Map view, geotagging, saved locations with folders, offline place-name search and filters work, but there is no online address search and no keyless Esri imagery (`docs/gaps.md` #14, #16, #17, #19; `docs/map.md`).
- **No document file format.** There is no "save as" for an edited photo: the library folder is the unit of persistence and edits live in the catalog and/or an XMP sidecar (`crates/engine/src/library.rs:1-22`).
<!-- os:macos -->
  The macOS bundle declares **no** `CFBundleDocumentTypes` (`Info.plist`).
<!-- os:end -->
<!-- os:windows -->
  The Windows installer registers no file types for opening (`packaging/windows/lightcraft.wxs`).
<!-- os:end -->

**Platform, quality and docs**

- Per-model verification is thin: **557 of 1,446** Adobe models verified (39%), ~86% of photographers on a verified body (`docs/gaps.md` #10); the model table predates the shared compressed-ORF support.
- Linux runs the full suite, FreeBSD nightly and Windows only its Windows-only crates (cross-compiled, run on windows-latest); macOS and Windows package builds do not run the full suite, and Windows/Linux GPU paths are only partly proven (`docs/gaps.md` #9, #27).
- Localization is partial; lower-layer errors stay English; no RTL or complex-script shaping (`docs/localization-parity.md`). Accessibility is partial (`docs/gaps.md` #23).
- **Docs that disagree with code (trust the code):** ROADMAP and target-app-parity print 83.2%/546 vs the generated checklist 83.9%/554; `crates/codecs/Cargo.toml:41-44` says releases don't ship the `heif` feature while `packaging/macos/package.sh:66` passes it; `docs/gaps.md` #21 names Vietnamese as absent although it ships; `docs/gaps.md` #8 says there is no lens profile picker although `photo.chooseLensProfile` exists; `docs/file-format-parity.md:23` says AVIF import is missing; `docs/sony-lens-corrections.md` cites `crates/raw/src/vendor/arw_lens.rs`, which has moved into `craft-raw`; `docs/raw-parity.md` headline counts predate the shared compressed-ORF support.
