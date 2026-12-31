# deckcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

### File exchange and PowerPoint fidelity
- **No external deck corpus.** Every PPTX test uses decks this repo authors; fidelity on real corporate decks, templates, fonts and `chartex` is mostly unmeasured, and "opens in PowerPoint without repair" is a docs claim, not verified.
- **Known PPTX round-trip losses:** media playback options (#74) are still lost — volume, autoplay, loop, rewind, play-across-slides and full-screen are model-only, while trim, fades, bookmarks and the document-level show-media-controls flag do round-trip; a combo chart's secondary value axis is read but not written when the chart is rebuilt; editing a chart's data drops its embedded workbook (an unchanged chart keeps it); a chart's category-axis number format and the 1904 date system are not carried into DeckCraft's model (`crates/pptx/src/convert.rs` sets them to none/false); imported SmartArt is redrawn with DeckCraft's simpler layouts; relationship-bearing SmartArt/OLE kept only as XML loses drawing and data parts (#203).
- **Charts over budget are placeholders.** Past 1 000 000 points for one chart, or 4 000 000 points / 256 MiB of chart decode across the presentation, the chart shows empty and its original part is kept for writing back; chart commands have no series to edit in that state (`crates/pptx/src/convert.rs`, `crates/model/src/chart.rs::Chart.verbatim`; `craft-libs/crates/pptx/src/read/chart.rs`).
- **Unsupported input:** OpenDocument `.odp` is not read, and there is no `.ppt` **writer** (97–2003 decks import, then must be saved as `.pptx`/`.deckcraft`). Macros are never run: a macro-enabled package (`.pptm`/`.potm`/`.ppsm`) is not a declared format — the OOXML reader sniffs any package with `[Content_Types].xml`, so it may import as a plain presentation, but the saved package is written as a plain `.pptx` and is not macro-enabled.
- **Password-protected decks fail with a clear error** (OOXML and `.ppt`), and there is no password protection on save.
- **Internal docs still lag the code.** `docs/architecture.md` says "24 crates" and "320 commands" (code: 15 and 333); `docs/target-app-parity.md` says 328 commands and "English only" (code: 333 and 4 interface languages); `ROADMAP.md` says "226 commands"; `docs/mcp.md` omits the batch caps; `docs/control-protocol.md`'s method table omits `app.agents`; and `format.align`'s parameter doc omits `thaiDist`. Trust the code and `deckcraft-cli commands`/`describe`.

### Pictures and media
- **SVG is not rendered.** `insert.picture` accepts `image/svg+xml`, but no decoder draws it, so an inserted SVG shows nothing and a PPTX that stores a PNG fallback beside its SVG shows that fallback.
- **HEIC is not supported**, WMA is recognised and probed but not decoded, WMV is not playable, and online video embeds are not supported. EMF/WMF render inside decks but are not sniffed by `insert.picture`.
- **Pasting a screenshot from another app is unverified on Windows** (#1414 stays open); the system clipboard itself is wired, so the open question is the Windows image path, not the clipboard API.
- **At most 16 videos hold a decoder at once**; the rest play sound only until a decoder frees up (`crates/ui-egui/src/media.rs`).
- **Web build is silent and stateless:** no audio output, no TCP control channel, no persisted preferences.

### Output
- **PDF artwork is rasterized.** Each slide is placed as a print-DPI image (capped at 64M pixels per slide raster) under an invisible real-text layer; text is selectable/searchable but the artwork is not vector.
- **No native print dialog.** File ▸ Print (Cmd+P) builds a PDF in the temp folder and opens it in the system viewer.
- **No MP4/MOV export.** Only the animated GIF exists: one static frame per slide, no transitions or build animations.

### Platform and UI
<!-- os:macos -->
- **No native macOS menu bar.** `menus::menu_tree()` exists but nothing installs it; use the ribbon, the command palette (Cmd+Shift+P) or commands.
<!-- os:end -->
- **Presenter View is a second window and stays off unless the host reports zero or at least two monitors** (or `show.start {presenter: true}` forces it); it is not placed on a chosen display by DeckCraft. A same-origin web parent can disable it with `?host=parent&presenter=false`.
- **CPU rasterization and software video decode**; no GPU slide rendering or hardware decode. **Four interface languages** (English, German, French, Spanish; others fall back to English). Pen pressure works, tilt does not.

### Feature depth
- **Charts are partial:** chart-element editing and some `chartex` behaviour are thinner than PowerPoint's.
- **Animations are partial:** 64 non-path effects of roughly 190 in PowerPoint.
- **SmartArt is shallow:** 45 simple layouts against PowerPoint's ~200, no picture layouts or 3-D styles; the Reuse Slides picker has no thumbnails.
- **No recording:** the Record tab's Record button is disabled ("Recording narration needs audio capture").
- **Equations are not authored as OMML:** the Equation dialog inserts pretty-printed Unicode text. OMML in an imported `.pptx` is kept and written back (`RunKind::Math`, `a14:m`; craft-libs `crates/drawingml/src/{read,write}.rs`) but drawn as its flattened text, so it is not typeset.
- **No AI/cloud features** (Copilot/Designer/Speaker Coach/live captions); only offline Design Ideas arrangements. **No add-ins or VBA** by policy; MCP/CLI is the automation alternative.

### Automation and data-safety behaviours to know
- **`file.close` closes a dirty document without prompting.** The UI's Close (`app.closePresentation`, Cmd+W) prompts; the raw engine command does not. Do not call `file.close` on unsaved work.
- **`app.quit` over the control channel quits without asking.** `{"save": true}` saves every dirty presentation first and answers with an error if one can't be saved (an untitled deck opens a Save dialog there), so save explicit paths before quitting.
- **`file.save`/`file.saveAs` without a `path` (and no stored path) ask the UI** and return `{"needsPath": true}`, writing nothing in headless use — always pass `path`.
- **Save targets are editable presentation formats only:** `file.save`, `file.saveAs`, `file.saveTemplate`, `run --save` and MCP `save_presentation` accept `.deckcraft`, `.pptx`, `.potx` or `.ppsx`; anything else (`.png`/`.jpg`/`.jpeg`, `.pdf`, `.txt`/`.md`/`.rtf`, `.gif`, an unknown extension) is refused before writing or changing dirty/recovery state, and an explicit `format` must match the path's extension. Use `file.export`/`--export`/`convert` for copies.
- **`file.export` is strict too:** a path with an extension must name a writable format (`deckcraft`, `pptx`, `potx`, `ppsx`, `pdf`, `png`, `jpg`/`jpeg`, `gif`, `txt`, `md`, `rtf`) and an explicit `format` must match it (`txt`/`outline` and `jpg`/`jpeg` agree); an extensionless path takes the explicit `format` and a single-slide picture export appends the format's extension. Nothing falls through to native bytes under a foreign name.
- **`run` stops at the first failing command and saves nothing.**
- **Reads are bounded and saves follow links:** every path read needs a regular file of at most 2 GiB, and a save canonicalizes the target (so it writes through a symlink), preserves the existing file's permissions, and writes via a hidden `.deckcraft.<pid>.<n>.saving` sibling that must also be inside the automation write root.
- **MCP batches are bounded:** 1 000 entries and 64 MiB of results; a batch full of `inspect_slide` answers on a notes-heavy deck can hit the byte cap and stop early (`crates/mcp/src/tools.rs`).
- **The control channel is token-authenticated.** `deckcraft --control PORT` binds `127.0.0.1` only; a client must send the app's token (`--control-token` 64 hex chars or `--control-token-file PATH`; `DECKCRAFT_CONTROL_TOKEN`/`DECKCRAFT_CONTROL_TOKEN_FILE` are fallbacks). Without either flag the app generates a per-launch token, prints it as `control token: …` on stderr, and a token file it creates is owner-only (0600 on Unix). Before authentication a request line is capped at 1 MiB; authenticated request lines and replies at 256 MiB; 16 connections, 64 queued requests, 10 min idle, 30 s blocked reply write, 60 s UI reply wait (`docs/control-protocol.md`). Never expose or port-forward it, and never put the token in shared files.
- **Agents in the open window:** while the ArtCraft Launcher's *Settings › AI agents* switch names DeckCraft, the window serves the control protocol to agents on loopback, publishing port and token file in `agent-connection.json` in its settings folder (`agent-control.token` holds the token). Requests run with the agent folders from Preferences › AI Integrations in force (default `Documents/ArtCraft/Agents/DeckCraft`); a path outside them is refused, and agents can't widen the folders (`app.agents` refuses changes from a confined request). Plain `deckcraft-cli mcp` uses that link with no port or token; `--connect` is deprecated. The web `window.deckcraft` object is the same command authority inside the page: any script of the page's origin can call it, so treat a page that embeds DeckCraft as trusted code (`packaging/web/README.md`).
