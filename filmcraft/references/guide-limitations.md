# filmcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

Do not assign these to FilmCraft; they are absent from the code or gated off in releases.

- **`.prproj` cannot be opened or written.** Premiere work comes in through FCP7 XML, AAF, OTIO — or, for effect presets only, `.prfpset`.
- **No plug-in hosting**: no VST3/Audio Units, OpenFX, UXP or Adobe plug-in APIs.
- **Delivery codecs**: H.264 (up to High 10 / High 10 Intra software, 8- or 10-bit 4:2:0), ProRes, DNxHR, APV, MJPEG, MP3 (CBR only), FLAC/AAC audio. **H.264 High 4:2:2, High 4:4:4 Predictive and lossless H.264 do not exist**; HEVC needs hardware; **AV1 has no encoder anywhere**; no MPEG-2/DVD/Blu-ray/DCP, no WMV/FLV writes, no interlaced encoding. MP3 has no VBR, Xing/LAME gapless tag, ID3 metadata or short-block switching.
- **Camera RAW is DNG only**: no R3D, ARRIRAW, Sony RAW/X-OCN, Canon RAW, BRAW, ProRes RAW, JPEG 2000/XS MXF. DNG **raw development settings** (white balance, exposure, demosaic quality, reduced-resolution target, opcodes) exist only as a crate API (`ProcessOptions` in `crates/dng/src/options.rs`); **schema v18 is reserved for them upstream and this build does not implement them** — import always develops at the file's as-shot settings.
- **10-bit / 4:2:2 camera H.264 and HEVC decode only through OS hardware** — High 10 support is *encode*.
- **Stills that will not open**: HEIF/HEIC, AI/EPS, ICO, PSB, CMYK/Lab/indexed/32-bit/ZIP-compressed PSD. **PSD does open** as the flattened composite. EXR is scan-line only; PIZ/B44/DWA, tiled, deep and multi-part EXR are refused.
- **No caption codecs embedded in the video stream** — burn-in and sidecar export only.
- **One project at a time.** Sequences open in Timeline tabs; there are no Productions.
- **Saved media locations exist only in files written by v0.21.1 or later.** A v0.21.0 `.fcproj` copied away from its media opens offline and needs Link Media once; saving it again at v0.21.1 stores both locations. The saved absolute path is a fallback, not a copy — media is still never embedded.
- **Speech to text is off in official builds** (`transcript.generate` says so); import a transcript with `transcript.set`. **Kokoro natural TTS voices are on in official packages** (downloaded on first use) and missing only from a plain `cargo build`.
- **Export destinations beyond "Media File" do not exist.** The code registers exactly one, `export.destination.mediaFile`.
- **External video output is a stored preference only.** **Enable External Video Output** (`playback.enableTransmit`) stores a toggle with nothing behind it (`crates/engine/src/settings/schema.rs`).
- **AI features are minimal**: no Object Mask, Generative Extend, media-intelligence search, caption translation, model-based Enhance Speech or auto colour.
- **Lined Script is partial** — no font family, word-wrap toggle, pre-roll, Show Frames, take filtering, continuous interpolated playback or white canvas; see `docs/script-window-settings.md` for the exact pending list.
- **UI/UX gaps**: Productions, the Search panel, Effects-panel custom bins, inline caption/transcript segment editing and source transcripts remain. `docs/ui-parity.md` and `docs/gaps.md` have repeatedly lagged the code.
- **Windows and Linux are far less tested than macOS**; **the web app shell is incomplete**; FreeBSD aarch64 is not in the release.
- **Performance**: colour grading, keys and export rendering run on the CPU; GPU compositing is partial (Push transitions export on the GPU).
- **Container, codec and other shared behaviour lives in craft-libs**: everything craft-libs owns (see Overview) is a pinned dependency, not readable in this repo.
- **Known doc drift (trust the code)**: README "26 blend modes" (code 27), "around 30 transitions" (code 84 + 21 Legacy), the README layer table and `docs/architecture.md` still list deleted crates (`dnx`, `h264enc`, `apv`, `av1`, `mpeg2v`, …); `docs/roadmap.md` M6 still says "24 built-in presets" (code 45); `file.exportMedia`'s `audioCodec` doc omits `mp3`.
