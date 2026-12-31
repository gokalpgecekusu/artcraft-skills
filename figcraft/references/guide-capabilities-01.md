# figcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

**Model and editing**
- Frames, groups, sections, masks, rectangles, ellipses, polygons, stars, lines, text, vector
  networks, boolean groups (`bool.subtractEach`/`intersectEach`), repeated groups (`repeat`,
  `object.applyRepeat`), components, sets, instances, slots, slices, **Markdown document layers**
  (`node.create {type: "document"}`) and board objects (`crates/doc/src/node.rs`).
- **Auto layout**: flow/wrap/grid, fixed/hug/`fr` tracks, spans, padding, gaps, sizing, min/max,
  absolute children, alignment, **Tidy sweep** (`layout.fixSweep`, `layout.detachAbsolutes`),
  drag-ring sibling reorder and **Suggest auto layout** (`crates/layout/src/lib.rs`).
- **Vector networks**: Pen/Pencil with desktop pen pressure, vector edit (bend, bucket, lasso, cut,
  eraser), shape builder, booleans, `vector.split`, per-point radius/caps/joins, variable-width and
  dynamic strokes, outline stroke, dashes, per-side strokes, stretch/scatter brushes, text on a
  path, pattern and per-region fills (`crates/engine/src/canvas/vectoredit/`, `crates/pathops/src/`).
- **Text**: in-place editing, mixed styles, auto width/height with max lines, truncation, variable
  font axes, OpenType features, super/subscript, lists, bidi/RTL, HarfRust shaping, missing-font
  stand-ins/downloads and custom stand-ins (`FIGCRAFT_FONT_STAND_INS`, `text.standIn`/`standIns`/
  `clearStandIn`), `font.replace`, `wordBreak`, `text.calculate`, `text.usedFonts`, kinsoku
  (`crates/engine/src/cmd/text.rs`, `crates/engine/src/fonts.rs`).
- **Design-language documents**: Markdown document layers render headings, lists, code fences and
  styled spans; links target layers (`figcraft://node/<id>`) and variables
  (`figcraft://variable/<id>`); `file.exportMarkdown` writes the source; MCP `design_documents` and
  `figcraft://markdown/{id}` return it whole; libraries publish guidelines; the in-app agent reads
  them (`crates/mcp/src/resources.rs`, `crates/engine/src/assets/library.rs`).
- **Paint and effects**: solid/gradient/image/pattern fills with adjustments and crop, blend modes,
  shadows, uniform/progressive blur, noise, texture, **glass**, **shader** (waves/rings/swirl/plasma
  or code with `time`/`pointer` in prototypes and Motion), masks, LCH/OKLCH; sRGB or Display P3
  (`crates/doc/src/props.rs`, `crates/render/src/{glass,backdrop,images}.rs`).
- **Image assets**: PNG, JPEG, WebP, GIF, TIFF, BMP, **HEIC/HEIF**, **AVIF**, 21 camera-raw
  extensions (developed once); `image.altText`, `image.cropRatio`/`cropZoom`, `image.resizeToFit`,
  REST source-rendition matching; **video fills** (MP4/MOV/M4V H.264, WebM VP9/VP8/AV1; desktop):
  file stored, first frame on canvas/exports, muted presenter/preview playback with
  Autoplay/Loop/Mute, play/pause/scrub in the fill picker
  (`crates/format/src/{raw,video,image_store}.rs`, `crates/ui-egui/src/widgets/video_fill.rs`);
  `image.vectorize`, `icons.sketch`, `image.editInPhotoCraft`/`image.syncEdits`.
- **Components and design systems**: mains, instances/overrides, sets/variants, boolean/text/
  instance-swap/slot properties, styles, variables (colour/number/string/boolean/**easing**) with
  modes, aliases, scopes and bindings, JSON/DTCG import, JSON/CSS/Tailwind/Dart/DTCG/**Uno** export,
  local/team libraries, REST relinking, library guidelines and stickers, variant multi-edit
  (`component.multiEditVariants`, `select.matchingVariants`), dependency map (`component.map`,
  `designSystem.open`), `variable.suggest`, `selection.createColorVariable`
  (`crates/engine/src/cmd/{component,variables_io}.rs`).
- **Design review** (deterministic): `design.audit` checks **26 rules** in **3 presets**
  (recommended, strict, accessibility), `design.fix` repairs `fixable` findings in one undo step,
  `design.assert` is a read-only CI gate, `design.configure` stores the file's rules;
  `inspect.contrast` gives a WCAG ratio against the backdrop (`crates/engine/src/design/`).
- **Motion**: per-page timeline (duration/fps/loop), **15 `motion.*` commands**, keyframes for 21
  properties plus gradient stops (transform, layout, opacity, radius, text size/spacing,
  fill/gradient, stroke, shadow, layer blur), clips with delay/duration/repeat/yoyo, 12 easing
  presets plus bezier/spring, saved animation styles, `motion.fromStates` (keyframes from two
  frames), audio tracks (`motion.audio`, WAV/AIFF/MP3/M4A/Ogg/Opus, played in the Windows/macOS
  preview) and export as GIF (default), MP4 (H.264+AAC), WebM (VP9+Opus), CSS, JSON or animated SVG
  (`motion.export`; `figcraft-cli export --format mp4|webm`); one undo step per edit
  (`crates/engine/src/cmd/animation.rs`). The timeline is not played in the presenter or on
  interactions, text does not animate by character/word/line, and Lottie is not exported.
- **Boards**: `file.newBoard`; **52 `board.*` commands**: stickies and stacks, **30 shapes with
  text** plus More shapes (44 outline kinds, five sets), connectors (bends, elbow/curved,
  re-attachable, reshapeable), code blocks (line-number gutter, 16 languages), mind maps
  (right/left/both/down, fold, paste topics, node images, `+` handles, drag-reparent, outline),
  **washi tape**, **stickers** (6 built-in plus library stickers; list with `board.stickers`),
  link cards, **Mermaid flowcharts**
  (`board.mermaid`, MCP `mermaid_to_board`), **@mentions**, emotes, ink pens/lasso and erasers,
  stamps, labels, tables with CSV in/out, **five templates**, timer with timer music, voting with
  prompts, plugin widgets (`crates/engine/src/boards/`, `crates/doc/src/board*.rs`). `.jam` export
  is boards-only and experimental (`file.export {format: "jam"}`, `figcraft-cli export --format jam`).
- **Prototyping**: **13 triggers**, **12 actions** (including video play/pause/mute/skip), **8
  transitions**, **13 easings/springs**, video playback options, interaction timing bound to
  number/easing variables, flows, device-framed presentation, touch, pop-out preview pane, copy
  prototype link from the preview pane, and **HTML export** as one offline file (click/press, hover,
  enter/leave and delay navigation, variables, conditionals, transitions; other triggers, overlays,
  scrolling and colour variables warn) (`crates/doc/src/proto.rs`,
  `crates/engine/src/cmd/file/export_html.rs`).
- **Handoff / Developer Mode**: ready-for-dev, Changed detection, annotations, measurements,
  inspect-only canvas, generated code for CSS, HTML, React, Vue, Leptos, Tailwind, SwiftUI, **UIKit**,
  Compose, **Android XML**, ArkUI, Flutter, Uno C# and raw templates, code connect, design context,
  asset handoff, visual compare, component map and `inspect.exportUno` (C# plus PNG assets)
  (`crates/engine/src/dev/`, `docs/dev-mode-parity.md`).
- **In-file review**: comment threads, named versions, `version.compare` (and `dev.compare`:
  a selected layer against a saved version), branches with
  review/merge, message bell (`crates/doc/src/comments.rs`, `crates/engine/src/sharing/branches.rs`).
- **In-app AI agent**: an Agent tab runs an external model — signed-in Claude Code/Codex/OpenCode
  CLI, or an API key for Anthropic, OpenAI, OpenCode Go/Zen, OpenRouter, DeepSeek, Ollama or LM
  Studio — over the same MCP tools, with Ask/Auto modes, a tone dial, five built-in skills plus
  Markdown skills, selection/@ context, screenshots, variants and history; it reads Markdown design
  documents; Developer Mode gives it a read-only tool set; `object.renameFromContent` and
  `vector.generate` need an API-key model (CLI agents are refused), and API-key turns stop after 60
  model steps unless `FIGCRAFT_AGENT_MAX_STEPS` (1–10000) changes it (`crates/agent/`,
  `docs/harness.md`). Not in the browser build.

**Formats it opens**
- `.figcraft` (native zip or bare `document.json`); `.json` (FigCraft JSON or Figma REST file JSON
  with optional local variables JSON and `images/<imageRef>.*`; `convert --library <path>` relinks
  REST-imported library instances) (`crates/format/src/{lib,rest}.rs`).
- `.fig` and FigJam `.jam` — best-effort (`craft-fig`); `.jam` opens as a board reading stickies,
  all 30 shapes with text, connectors, code blocks, stamps, tables and sections as native board
  items; an import report lists changes (`crates/format/src/fig.rs`).
<!-- os:macos -->
  Offered under macOS Open With (`packaging/macos/Info.plist.in`).
<!-- os:end -->
<!-- os:windows -->
  Offered under Windows Open with (`packaging/windows/figcraft.wxs`).
<!-- os:end -->
- **`.sketch`** (48+) and **`.penpot`** (2.x ZIP), best effort; **`.xd`** best effort (artboards,
  groups, shapes, paths, paints, shadows, blurs, clip paths, images, styled text; no components or
  prototype links) (`crates/format/src/{sketch,penpot,xd}.rs`, `docs/file-format-parity.md`).
- `.svg` editable frame (drawing scales with its frame; `crates/svg/src/lib.rs`); `.csv` dropped or
  `file.import`ed onto a board as an editable table (≤50 × 20 cells, 4 MiB; `load.rs`).
- Images: PNG, JPEG, WebP, animated GIF, BMP, TIFF, **HEIC/HEIF**, **AVIF**, **21 camera-raw
  extensions** (`crates/format/src/raw.rs` `EXTENSIONS`). **Video fills**: `.mp4`, `.mov`, `.m4v`
  H.264 and `.webm` VP9/VP8/AV1, desktop-only (`crates/format/src/video.rs` `EXTENSIONS`).
  **Timeline audio**: WAV, AIFF, MP3, M4A (AAC/ALAC), Ogg Vorbis, Opus ≤10 minutes
  (`crates/format/src/audio.rs`). PDF is **export-only**; no PDF import, HEVC video, video sound or
  `.deck` input/output (`docs/gaps.md` 12).

**Formats it writes**
- `.figcraft` — zip: `document.json` (compact `mirror`/`vectors` records still legacy-readable;
  plugin data, Markdown documents, easing variables, animation styles), raw images/video/audio under
  `images/<sha256>`, optional `thumbnail.png`, `versions/`, `branches/`, `library/`; staging file +
  one atomic rename, streaming save, lazy images, `recovery/images.json` for recovery copies
  (`crates/format/src/lib.rs`, `crates/format/src/{streaming_save,version_store,image_store,images_beside}.rs`,
  `crates/format/src/compact/`).
- `.svg`, `.png`, `.jpg`/`.jpeg`, `.webp`, `.pdf`, `.xml` (Android Vector Drawable), `.fig`
  (`crates/doc/src/props.rs`, `apps/figcraft-cli/src/files.rs`); `.pdf` = one page per top-level
  frame, selectable text, links, bleed/crop marks, naive CMYK and `--output-intent` naming
  FigCraft's conversion ICC profile (`crates/pdf/src/lib.rs`).
- **`.jam`** — board as FigJam, experimental: stickies, 30 shapes, connectors, mind maps (as
  frames/connectors where needed), rest as `.fig`; ink, tables, code blocks, stamps, stickers,
  washi tape, link cards become plain layers with notes (`--strict` refuses); design files refused;
  not checked in FigJam (`crates/engine/src/cmd/file/export.rs`).
- **`.csv`** — board table cells or one row per sticky (`file.export {format: "csv"}`; RFC 4180,
  `Text, Color, Author, Stamps` header); **`.md`** — `file.exportMarkdown` verbatim; **`.penpot`** —
  Penpot 2.x archive (`crates/engine/src/cmd/file.rs`, `crates/format/src/penpot.rs`).
- **`.html`** — page prototype as one offline file: visible top-level frames as images,
  click/press/hover/enter-leave/delay navigation and links, variables/conditionals, transitions
  (Smart Animate as dissolve); other triggers, overlays, scrolling and colour variables warn
  (`file.exportPrototypeHtml`, `crates/engine/src/cmd/file/export_html.rs`).
- **Motion exports** — `motion.export` writes animated GIF (default), H.264 MP4, VP9 WebM, CSS
  keyframes, versioned JSON or animated SVG; `figcraft-cli export --format mp4|webm` writes
  MP4/WebM (`crates/engine/src/cmd/animation.rs`).
- **App-project layouts** — `figcraft-cli export --layout flutter|ios|android` (or
  `file.exportLayers {layout}`) writes PNGs into `2.0x`/`3.0x` folders, `.imageset` +
  `Contents.json`, or `drawable-mdpi` … `-xxxhdpi` (`crates/engine/src/cmd/file/app_layout.rs`).
- `.json` is written by `figcraft-cli convert`/`run --out`, **not** the app's Save; design tokens by
  `variable.export` (`crates/engine/src/cmd/file/save.rs`, `crates/format/src/dtcg.rs`).
- `--strict` on `export`/`convert`/`run --out` writes nothing and exits 1 when a `.fig`, `.jam`,
  `.penpot`, XML, `.mp4` or `.webm` writer would omit or change content (`docs/file-format-parity.md`).
