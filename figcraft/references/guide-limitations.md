# figcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

**Partial** means it exists but is visibly incomplete; the rest are **not implemented** or **claimed
only**. Treat these as hard constraints.

- **No real-Figma-file validation.** Every `.fig` corpus is synthetic; import/export are "best
  effort", unchecked against representative real documents (`docs/gaps.md` 1, 3).
- **No Figma plugin compatibility.** Only FigCraft's WASM plugins (API 16), not JavaScript Figma
  plugins; no public catalogue or accounts (`docs/plugins.md`, `docs/gaps.md` 6).
- **No generative image/video media** (image generation, AI fills). The in-app Agent tab is an
  assistant driving the same commands (needs an external model); `vector.generate` and
  `object.renameFromContent` are API-key-model helpers, not media generators; the Agent tab is absent
  in the browser. `design.audit` is a deterministic rule engine, not a taste oracle
  (`docs/harness.md`, `docs/gaps.md` 11, 19).
- **No spell check** (`docs/gaps.md` 11).
- **Missing formats:** PDF import, HEVC video, video sound, `.deck` export. `.jam` export is
  experimental, boards-only, checked only by reopening in FigCraft: mind maps convert to
  frames/connectors where needed, and ink/tables/code blocks/stamps/stickers/washi tape/link cards
  become plain layers with notes (`docs/file-format-parity.md`, `docs/cli.md`).
- **Video fills are narrow:** MP4/MOV/M4V H.264 and WebM VP9/VP8/AV1 only (desktop); first frame
  on canvas/exports; presenter/preview plays muted (Mute is state only) with Autoplay/Loop/Mute
  options; video triggers/actions work; HEVC and sound are missing; no browser decoder
  (`crates/format/src/video.rs`, `docs/gaps.md` 12).
- **Motion still stops short:** the timeline is not played in the presenter or on interactions;
  text does not animate by character/word/line; no Lottie; MP4/WebM export and timeline sound are
  desktop-only, timeline audio silent in the browser, Linux and FreeBSD
  (`docs/prototyping-parity.md`, `docs/gaps.md` 33).
- **Boards are still partial:** no board audio/huddles, board AI, community/imported shape
  libraries, sticky sorting, PDF placed on a board, saving templates, table grabbers or multi-cell
  selection; mind maps are not read from `.jam` (`docs/boards-parity.md`, `docs/gaps.md` 24).
- **Design review is bounded:** `design.audit`/`fix` stop at a node `limit` (default 50,000) and
  report `truncated`; `design.assert` fails when it could not check a requested rule; `fixable:
  false` findings need judgment; `variable.suggest` candidates need review
  (`crates/engine/src/design/`).
- **Screen-size versions are explicit only:** no breakpoints are stored or inferred
  (`responsive.list`, `design_context`; `docs/dev-mode-parity.md`).
- **Multiplayer is a preview:** live sessions, cursors, chat, spotlight, emotes/high-fives,
  per-person undo, shared branches, embeds, link expiry, self-hosted `figcraft-server`, team
  lists/workspaces and team libraries, but **no accounts/teams**; join-code shares are plain
  `ws://` (off-loopback hosts use pinned TLS), server files unencrypted and share links have no
  passwords (`README.md` › Privacy, `docs/collab-protocol.md`, `docs/gaps.md` 2, 28).
- **Prototype tail:** no sound; controller buttons read on Windows and in the browser only; Motion
  timeline not played in presenter/interactions; interactions not in generated code
  (`docs/prototyping-parity.md`, `docs/gaps.md` 41).
- **Developer Mode tail:** no third-party integrations; VS Code extension out of scope (MCP/control
  serve editors); code generation covers 14 languages/templates including UIKit, Android XML and Uno
  C# Markup, and `inspect.exportUno` writes C# plus assets, but Uno layer code does not read
  variables' theme resources, and the file-name field still edits in Developer Mode
  (`docs/dev-mode-parity.md`, `docs/gaps.md` 16).
- **CPU canvas, sRGB screen:** Display P3 documents show sRGB-clipped with a gamut warning and
  soft-proof striping (`docs/hardware-parity.md`).
- **Export limits:** SVG and PDF refuse a tree deeper than 256 descendant levels; PDF `--cmyk` is
  naive and `--output-intent` describes that conversion, not a press; SVG/PDF/XML are always sRGB;
  JPG quality and `colorProfile` have no CLI flag (use `file.export`/MCP `export`); `--strict` covers
  `.fig`, `.jam`, `.penpot`, XML, `.mp4`, `.webm` (`docs/file-format-parity.md`).
- **Screen readers have never been run** against the app; every desktop window publishes an
  accessibility tree, the browser build has none (`docs/gaps.md` 22).
- **Localization status is unmeasured:** **28 catalogs** in `crates/ui-egui/locales/`; quality is
  not measured (`docs/localization-parity.md`).
- **Menu-breadth numbers drift:** `docs/parity-checklist.md` says **218 / 218** and **783
  commands**; the build registers **809** and `docs/target-app-parity.md` › Headline still says
  212 / 212. Re-run `cargo xtask parity` for a live total.
- **Hand-editing `.figcraft` is a last resort:** reading is lenient, a newer format version is
  refused, `document.json` can hold compact mirror/vector records, versions may be compressed, and
  plugin data, Markdown documents, easing variables, shader code and audio tracks are
  FigCraft-specific (`crates/format/src/compact/`, `crates/format/src/version_store.rs`).
- **Agents channel limits:** only while the person allows agents (Preferences checkbox, or the
  launcher switch with `AI-MCP`), never in a `--control` window or Nightly; 1 MiB requests / 8 MiB
  replies; `figcraft-cli mcp` needs both automation roots and the open window refuses calls unless
  its agent folders lie inside them (no headless fallback); pass large images by path
  (`docs/control-protocol.md`, `docs/mcp.md`).
