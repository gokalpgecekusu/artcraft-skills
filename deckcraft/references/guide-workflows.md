# deckcraft — Working with an AI agent

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Working with an AI agent

### Choose the surface
1. **Headless CLI** (`deckcraft-cli run`, `render`, `convert`, `info`, `mcp --headless`) — best for generating decks, batch exports and verification. No window, no GUI state.
2. **MCP stdio** (`deckcraft-cli mcp`) — best when the agent has an MCP client; plain `mcp` goes to the open DeckCraft window while the launcher's AI agents switch allows it and otherwise runs headless, so use the 27 tools when they fit and `run_command`/`batch` for anything they do not wrap, and `inspect_document`/`inspect_slide` before editing. A headless session starts with no document: call `new_presentation` or `open_presentation` first. `batch` stops at the first error unless `keepGoing`, and is capped at 1 000 commands / 64 MiB of results; tools reject unknown argument names rather than guessing. `agent_folders` names the folders the session may open and save in.
3. **Control channel** (`deckcraft --control PORT` with `--control-token-file PATH` or `--control-token TOKEN`) — only when a human and agent must share a live window, or UI-only state (dialogs, selection, screenshots) matters. Always `ui.inspect`/`ui.screenshot` before pointer work; never click blind, and pass the token on every client.
4. **Web page API** (`window.deckcraft`) — only inside a page that already runs the web build; it is the same command authority with a 30 s promise timeout and no network port. Use it to build editor-like web integrations, not to reach a desktop app.

### Prepare inputs
- **Pictures:** PNG, JPEG, WebP, GIF, BMP, TIFF (not SVG, not HEIC; EMF/WMF only when already inside a deck). Pre-render logos and icons to PNG with transparency.
- **Audio/video:** MP3, AAC/M4A, ALAC, WAV, AIFF, CAF, FLAC, Ogg, Opus; H.264/HEVC/VP9/AV1 in MP4/MOV/WebM/MKV. Transcode WMA/WMV first. Keep a deck to a handful of simultaneously playing videos — 16 decoders is the hard cap.
- **Outlines:** a Markdown file with `#` headings, a tab-indented plain-text file, or `.rtf` (`\outlinelevel` paragraphs, falling back to `\li` indent) imports directly (`slide.fromOutline`); UTF-8, UTF-16LE and UTF-16BE BOMs are honoured; footer/date/slide-number placeholders are skipped on export, and `.txt` exports use CRLF.
- **Themes:** `.thmx`, or a `.pptx`/`.potx` whose first master holds the theme and layouts.
- **Legacy decks:** `.ppt`/`.pot`/`.pps` can be opened and converted to `.pptx`/`.deckcraft`; expect `lostSlides` for objects the importer could not find.

### Inspect, repair and convert
<!-- os:macos -->
- `.deckcraft` is a zip: inspect `presentation.json`, `media/<id>` and `chart-parts/<index>` with `unzip -l`/`unzip -p`. Repair damaged media by restoring the member; do not rewrite the JSON unless the schema is understood. Older files with inline chart bytes still load and migrate on save; a manifest over 256 MiB is refused.
<!-- os:end -->
<!-- os:linux -->
- `.deckcraft` is a zip: inspect `presentation.json`, `media/<id>` and `chart-parts/<index>` with `unzip -l`/`unzip -p`. Repair damaged media by restoring the member; do not rewrite the JSON unless the schema is understood. Older files with inline chart bytes still load and migrate on save; a manifest over 256 MiB is refused.
<!-- os:end -->
<!-- os:windows -->
- `.deckcraft` is a zip: inspect `presentation.json`, `media/<id>` and `chart-parts/<index>` with `tar -tf` (list) and `tar -xf` (extract). Repair damaged media by restoring the member; do not rewrite the JSON unless the schema is understood. Older files with inline chart bytes still load and migrate on save; a manifest over 256 MiB is refused.
<!-- os:end -->
- Do **not** hand-edit a `.pptx` zip to "fix" it: use DeckCraft commands and re-export. Unknown PPTX parts are preserved by the writer, but hand-edited XML can break content types or relationships.
- Convert between `.deckcraft`, `.pptx`, `.pdf`, `.txt`/`.md`/`.rtf` and images with `convert`, remembering that `convert` writes only the first slide for PNG/JPEG and uses default PDF options; an opened `.ppt` has to be saved as `.pptx` or `.deckcraft`.
- A chart written back verbatim (over budget) will not respond to chart edits; replace it with a fresh `insert.chart` if the data must be editable.

### Verify exports
- Read the command result: exports return `{path, bytes}` or `{files}`; assert the file exists and its size is plausible. A zero-byte or missing file is a failure even if the process exited 0.
- Re-open the result: `deckcraft-cli info out.pptx` and compare slide count/titles/layouts; `deckcraft-cli render out.pptx --all` and look at the PNGs.
- For PDF, check page count and extracted text; the text layer is selectable but the artwork is raster, and evaluated fields (a slide number) appear as their values.
- For `.pptx` and `.ppsx`, the strongest test is opening it in PowerPoint/Keynote and checking for a repair prompt, animations, media and theme fonts. The project has not tested a real-deck corpus.
- For GIF, verify the `GIF89a` header, dimensions, frame count and delay; transitions/builds are intentionally absent.

### Do not
- Do not insert SVG, HEIC, or EMF/WMF via `insert.picture` and expect them to draw.
- Do not promise `.odp`, macros/VBA, password protection, an `.ppt` writer or MP4 export.
- Do not call `file.close` or `app.quit` on unsaved work; use `app.quit {"save": true}` only after saving explicit paths.
- Do not use `file.save`/`--save` for anything but `.deckcraft`, `.pptx`, `.potx` or `.ppsx`: export-only formats and unknown extensions are refused; use `file.export`/`--export`/`convert`. Give `file.export` a writable extension or an extensionless path with an explicit `format`.
- Do not assume PDF is vector or that a `.pptx` round-trip is lossless.
- Do not rely on font metrics matching PowerPoint exactly; substitute faces change line breaks. Verify visually.
- Do not expose the control channel beyond loopback, and always supply its token (`--control-token`/`--control-token-file`, never in shared files). Do not run untrusted scripts in a page that hosts `window.deckcraft`.
- Do not trust `docs/` where it contradicts the code (command and crate counts, the language list, MCP batch caps, the missing `app.agents` row, the `thaiDist` parameter doc are stale).
