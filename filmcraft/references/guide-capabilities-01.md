# filmcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

### Editing (implemented)

- Three-point editing: Source monitor In/Out → `source.insert` (`,`) / `source.overwrite` (`.`); `sequence.lift` (`;`) / `sequence.extract` (`'`) — both put the removed range on the clipboard. Trim tools and modes: ripple, roll, slip, slide, rate-stretch, razor (`timeline.razor`), Trim Monitor plus deterministic dynamic trimming (`trim.shuttle` / `trim.tick` / `trim.shuttleStop` / `trim.playAround`).
- **Slip Monitor**: while the Slip tool drags a clip, the Program monitor shows the previous clip's Out, the slipped clip's new In and Out, and the next clip's In, with source timecodes and the slip offset. The read-only query **`timeline.slipPreview {clip, delta|deltaFrames}`** returns that four-up (`previous`/`in`/`out`/`next` each with `mediaTime`, `mediaFrame`, `sourceTimecode`), the clamped `delta`, `offsetFrames`, `atLimit` and the linked clips; it changes nothing and makes no undo step (`crates/engine/src/slip.rs`, `crates/ui-egui/src/panels/slip_monitor.rs`; command in `crates/engine/src/commands.rs`).
- Add Edit (⌘K), ripple delete/close gap, nesting, markers with colour/name/duration and `markers.exportCsv`, scene edit detection, subclips, sync/merge clips, multicam source sequences with live angle switching (`multicam.selectCamera1..9`, `crates/engine/src/multicam.rs`).
- `edit.selectAll` selects clips **and** captions; Clear / Ripple Delete remove both in **one undo step**.
- `timeline.move` takes time objects `{clip, track, time}` (ticks or `{"seconds"|"frame"|"timecode"}`); a bad entry is refused by its index, never skipped.
- **Exact integer time**: 254 016 000 000 ticks per second (`crates/time/src/lib.rs`, a re-export of `craft_timeline::time`); commands accept `ticks`, `seconds`, `frame` or `timecode`.
- Undo is copy-on-write snapshots with a **200-step history limit**; History-panel pruning (`history.deleteRedoable`, `history.clear`).
- Work area bar and duplicate-frame markers (`sequence.workAreaBar`, `sequence.setWorkArea*`, `sequence.showDuplicateFrameMarkers`, `sequence.duplicateFrames`).
- Four shortcut presets (FilmCraft Default, Premiere Pro Compatible, Final Cut Pro Compatible, Avid Media Composer Compatible; `BUILTIN_PRESETS: [&str; 4]`, `crates/engine/src/shortcuts.rs`). **A chord only matches with exactly its modifiers** — synthetic `ui.key` calls must carry the chord exactly.
- **11 built-in workspaces** (`WORKSPACES: [&str; 11]`, `crates/ui-egui/src/dock.rs`): Editing, Assembly, Color, Effects, Audio, Captions and Graphics, Vertical, **Script**, Learning, Review, All Panels; **29 dockable panel kinds** (`PanelKind::ALL: [PanelKind; 29]`). Chords: `Alt+Shift+1..8` = Editing, Assembly, Color, Effects, Audio, Captions and Graphics, Learning, Review; `Alt+Shift+0` resets; Vertical / Script / All Panels have no chord (`crates/ui-egui/src/menus.rs`, `crates/ui-egui/src/panels/keyboard.rs`). Docking/floating is scriptable (`window.dockPanel`, `window.floatPanel`, `window.dockAction`).

### Lined Script

- Window ▸ Lined Script (`window.panel.Script`, workspace item **Lined Script** = the `Script` workspace, `crates/ui-egui/src/panels/script.rs`, `crates/ui-egui/src/menus.rs`). A Script is a project item (`ItemKind::Script`) that stores screenplay rows, **setups (slates)**, **takes** bound to rows (candles), **script marks** with source times, per-row colours, offscreen lines and independently positioned thumbnails (`crates/project/src/script.rs`).
- **29 `script.*` commands** (`crates/engine/src/script_commands.rs`): `script.create` / `importText` (text content, not a path; ≤4 MiB, ≤50 000 rows, ≤16 KiB a row) / `inspect`, row editing (`editLine`, `splitLine`, `mergeWithPrevious`, `insertLine`, `deleteLine`, `pasteText`, `pasteSection`, `copySection`, `setLabel` for scene/page), setups (`addSlate`, `deleteSlate`, `shiftSlate`, `moveThumbnail`), takes (`addTake`, `deleteTake`, `moveTake`, `setCoverage`, `setThumbnailTime`, `setTakeStyle`, `rebindTake`), and marks (`addMark`, `setMarkTime`, `moveMark`, `deleteMark`, `cueMark`, `cueLine`). `script.cueMark` / `script.cueLine` cue the Source monitor without editing.
- A take's source is a media clip, a resolvable subclip or a multicamera source sequence; anything else is refused (`allowed_source`). Rebinding reconnects by original source id or footage fingerprint, never by file name; relinking media that has Script marks needs explicit review (`confirmScriptSameFootage`).
- Not implemented in the Script panel (per `docs/script-window-settings.md`): font family, word-wrap toggle, pre-roll, Show Frames, take filtering, continuous interpolated playback, hold slates onscreen, white background, and most context-menu items.

### Colour, effects, motion (implemented; some effects approximate)

- **Color Grading** (effect id still `lumetri`): Basic Correction, Creative looks, RGB + hue/sat/luma curves, three-way wheels, HSL Secondary, Vignette; LUT import/export for `.cube` (1D/3D/shaper) and `.3dl`. `lumetri.exportCube {clip?, path, size=33}` bakes the clip's grade to a 3D `.cube` (2..65 lattice, Rec. 709 without wide gamut only) and names what it could not hold in `leftOut` (`crates/engine/src/color.rs`, `crates/render/src/lumetri_cube.rs`).
- **10 camera log curves** — S-Log3, V-Log, Canon Log 2/3, LogC3, LogC4, Apple Log, D-Log, F-Log and F-Log2 (`LogCurve::ALL: [LogCurve; 10]`, `crates/color/src/log.rs`).
- **93 video effects across 16 folders**; **53 audio effects**; **84 video transitions in 10 folders plus 21 Legacy** (112 `tr(` definitions, 7 Obsolete) (`crates/project/src/effect/vfx.rs` asserts 93 / 16, `crates/project/src/effect/audio.rs`, `crates/project/src/vtransition.rs`); **27 blend modes** (`BLEND_MODES`, `crates/project/src/effect.rs`; the README still says "26").
- Effect names resolve through aliases: Premiere/After Effects names, Spanish display names and the retired "Lumetri"/"Lumetri Color"/"Color Grade" labels (`resolve_effect_alias` in `crates/engine/src/commands.rs`, `find_effect_by_name` in `crates/project/src/effect.rs`). `effects.apply` appends at the end of the stack and refuses a video effect on an audio-only selection.
- Compositing: wgpu GPU compositor (Metal/Vulkan/DX12/WebGPU) with a CPU reference renderer; Push transitions are drawn on the GPU during export. **Approximate, not exact**: Warp Stabilizer is 2-D, Morph Cut has no face tracking; AI effects (Object Mask, Generative Extend) do not exist.

### Audio (implemented)

- Loudness meters to ITU-R BS.1770 / EBU R128, matching ffmpeg's `ebur128` to 0.1 LU.
- Own DSP: EQ, filters, dynamics, true-peak limiter, delay, reverb, DeNoise, DeHummer, pitch shift; keyframable, latency-compensated (`crates/audio-dsp`).
- Audio Track Mixer / Clip Mixer with faders, pan, five insert slots per track, sends, submixes, Read/Latch/Touch/Write automation; Essential Sound (Dialogue/Music/SFX/Ambience, loudness auto-match, ducking) via `essentialSound.*`.
- Audio-clock playback and voice-over recording with punch-in; a failed audio output is reopened every 2 s while playing (`apps/filmcraft/src/audio.rs`).
- **Text-to-speech**: built-in Basic Female / Basic Male formant voices always work; the **Kokoro-82M natural voices are in official packages** (feature `neural-voices`, 9 US English voices, 336 MB package downloaded on first use via `tts.downloadVoices`) and are absent from a plain `cargo build` (`packaging/macos/package.sh`, `crates/engine/src/narration.rs`).

### Titles, graphics, captions, transcripts (implemented, with build gates)

- Text engine (OpenType shaping, kerning, ligatures, bidi), Type/Shape/Pen tools, graphic clips with text/shape layers, `.fcgt` graphics templates. `.mogrt` is refused by design.
- Caption tracks in Subtitle / CEA-608 / CEA-708 / Teletext. Import and export **7 formats** — SRT, WebVTT, SCC, MCC, EBU STL, TTML, DFXP — implemented by **craft-captions** in craft-libs and re-exported; FilmCraft keeps the track mapping, creating-program name and burn-in (`crates/captions/src/lib.rs`, `crates/captions/README.md`). SCC/MCC export warns which characters it dropped; TTML/DFXP write `xml:lang`; the export dialog offers a caption track picker.
- Text-based editing: import a transcript with `transcript.set`; **`transcript.generate` needs a `whisper` build**, and official packages do not enable it.
- Interface localisation: English + **16 catalogues** (bs, cs, de, es, fr, id, it, ja, ko, pl, pt-BR, ru, sv, tr, uk, zh-CN) = **17 languages** (`crates/ui-egui/src/i18n/*.tsv`).

### Import and open (implemented — exact lists)

- Extension lists are code, not docs (`crates/media/src/lib.rs`):
  `STILL_EXTENSIONS = png jpg jpeg gif webp tif tiff bmp tga dpx exr hdr dng psd`;
  `AUDIO_EXTENSIONS = wav wave bwf aif aiff mp3 mp2 m4a aac flac ogg opus`;
  `VIDEO_EXTENSIONS = mp4 m4v mov mkv webm avi mxf mts m2ts m2t ts mpg mpeg vob mod tod m2v m1v mpv 3gp y4m apv`.
- Container openers, in order (`crates/codecs/src/lib.rs`): MP4/MOV, Matroska/WebM, MXF, Ogg, MPEG-TS/PS + MPEG-1/2 ES, APV, AVI, Y4M, standalone audio; plus a streaming `reader_openers` registry. The containers themselves (AVI/OpenDML, MPEG-2 systems, MXF, Ogg) live in **craft-media**; `crates/{isobmff,matroska,bitstream}` are re-export shims.
- **PSD opens as the flattened composite** via `craft_psd` (grayscale or RGB, 8/16 bits kept at 8, raw or PackBits rows, merged transparency unblended from white); PSB, CMYK, Lab, indexed, bitmap, duotone, 32-bit and ZIP-compressed documents are refused (`crates/media/src/still/psd.rs`). HEIF/HEIC, AI/EPS and ICO still do not open.
- Video decoded: H.264 (8-bit 4:2:0 software; High 10/4:2:2 only through OS hardware), HEVC Main/Main 10, VP8, VP9, AV1, ProRes, DNxHD/HR, MPEG-2/1, MJPEG, APV, uncompressed QuickTime. The pure-Rust decoders come from **craft-video** (`crates/codecs/src/lib.rs` builds its 11 factory table from them).
- Audio decoded: AAC-LC and HE-AAC (craft-audio, SBR included), AC-3, E-AC-3 (partial — 5.1 core), Opus, Vorbis, MP1/MP2/MP3, FLAC, ALAC, PCM. Standalone **MP3** files decode through `craft_audio::decode`; other standalone compressed audio still uses the Symphonia bootstrap (`crates/codecs/src/audio.rs`). The AAC/AC-3/MPA/Opus/FLAC decoders and the FLAC/MP3 encoders come from **craft-audio** (`Cargo.toml`).
- Stills incl. EXR (scan-line none/RLE/ZIPS/ZIP/PXR24 via `craft-exr`), DPX (`craft-dpx`), Targa (`craft-tga`), Radiance HDR (`craft-hdr`), TIFF incl. uncompressed/PackBits YCbCr (`craft-tiff`), DNG/CinemaDNG (uncompressed, lossless JPEG via `craft-raw`, and lossy JPEG Compression 34892), PSD. Image sequences: `file.importImageSequence`, CLI `probe --image-sequence`. **Uncompressed and PackBits YCbCr TIFF stills apply their Orientation tag**.
- Effect presets are importable media: `.prfpset` (Premiere XML, plain or gzip) and FilmCraft JSON preset packs, sniffed by content in `file.import`, imported through `presets.import`, and auto-scanned from `<data dir>/Effect Presets` by `presets.scan` (`crates/engine/src/prfpset.rs`).
- A file FilmCraft cannot decode still imports, and the **Unreadable badge explains why** — Apple Intermediate Codec is named instead of `Unknown` (`crates/codecs/src/lib.rs`).
