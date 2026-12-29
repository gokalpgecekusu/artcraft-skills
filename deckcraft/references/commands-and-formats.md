# DeckCraft — commands, shortcuts, control methods, MCP tools and file formats (agent reference)

## Where the counts come from

| Surface | Count | Extracted from |
|---|---:|---|
| Engine commands | **333** (235 ordinary + 57 `noundo` + 39 `query` + 2 direct specs) | `cmd!` and `CommandSpec` literals in `crates/engine/src/cmd/*.rs`; all ids unique |
| Engine shortcuts | **57** commands, 56 distinct strings | the shortcut argument of each `cmd!`; `Cmd+Shift+V` appears twice |
| UI-only commands | **56**, 18 with default chords (21 `DEFAULT_CHORDS` entries) | `UI_COMMANDS` and `DEFAULT_CHORDS` in `crates/ui-egui/src/app/catalog.rs` |
| CLI subcommands | **12** | `SUBCOMMANDS` in `apps/deckcraft-cli/src/help.rs` |
| Control methods | **52** accepted strings: 49 canonical (30 app + 14 window/screenshot + 5 dialog) + aliases `ui.menu.invoke`, `command`, `ui.text` | top-level `match req.method.as_str()` in `crates/ui-egui/src/control.rs`; `window_input` list; `dialogs::control` |
| MCP tools | **27** | `tool(` names in `crates/mcp/src/tools.rs` |
| Web page API | **6** functions | `PageApi` wiring in `apps/deckcraft-web/src/api.rs` (`request` plus `Methods::default()`) |
| Transitions | **49** rows (48 + `none`) | `TRANSITIONS` in `crates/model/src/anim.rs` |
| Animations | **107** (24 entrance, 17 emphasis, 23 exit, 40 path, 3 media) | `ANIMATIONS` in `crates/model/src/anim.rs` |
| Themes / variants | **8** / 4 each | `builtin_themes`, `theme_variants` in `crates/model/src/theme.rs` |
| Layouts | **11** + `Custom` | `LayoutType` in `crates/model/src/lib.rs` |
| Shape presets | **183** in 9 categories | `CATALOG` in craft-libs `c7f3ca30…` `crates/drawingml/src/preset/catalog.rs`, re-exported by `crates/geom/src/lib.rs` |
| Chart types | **28** (7 `chartEx` + `RegionMap`) | `ChartType` in `crates/model/src/chart.rs` |
| SmartArt | **45** layouts, 9 styles, 17 colour sets | `LAYOUTS`/`STYLES`/`COLORS` in `crates/engine/src/cmd/smartart.rs` |
| Starter decks | **6** | `starters()` in `crates/engine/src/templates.rs` |
| Lucide icons | **70** (1.56.0) | `ICONS` in `crates/engine/src/icon_data.rs` |
| Text warps | **40** | craft-libs `c7f3ca30…` `crates/drawingml/src/warp.rs`, re-exported by `crates/geom/src/lib.rs` |
| Pattern fills | **48** gallery tiles, 54 DrawingML names | `PATTERN_GALLERY`/`PATTERN_LABELS` in `crates/ui-egui/src/panels/fillui.rs` |
| 3-D presets | 28 cameras offered (62 known), 12 bevels, 12 materials, 15 light rigs | `crates/engine/src/cmd/three_d.rs` |
| Date/time field formats | **13** | `DATE_FORMATS` in `crates/engine/src/cmd/insert/text_fields.rs` |
| UI languages | **4** (English, German, French, Spanish; `auto` follows the system/browser) | `LANGUAGES` in `crates/ui-egui/src/i18n.rs` |
| Workspace crates | **15** | `crates/` directories + `Cargo.toml` members |

## Command families

Everything DeckCraft does is a command. A command is a `CommandSpec` with id, label, ribbon/menu
place, optional shortcut, a parameter doc, an enabled check and a run function
(`crates/engine/src/cmd.rs`). Ids follow PowerPoint's ribbon and menu structure.

The `cmd!` macro has three forms (`crates/engine/src/cmd.rs`, `macro_rules! cmd`):

- `cmd!(id, …)` — journaled and undoable (an ordinary edit);
- `cmd!(noundo id, …)` — journaled, not undoable (navigation, save, playback, settings);
- `cmd!(query id, …)` — neither journaled nor undoable (read-only queries).

`command_specs()` concatenates the per-family `specs()` functions in this order: file, edit, slide,
reuse, insert, smartart, shape, background, picture_style, recolor, arrange, selection, merge,
points, text, format, design, ideas, transition, animation, table, find, review, inspect, media,
artistic, zoom, compress. That order breaks shortcut ties. `Session::execute` is the single dispatch
path for the UI, keyboard, CLI, control channel and MCP (`crates/engine/src/lib.rs`),
panic-guarded by `crates/engine/src/guard.rs`.

**Total: 333 unique commands.** The 331 macro registrations exclude two direct `CommandSpec` entries in `crates/engine/src/cmd/text.rs`, `text.compose` and `text.deleteSurrounding`. Match CLI and app versions before counting. Different releases can return the same total.

| Family module (under `crates/engine/src/cmd/`) | Commands | Covers |
|---|---:|---|
| file | 22 | new (theme/template/size/blank), templates, list, open/adopt/openBytes, save/saveAs/saveTemplate/saveBytes, export, info, render, close, properties, AutoRecover, revert, colour at a point, next window |
| edit | 12 | undo/redo, cut/copy/paste (rich HTML), pasteSpecial, pasteText, duplicate (repeats a move), delete, select all/deselect/select |
| slide | 22 | new/duplicate/delete/move/layout/reset/hide/notes/rename, sections, `slide.fromOutline`, navigation, select slides |
| reuse | 2 | `slide.reuseList` (list the other deck's slides) + `slide.reuse` (insert them, scaled to the destination) |
| insert | 23 | text box, picture, photo album (+edit), table, chart (+type/data/options incl. `textColor`), audio, video, WordArt, slide number, date/time, symbol, hyperlink, SmartArt, icons, preset shapes, action buttons |
| smartart | 13 | Text Pane outline, add/promote/demote/remove nodes, layout, style, colours, picture, convert to shapes/text |
| shape | 27 | connect (grouped shapes too), freeform, ink to shape, sites, move/resize/rotate/flip (not SmartArt), adjust (validated index), change, smooth corners, fill (solid/gradient/picture/pattern), line, effects (shadow/glow/reflection/soft edges/bevel/3-D), quick style (validated index), rename, alt text, visibility, lock (group+child once), default, crop, picture adjust, media options, size and position |
| background | 1 | Remove Background |
| picture_style | 2 | Picture Styles gallery + apply |
| recolor | 3 | Recolor presets, Set Transparent Colour, gallery |
| arrange | 20 | order, group/ungroup/regroup (≤32 deep), align (to slide or selection), distribute, rotate, flip, nudge, guides (add/move/remove/list + `guide.set`), reorder |
| selection | 3 | Selection pane: select, Show All, Hide All |
| merge | 1 | Merge Shapes (`union` / `combine` / `fragment` / `intersect` / `subtract`); merged shapes' animations are dropped and their triggers cleared |
| points | 11 | Edit Points: enter/exit, add/delete point, move point/handle, point type, segment type, delete segment, open/close path, points query |
| text | 17 | text edit/insert/delete/move caret/select, AutoCorrect (+AutoFormat lists/ordinals), compose and delete surrounding text (IME), commit, set/get, fonts used, replace font |
| format | 49 | character, paragraph (strict align, incl. `thaiDist`), bullets/numbering, tabs, columns (1–16), direction, autofit, wrap, margins, painter, font add/rescan, WordArt transform |
| design | 24 | themes/variants/colours/fonts/effects, Browse for Themes (master + layouts), background (+Apply to All), slide size, header/footer (+date format), masters/layouts/placeholders |
| ideas | 2 | Design Ideas gallery + apply |
| transition | 6 | transition set/options/timing/sound/apply-all/list (Preview plays from the previous slide) |
| animation | 11 | animation set/add/remove/move/timing/options/clear, painter, list/get |
| table | 21 | rows/columns, merge/split, distribute, widths/heights, borders, styles, cell fill/margins/align, range selection, draw/erase line; `cells` must be `[row, col]` pairs inside the table |
| find | 2 | Find, Replace |
| review | 23 | comments (`comment.next`/`prev` validate `index`), spelling, thesaurus, dictionary, accessibility, revisions (accept/reject/end), compare, slide show start/end/setup(`speaker/browsed/kiosk`)/custom show |
| inspect | 5 | `document.inspect`, `slide.inspect`, `slide.actions` (read-only action settings), `shape.inspect`, `commands.list` |
| media | 8 | play/pause/toggle/stop, seek, info, poster frame, GIF play |
| artistic | 1 | Artistic Effects |
| zoom | 1 | Insert ▸ Zoom (linked summary/section/slide pictures) |
| compress | 1 | Compress Pictures (a grouped picture is measured at its displayed size) |

Notes for agents:

- `deckcraft-cli commands [FILTER]` lists ids, labels and parameter docs; `deckcraft-cli describe
  COMMAND` prints one command's parameters and what it acts on (`apps/deckcraft-cli/src/help.rs`).
- Queries are safe in loops. `noundo` commands change the document but cannot be undone; a save
  discards the document's recovery entry (`crates/engine/src/cmd/file.rs::mark_saved`).
- UI-only actions (views, panes, dialogs, palette, Quick Access Toolbar) live in `UI_COMMANDS`
  (`crates/ui-egui/src/app/catalog.rs`, 56 entries). They run through `engine.execute` in the desktop app
  and are rejected headlessly (`crates/mcp/src/headless.rs`).
- Parameter docs are the contract: `?` marks an optional key, a spaced ` | ` separates alternative
  key sets, and `→` starts the answer. Doc strings lag the code: `format.align` and `format.paragraph`
  accept `thaiDist`/`justifyLow` (and `format.paragraph` accepts `centre`), but their docs do not list
  all of them (`crates/engine/src/cmd/format.rs`). `format.paragraph`/`format.paragraphDialog` error on
  an unknown align; `format.align` still silently falls back to left (`crates/engine/src/cmd/format/paragraph.rs`).
- **Save policy:** `file.save`, `file.saveAs`, `file.saveTemplate` and `run --save` accept only `.deckcraft`, `.pptx`, `.potx` and `.ppsx`; an explicit `format` must match the path's extension; export-only and unknown formats are refused before any write (`validate_presentation_save`, `crates/engine/src/cmd/file.rs`). `file.export` needs a writable extension or an extensionless path with an explicit `format`, and a conflicting `format` is refused.
- **Validation tightened:** `slide.new` refuses nonempty `title`/`body` when the layout has no matching placeholder; `slide.new` inserts after the *current* slide, and a freshly opened file (`run --in`) has slide 0 current, so separate CLI runs that add slides without `at` all insert at index 1 (pass `at` when scripting across runs); `text.replace`'s `at` must be a complete valid match location; `table.insertColumnLeft`/`Right` refuse a non-bool `keepWidth`; `format.margins`, `format.paragraph`, `picture.adjust` and `shape.effects` need at least one key; `animation.add`/`timing` take `smoothStart`/`smoothEnd`/`bounceEnd` (0–1); `format.painterApply`, `shape.fill`, `shape.move`, `shape.setBounds` and `text.set` take an optional `slide` with explicit ids; `slide.selectSlides` takes an `anchor`; `slide.notes` takes `coalesce`; `design.theme`/`colors`/`fonts` take `{opened: true}`; `smartArt` commands return regenerated `ids`.
- Photo albums: `insert.photoAlbum` takes at most **48 items**, **32 MiB a picture**, **64 MiB in
  all** and **400 characters of text a box**; `insert.photoAlbumEdit` seeds within those limits and **refuses** an album too large for
  the editor rather than replacing it with a truncated copy (`crates/engine/src/cmd/insert/album.rs`).
- Text layout: a tab stop past the right margin clamps to the margin (right-aligned segments end at the margin; centre/decimal stops keep the segment inside when it fits), wrapping moves a tab with a following segment that fits with it on a fresh line, and a hanging indent's indent position is the first line's implicit tab stop (LTR only) (`crates/text/src/{breaking,layout}.rs`; `docs/architecture.md`).
- Accessibility check reports missing titles/alt text, alt text that is only a file name, tables without a header row, vague link text and text boxes out of visual reading order (`crates/engine/src/cmd/review.rs`, `crates/engine/src/cmd/review/spatial_order.rs`).

## Keyboard shortcuts

Sources: the engine registry's `shortcut` field matched by `shortcut_matches`
(`crates/engine/src/keys.rs`); app default chords in `DEFAULT_CHORDS` next to `UI_COMMANDS`
(`crates/ui-egui/src/app/catalog.rs`); implicit keys in `Session::key`/`text_key`; slide-show keys
in `crates/ui-egui/src/show/commands.rs` (`ShowCommands`). `Cmd` matches Command on macOS and Ctrl
elsewhere; `Alt` matches Option/Alt. **57 engine commands carry a shortcut.**

The shared `craft-ui` runtime routes the window's Escape, Tab and clipboard events and installs the
command catalogue (`crates/ui-egui/src/app/catalog.rs::build`, `crates/ui-egui/src/app/clipboard.rs`);
the document canvas keeps the edit chords, the clipboard and Tab-while-it-has-work through the
app's own key routing. App default chords are registered first: an engine registry shortcut with the
same binding is skipped, so e.g. Cmd+O runs `app.openDialog` and Cmd+Shift+S runs `app.saveAsDialog`.

### Engine registry shortcuts (57)

- **File:** `file.new` Cmd+N · `file.open` Cmd+O · `file.save` Cmd+S · `file.saveAs` Cmd+Shift+S ·
  `file.close` Cmd+W · `window.next` Cmd+` (`file.rs`)
- **Edit:** `edit.undo` Cmd+Z · `edit.redo` Cmd+Y · `edit.cut` Cmd+X · `edit.copy` Cmd+C ·
  `edit.paste` Cmd+V · `edit.pasteText` Cmd+Shift+V · `edit.duplicate` Cmd+D · `edit.delete` Delete ·
  `edit.selectAll` Cmd+A · `edit.deselect` Escape (`edit.rs`)
- **Format:** `format.bold` Cmd+B · italic Cmd+I · underline Cmd+U · `format.strikethrough`
  Cmd+Shift+X · superscript Cmd+Shift+= · subscript Cmd+= · grow Cmd+Shift+. · shrink Cmd+Shift+, ·
  `format.case` Shift+F3 · `format.clear` Cmd+Space · `format.fontDialog` Cmd+T · alignLeft Cmd+L ·
  alignCenter Cmd+E · alignRight Cmd+R · justify Cmd+J · indent Tab · outdent Shift+Tab ·
  `format.painter` Cmd+Shift+C · `format.painterApply` Cmd+Shift+V (`format.rs`)
- **Arrange:** `arrange.bringToFront` Cmd+Shift+] · bringForward Cmd+] · sendBackward Cmd+[ ·
  sendToBack Cmd+Shift+[ · group Cmd+Alt+G · ungroup Cmd+Alt+Shift+G · regroup Cmd+Alt+J (`arrange.rs`)
- **Slides:** `slide.new` Cmd+Shift+N · `slide.next` PageDown · `slide.previous` PageUp ·
  `slide.first` Home · `slide.last` End (`slide.rs`)
- **Insert/review/media/animation:** `insert.hyperlink` Cmd+K · `media.play` Alt+P · `comment.add`
  Cmd+Alt+M · `review.spelling` F7 · `show.fromStart` Cmd+Shift+Enter · `show.fromCurrent`
  Cmd+Enter · `animation.painter` Alt+Shift+C · `animation.painterApply` Alt+Shift+V · `text.edit`
  Enter · `text.delete` Backspace

**One collision:** `edit.pasteText` and `format.painterApply` both declare Cmd+Shift+V. `edit` is
registered before `format`, so the key path runs `edit.pasteText`; call `format.painterApply` by id.
Ctrl+Shift+= arrives as the shifted character `+`; `Session::key` maps it to `=` so superscript works.

### App default chords (`DEFAULT_CHORDS`, 21 entries)

18 distinct `UI_COMMANDS` ids carry default chords (`app.backstage` has two: Alt+F home, Cmd+P print):
`show.start` F5 / Cmd+Shift+Enter · `app.saveAsDialog` Cmd+Shift+S · `app.closePresentation` Cmd+W ·
`app.openDialog` Cmd+O · `app.pasteSpecial` Cmd+Alt+V · `app.palette` Cmd+Shift+P · `app.preferences`
Cmd+, · `view.zoomIn` Cmd+= / Cmd+Plus · `view.zoomOut` Cmd+- · `view.fit` Cmd+0 ·
`view.collapseRibbon` Cmd+F1 · `view.gridlines` Shift+F9 · `view.guides` Alt+F9 · `app.dialog` Cmd+K
(hyperlink dialog) · `app.find` Cmd+F · `app.replace` Cmd+H · `review.thesaurusPane` Shift+F7. Two
entries bind engine commands as app chords: `show.fromCurrent` Shift+F5 / Cmd+Enter and `file.save`
Cmd+S.

### Implicit keys in the engine (`crates/engine/src/keys.rs`)

- **Editing text:** Enter = new paragraph, Shift+Enter = line break, Escape = `text.exit`; Tab at a
  paragraph start or over a selected range changes the list level (Shift+Tab outdents), elsewhere
  types a tab; in a table Tab = next cell, Shift+Tab = previous, Tab in the last cell adds a row; in
  a table a drag or Shift+arrow selects a cell range (Delete clears its text).
  Arrows/Home/End/Backspace/Delete map to `text.move`/`text.delete`; Cmd+] / Cmd+[ grow and shrink
  the font.
- **Shape selected:** arrows nudge 6 pt (Alt 1 pt), Backspace/Delete = `edit.delete`, Enter/F2 =
  `text.edit`, Escape = `edit.deselect` (and cancels an in-progress shape drag), Tab cycles the selection.
- **Nothing selected:** PageDown/Down/Right = `slide.next`; PageUp/Up/Left = `slide.previous`;
  Home/End = first/last; Enter = `slide.new`; Tab cycles shapes (and does nothing past the last one:
  `tab_has_work`).
- Freeform and Edit Points end on Enter/Escape; in Edit Points, dragging a point's handle with
  Shift, Ctrl/Cmd or Alt/Option sets its type (smooth, straight, corner) and Esc before the button is
  released cancels the drag with no undo step.

### Slide show keys (`crates/ui-egui/src/show/commands.rs`, `ShowCommands`)

Next: Right/Down/Space/PageDown/N (Enter commits a typed slide number or advances). Previous:
Left/Up/PageUp/P. Backspace erases a typed digit. Escape cancels (clears typed text, closes the grid,
leaves zoom, or ends the show); Minus backs out. Home/End first/last. B or `.` black, W or `,` white,
E erases ink. Cmd+L laser, Cmd+A arrow, Cmd+P pen. Digits 0–9 type a slide number, Enter jumps
(1-based). G opens or closes See All Slides — in the presenter window, which sends the chosen slide
to the show. Z arms zoom. T pauses/resumes the presenter timer, R resets it. `[` / `]` change notes
size.

## Control channel

Start `deckcraft --control PORT` (or set `DECKCRAFT_CONTROL_PORT`) with `--control-token-file PATH`
or `--control-token TOKEN` (64 hex characters); without either the app generates a per-launch token
and prints `control token: …` on stderr (a token file it creates is owner-only, 0600 on Unix)
(`craft::automation::control`, `crates/ui-egui/src/control.rs`; `docs/control-protocol.md`). The
server binds `127.0.0.1` only and speaks JSON lines: one request object per line, one reply per line.
Authenticate first with `{"id":1,"method":"auth","params":{"token":"<64 hex>"}}` (reply
`{"ok":true,"result":{"authenticated":true}}`), or use the framework's `auth.challenge` proof
handshake; malformed JSON after authentication gets an error reply and the connection continues.

Limits: before authentication a request line is **1 MiB**; authenticated request lines and replies
**256 MiB**; 16 concurrent connections, 64 queued requests, 10 minutes idle, 30 s blocked reply
write, 60 s UI reply wait. A request still queued when the wait expires is abandoned (`expired`) and
never run late; `timeout` means dispatched with unknown outcome.

**52 accepted method strings** — 49 canonical (30 app-dispatch methods + 14 window-input/screenshot
methods + 5 dialog methods) plus the aliases `ui.menu.invoke`, `command` (for `engine.execute`) and
`ui.text` (for `engine.text`):

| Method (aliases) | Params | What it does |
|---|---|---|
| `engine.execute` (`ui.menu.invoke`, `command`) | `{command, params}` | Run any engine or UI command |
| `engine.commands` | — | 333 engine commands + the 56 UI commands in the app (engine only, headless) |
| `document.inspect` | — | Slides, sections, layouts, theme, media, selection |
| `ui.inspect` | — | UI state, tool, window/canvas/slide rects, dialogs, palette, Backstage page, show state, documents, perf |
| `engine.key` | `{key, shift?, alt?, cmd?}` | Key press through the session; reaches a modal dialog first; drives a running show |
| `engine.text` (`ui.text`) | `{text}` | Insert into the current text edit (one selected shape begins editing and replaces its text) |
| `ui.pointer` | `{events:[{kind: down\|drag\|up\|move\|doubleclick\|tripleclick\|contextclick, x, y, mods?, pressure?}], mods?}` | Pointer input in **slide points** through the active tool; one gesture keeps at most 100 000 samples (`crates/engine/src/tools/drag.rs::MAX_GESTURE_POINTS`) |
| `ui.tool.select` | `{tool, preset?}` | `select`, `text`/`textBox`, `shape`(+preset), a preset name, `curve`, `freeform`, `scribble`, `pen`, `highlighter`, `eraser` |
| `ui.key` / `ui.type` / `ui.ime` | `{key, modifiers?, hold?, window?}` / `{text, window?}` / `{preedit, cursor?, window?}` or `{commit, window?}` | Input through the window's focused control; IME cursor offsets count characters (`active` is another name for `cursor`) |
| `ui.click` / `ui.move` / `ui.release` | Window points, a named control (`label`/`id` for click/move), optional `window` | Real host pointer input — reaches every widget, menu and pane |
| `ui.drag` | `{x, y, toX, toY, coordinates?, page?, steps?, button?, window?}` or `{from: {...}, to: {...}, ...}` | Press, moves and release in one request |
| `ui.focus` / `ui.find` | Control name/role and optional `window`; `ui.find` takes `{name, role?, within?, index?, window?}` | Focus or inspect a control through the accessibility tree |
| `ui.accessTree` | `{}` | Main window's settled accessibility tree |
| `ui.window` | `{maximized: bool, window?: docWindow\|presenter}` | Maximize/restore a window (desktop only) |
| `ui.wheel` / `ui.drop` / `ui.capsLock` | Library synthetic-input parameters | Wheel, file drops and Caps Lock through the window host |
| `ui.set` | `{tab?, view?, pane?, notes?, zoom?, dark?, recent?, palette?, backstage?, paneWidth?, thumbsWidth?, notesHeight?, caretBlink?, presenterView?, handoutPerPage?, …}` | UI state; returns the full state |
| `ui.notify` | `{text, kind?: toast\|status}` | Post a notice |
| `ui.dialog.open` | `{id, params?, fields?}` | Open a dialog by id, pre-filling fields |
| `ui.dialog.set` / `ui.dialog.confirm` / `ui.dialog.cancel` / `ui.dialog.close` | `{dialog, field, value}` or `{dialog, fields: [{field, value}]}` / `{dialog, choice?}` / `{dialog}` | Edit or answer the real hosted dialog (`dialog` is its decimal id from `ui.inspect`, or `"top"`) |
| `ui.screenshot` | `{path?, region?: [x0,y0,x1,y1], window?: docWindow\|presenter}` | Window PNG (base64 when no path; a region is in window points) |
| `ui.render` | `{path?, slide?, scale?, edit?}` | Render a slide (works headlessly); base64 or a file |
| `ui.resize` / `app.focusWindow` | `{width, height}` / `{}` | Resize or focus the main OS window |
| `show.start` / `show.end` | `{from?, custom?, reading?, rehearse?, transitionPreview?, presenter?}` / `{}` | Start (slide, custom show, reading, forced presenter) / end |
| `ui.show.hold` / `ui.animPreview` | `{t: number\|null}` / `{time: number\|null}` | Hold or release the show clocks or canvas animation preview |
| `ui.eyedropper` | `{mode: menu\|transparent}` | Arm the canvas colour sampler |
| `app.open` / `app.save` / `app.export` | `{path, background?}` or `{paths, source: "os"}` / `file.save` params / `file.export` params | File operations |
| `app.reuseSlidesDialog` | `{path}` | Open the reuse-slides chooser for a presentation |
| `ui.update.offer` | `{tag}` | Offer the named update dialog (desktop only) |
| `ui.prefs` | `{units: in\|cm}` | Apply the length-unit preference |
| `app.agents` | `{controlPort?, readRoot?, writeRoot?, whenAppClosed?}` | Read/change the Preferences › AI Integrations agent settings (a confined agent request is refused); omitted from `docs/control-protocol.md` |
| `ui.iconSheet` / `ui.contextMenu` / `ui.paneState` | `{filter?, open?}` / `{part, key}` / `{part: selection\|sorter, fold?, rename?}` | Icon sheet, context menu queue, pane folding/rename |
| `app.quit` | `{save?}` | Quit without asking; `{"save": true}` saves first (untitled documents still need a human in the Save dialog) |

Notes:

- `ui.set view` maps `sorter`/`outline`/`notesPage`; anything else is `Normal` (Reading View is
  `view.reading` as a UI command).
- `deckcraft-cli app [--port PORT] [--control-token TOKEN | --control-token-file PATH] COMMAND
  [PARAMS]` or `--method METHOD [PARAMS]` sends one request with the token; default port **7979**
  (`apps/deckcraft-cli/src/main.rs`; `crates/mcp/src/lib.rs`). `DECKCRAFT_CONTROL_TOKEN` and
  `DECKCRAFT_CONTROL_TOKEN_FILE` are env fallbacks.
- Headless MCP accepts only `engine.execute`/`command`/`ui.menu.invoke`, `engine.commands`,
  `document.inspect`, `ui.pointer`, `engine.key`, `engine.text`, `ui.tool.select`, `ui.render`
  (`app.renderSlide`), `app.open`, `app.save`, `app.export`, a stub `ui.inspect` and `agent.folders`;
  every other `ui.*`/`app.*` method returns “it needs the open DeckCraft window” (`crates/mcp/src/headless.rs`).
- While the ArtCraft Launcher's *Settings › AI agents* switch names DeckCraft, the open window also
  serves this protocol on loopback for agents, publishing `agent-connection.json` (port, pid,
  `tokenFile`) in its settings folder; that server keeps 1 MiB request / 8 MiB reply limits and runs
  every request confined to the agent folders (`docs/mcp.md`; `crates/ui-egui/src/agents.rs`).

## Web page API (`window.deckcraft`)

Every web build of DeckCraft installs a page object over the same command channel
(`apps/deckcraft-web/src/api.rs`; `craft::web_api`). It is not a network port: any script
of the page's origin can call it, and a same-origin parent/opener holding the window can too.

| Function | Call | Underlying method |
|---|---|---|
| `request` | `request(method, params)` | any control method, as given |
| `execute` | `execute(command, params)` | `engine.execute {command, params}` |
| `commands` | `commands()` | `engine.commands {}` |
| `docInspect` | `docInspect(params)` | `document.inspect` |
| `uiInspect` | `uiInspect(params)` | `ui.inspect` |
| `screenshot` | `screenshot(params)` | `ui.screenshot` (adds `data: true`; an inline PNG lands in `data`) |

Each returns a Promise that resolves with the method's result or rejects with an `Error`; the call
times out after **30 s**. The shared crate refuses a 65th call waiting at once (`busy`), and a call
the page gave up on is released so the app skips it if it has not started (`apps/deckcraft-web/src/api.rs`;
`packaging/web/README.md`). Opening and saving files stay with the `?host=parent` host messages
(`deckcraft:open`, `deckcraft:save`, `deckcraft:dirty`, `deckcraft:ready`, `deckcraft:failed`) —
`window.deckcraft` drives the document, not the host. A same-origin parent can add
`&presenter=false` to disable Presenter View and its pop-up; `data-host="page"` uses DOM events on
the canvas instead of an iframe.

## MCP tools

`deckcraft-cli mcp` serves MCP over stdio. Plain `mcp` sends every tool call to the open DeckCraft
window while the ArtCraft Launcher's *Settings › AI agents* switch names DeckCraft (found through
`agent-connection.json` in the settings folder — no port or token to configure, and a window opened
later is found too); otherwise it runs its own headless session. A session that has already gone
headless stays headless. `--headless` always works without a window; `--sample` opens the sample deck
without a window. While DeckCraft is closed, the Preferences › AI Integrations choice applies (open
DeckCraft, work headless in the agent folders, or error); `--when-closed launch|headless|error`
overrides it. `--connect PORT` (`host:port` allowed) is deprecated and drives `deckcraft --control`
with `--control-token`/`--control-token-file`. Protocol revision **2025-06-18**, also
accepting 2025-03-26 and 2024-11-05 (craft-libs `craft-mcp-server`, re-exported by
`crates/mcp/src/server.rs`). Resources: `deckcraft://document`, `deckcraft://commands`; no templates.
A request frame is capped at 16 MiB (`crates/mcp/src/server.rs::MAX_FRAME_BYTES`), and a JSON-RPC
batch at **1 000 messages / 64 MiB of replies** (`MAX_BATCH_ITEMS`, `MAX_BATCH_BYTES`).

**27 tools** (`tool_definitions()`, `crates/mcp/src/tools.rs`). “RO” = `readOnlyHint`; “window” =
needs the open window (`APP_ONLY`).

| Tool | Mode | Maps to |
|---|---|---|
| `list_commands` | RO | `engine.commands` (+ `filter`) |
| `run_command` | | `engine.execute` |
| `batch` | | several commands; stops at the first error unless `keepGoing`; **1 000 commands / 64 MiB of results** |
| `new_presentation` | | `file.new` (`theme`, `blank`) |
| `open_presentation` / `list_presentations` | / RO | `file.open` (returns `alreadyOpen: true` for an open file) / `file.list` |
| `save_presentation` | | `file.save` (only `.deckcraft`/`.pptx`/`.potx`/`.ppsx`; images and other copies are refused) |
| `export` | | `file.export` (png/jpeg/pptx/deckcraft/outline/txt/rtf/pdf/gif and options) |
| `inspect_document` / `inspect_slide` | RO | `document.inspect` / `slide.inspect` |
| `render_slide` | RO | `ui.render`, returned as an image block (headless scale clamps 0.05–8, default 1) |
| `add_slide` / `go_to_slide` | | `slide.new` (layout, title, body) / `slide.go` |
| `add_shape` | | `shape.insert` (+ fill/line when given) |
| `add_text_box` | | `insert.textBox` + `text.exit` + `edit.select` |
| `set_text` | | `text.set` |
| `insert_picture` | | `insert.picture` (path or base64) |
| `insert_table` / `insert_chart` | chart takes optional `x`/`y`/`w`/`h` | `insert.table` / `insert.chart` |
| `select` / `pointer` | | `edit.select` / `ui.pointer` |
| `select_tool` / `key` / `type_text` | | `ui.tool.select` / `engine.key` / `engine.text` |
| `screenshot` | RO, window | `ui.screenshot {}` as an image block (base64 reply) |
| `call_app` | window | any control-channel method |
| `agent_folders` | RO | `agent.folders`: `read_folder`/`write_folder` (plus `read_folders`/`write_folders` when several, or `unrestricted: true` in a headless session with no roots) |

- Arguments are strict: a key not in the tool's schema is refused with the expected list
  (`unknown_argument_error` in `tools.rs`). Keys inside `run_command`'s `params` belong to the
  command.
- Connected mode validates the reply envelope (numeric `id`, boolean `ok`, exactly one of `result` or
  string `error`), caps a reply at 256 MiB and closes the connection instead of replaying on an
  invalid, unterminated or oversized reply (`crates/mcp/src/backend.rs`; `docs/mcp.md`).
- File confinement: `--automation-read-root DIR` / `--automation-write-root DIR` confine every path a
  command reads and writes, links followed; a root omitted grants none of its access, `--flag=DIR` is
  accepted, **both flags may be repeated to grant more folders**, and the roots apply to the
  in-process server only — they conflict with `--connect` and make plain `mcp` headless
  (`crates/engine/src/file_access.rs`; `apps/deckcraft-cli/src/automation_args.rs`). A save's
  temporary sibling must also be inside the write root (`crates/engine/src/io.rs`).
- In the open window, plain `mcp` runs every request confined to the Preferences › AI Integrations
  agent folders (`Documents/ArtCraft/Agents/DeckCraft` when none is set); a path outside them is
  refused, and agents can't widen them through `app.agents` (`crates/ui-egui/src/agents.rs`;
  `crates/mcp/src/agents.rs`).
- The server's instructions describe the intended flow: `new_presentation → add_slide →
  add_shape`/`add_text_box`/`insert_picture`/`insert_chart` → `inspect_slide` → `render_slide` →
  `save_presentation` (`crates/mcp/src/server.rs`).
- A headless server starts with **no document** (`Headless::new`), so call `new_presentation` or
  `open_presentation` first.
- `batch` gathers every reply before returning; on a deck with large notes, many `inspect_slide`
  calls can pass 64 MiB, after which the remaining entries are refused and the tool returns an error
  (`crates/mcp/src/tools.rs`).

## Save/open/export formats

**Open / read** (`crates/engine/src/cmd/file.rs::open_other`):

| Input | Recognised by | Notes |
|---|---|---|
| `.deckcraft` | zip whose stored `mimetype` is `application/vnd.storyteller.deckcraft+zip` (`crates/format/src/lib.rs`) | Native; legacy `.slidecraft` still read; unknown fields ignored; `chart-parts/<index>` hold retained chart payloads |
| `.pptx` / `.potx` / `.ppsx` | OOXML zip (`crates/pptx/src/lib.rs::sniff` → craft-libs `craft_pptx::sniff`) | Read via `pptx::import_report`, then repaired; unreadable slides reported as `lostSlides`; media lengths/sizes filled from headers |
| `.ppt` / `.pot` / `.pps` (97–2003) | compound file with a `PowerPoint Document` stream (`crates/ppt/src/lib.rs::sniff`) | **Import only**; masters/title masters become masters/layouts, text and pictures convert; unreadable slides reported as `lostSlides`; encrypted and PowerPoint-95 files refused; there is no `.ppt` writer |
| password-protected OOXML | `cfb::is_encrypted` | Refused with a clear message |
| `.txt` / `.md` | by extension | Outline import; Markdown headings become slides; UTF-8, UTF-16LE and UTF-16BE BOMs honoured (`crates/engine/src/cmd/file.rs::decode_outline_bytes`) |
| `.rtf` (or any RTF body) | `deckcraft_format::rtf::sniff_rtf` | Outline import through `rtf_to_outline` (`crates/format/src/rtf.rs`) |
| `.thmx` (theme), also `.pptx`/`.potx` | `design.browseTheme {path}` or `{name, data}` (`crates/engine/src/cmd/design.rs`) | Applies the theme; a `.pptx`/`.potx` also brings its master and layouts (`crates/pptx/src/lib.rs::import_theme`) |

Opening a path that is already open in the session brings that document forward and returns
`alreadyOpen: true` instead of adding a second copy (`open_index`, `crates/engine/src/cmd/file.rs`).

Native load budgets: **256 MiB for `presentation.json`**, 2 GiB per entry, 4 GiB total for media +
chart sidecars, 100 000 items (`crates/format/src/lib.rs`; `craft-libs/crates/deckcraft-format/src/lib.rs`), and the notes page size is clamped to the slide-size bounds.
Every read needs a regular file of at most 2 GiB (`crates/engine/src/io.rs::read_file`).

PPTX import budgets that show up as behaviour: **1 000 000 points per chart**, **4 000 000 points
and 256 MiB of chart decode per presentation**. A chart past those is kept as its original part
(`Chart.verbatim`), shown empty, and written back whole (`crates/pptx/src/convert.rs`;
`craft-libs/crates/pptx/src/read/chart.rs`, `crates/pptx/src/write/chart.rs`).

A chart's category-axis number format and the 1904 date system are not carried into DeckCraft's
model: `crates/pptx/src/convert.rs` sets `category_format: None` and `date_1904: false`.

**Save** (`file.save {path?, format?: deckcraft|pptx|potx|ppsx}`, `file.saveAs`, `file.saveTemplate`;
`crates/engine/src/cmd/file.rs`): **only `.deckcraft`, `.pptx`, `.potx` and `.ppsx` are presentation
save targets** (`validate_presentation_save`). An explicit `format` must be one of those and match
the path's extension; any other path (`.pdf`, `.png`/`.jpg`/`.jpeg`, `.gif`, `.txt`/`.md`/`.rtf`,
`.odp`, no extension) is refused with an error telling you to choose a presentation format or use
Export — nothing writes native bytes under a foreign name. `file.save` without a path (and no stored
path) returns `{"needsPath": true}` and writes nothing; an opened `.ppt` therefore has no stored
writable path and asks for a new name. A save canonicalizes the target (writes through symlinks),
preserves the existing file's permissions, and uses a hidden `.deckcraft.<pid>.<n>.saving` sibling
created exclusively in the target's directory, renamed over it and removed on failure
(`crates/engine/src/io.rs::write_file`). `save_bytes` (`file.saveBytes`) understands
`deckcraft|pptx|potx|ppsx` (correct content types for template and show), `outline|txt`, `rtf`, `pdf`,
`gif`; **`png`/`jpeg`/`jpg` are refused** ("saving a presentation as a single image isn't supported;
use file.export") and any other format is an error.

**Export** (`file.export`): `WRITABLE_EXTENSIONS = deckcraft, pptx, potx, ppsx, pdf, png, jpg, jpeg,
gif, txt, md, rtf`. A path with an extension must name a writable format and an explicit `format`
must name the same writer (`txt`/`outline` agree for `.txt`, `jpg`/`jpeg` agree); an extensionless
path takes the explicit `format` (`export_format_matches_path`). Unknown extensions are refused with
the supported list.

| Format | Options (optional unless shown) | Bounds / defaults |
|---|---|---|
| `png` / `jpeg` | `slide?: index`, `all?: bool`, `scale?`, `transparentBackground?: bool` (png only) | scale default 2, clamped 0.01–16 and to the renderer's 16 000 px side; JPEG quality 92; DPI = scale × 72; `all` writes `stem1.png`, `stem2.png`… (not zero-padded); a single-slide output path with no extension gets the format's extension; every index validated before any write |
| `pptx` / `potx` / `ppsx` / `deckcraft` | — | `.potx`/`.ppsx` get `template.main+xml` / `slideshow.main+xml` content types (`crates/pptx/src/lib.rs::export_as`); embedded FLAC audio becomes PCM WAV within a 64 MiB budget (`crates/pptx/src/audio.rs`) |
| `outline` / `txt` | — | plain-text outline; includes table cell text, indented so table rows stay on their slide; footer, date and slide-number placeholders are left out (`crates/format/src/lib.rs::slides_to_outline`). `.txt` / `txt` writes CRLF (`outline_txt_bytes`), `.md`/outline LF |
| `rtf` | — | Outline/RTF: one paragraph per slide title (outline level 0) and per body paragraph, keeping bold, italic and underline; footer/date/slide-number placeholders skipped (`crates/format/src/rtf.rs::slides_to_rtf`) |
| `pdf` | `layout?: slides\|notes\|handouts`, `perPage?: 1\|2\|3\|4\|6\|9` (anything else is an error), `paper?: letter\|a4\|legal\|a3`, `orientation?`, `dpi?`, `slides?: [index]\|"1-3,5"`, `includeHidden?`, `textLayer?`, `frame?` | defaults: slides layout, 6-per-page handouts, letter portrait, dpi 200 (clamped 36–600), hidden excluded, text layer on, frame on; slide artwork is raster at the DPI, capped at 64M pixels per slide; the text layer uses evaluated field values (`crates/pdf/src/lib.rs`; `crates/engine/src/cmd/file.rs::pdf_options`) |
| `gif` | `width?: px 16-3840 \| small\|medium\|large\|extraLarge`, `secondsPerSlide?: 0.1-600`, `loop?`, `slides?`, `includeHidden?` | width default medium 960 (presets 640/960/1280/1920), 5 s per slide, loop forever; one frame per slide, per-frame 256-colour palette; ≤500 frames, ≤3840 px side, ≤200M total pixels (`crates/engine/src/gif_export.rs`) |

The CLI refuses unknown output extensions for `convert`, `run --save` and `run --export` up front
(`apps/deckcraft-cli/src/main.rs::output_format`), and `run --save` also enforces
`validate_presentation_save` (editable presentation formats only).

Read-back queries: `file.info`, `file.render {slide?, scale?, edit?, transparentBackground?} →
{png: base64, width, height}`, `file.saveBytes {format?: deckcraft|pptx|potx|ppsx|outline|txt|rtf|pdf|gif} → {data: base64}`.

## CLI at a glance

`deckcraft-cli` subcommands (`apps/deckcraft-cli/src/help.rs`): `info`, `render`,
`render-transition`, `convert`, `run`, `commands`, `describe`, `app`, `mcp`, `bench`, `links`,
`version`.

- `info FILE` prints `document.inspect` JSON.
- `render (FILE | --sample) [--slide N | --all] [--scale S] [--edit] [--transparent] OUT` — PNG per
  slide; `--all` writes `slide-01.png…` in directory OUT; `--slide N` writes the single file OUT
  (a directory is refused); `--slide` 0-based; default scale 2.
- `render-transition FILE --slide N --t T[,T...] [--width PX] OUT.png`.
- `convert IN OUT` — writes through `file.export` to `.deckcraft`, `.pptx`/`.potx`/`.ppsx`, `.pdf`, `.txt`/`.md`/`.rtf`,
  `.png`/`.jpg` (first slide only), `.gif`; other extensions are refused. An opened `.ppt` must be
  converted to `.pptx`/`.deckcraft` (no `.ppt` writer).
- `run [--in FILE | --sample] [--cmd ID[=JSON] | --cmd-file FILE]... [--save OUT] [--export OUT
  [--export-params JSON]] [--print]` — commands in order; stops and saves nothing on the first
  failure; `--print` prints answers (not a printer flag), one line per command prefixed
  `<command> → ` before its JSON or plain value. `--save OUT` is an editable presentation
  (`.deckcraft`, `.pptx`, `.potx`, `.ppsx`); `--export OUT` writes copies (`file.export`, e.g. PDF,
  outline, PNG/JPEG, GIF). `--cmd-file` reads one command a line from a UTF-8 file (blank lines and
  full-line `#` comments skipped, CRLF and a BOM accepted, 16 MiB a line) and may repeat and mix
  with `--cmd` in order.
- `app [--port PORT] [--control-token TOKEN | --control-token-file PATH]` sends one authenticated
  request (default port 7979); `mcp [--headless] [--when-closed launch|headless|error] [--sample]
  [--automation-read-root DIR]... [--automation-write-root DIR]...` serves MCP over stdio (plain
  `mcp` uses the open window while AI agents are allowed, else headless; `--connect` is deprecated
  and needs the token); `bench [--runs N] [--json]`, `links`, `version` / `--version`.
<!-- os:macos -->
- The CLI is **bundled inside `DeckCraft.app`** at `Contents/MacOS/deckcraft-cli` (signed nested
  code) and the release also publishes signed/notarized arch and universal zips
  (`deckcraft-cli-0.21.0-macos-aarch64.zip`, `-universal.zip`, `-x86_64.zip`) (`packaging/macos/package.sh`).
  `Getting the CLI` in `SKILL.md` lists the bundle copy first and the checksum-verified zip
  install into `~/.local/bin`.
<!-- os:end -->
<!-- os:linux -->
- The Linux `.deb`, `.rpm` and tarball ship `deckcraft-cli` beside the app (`packaging/linux/package.sh`).
  `Getting the CLI` in `SKILL.md` lists where to find it.
<!-- os:end -->
<!-- os:windows -->
- The Windows MSI and portable zip ship `deckcraft-cli.exe` beside the app (`packaging/windows/package.ps1`).
  `Getting the CLI` in `SKILL.md` lists where to find it.
<!-- os:end -->

## Slide show setup

`show.setup {type?: speaker|browsed|kiosk, loop?, noNarration?, noAnimation?, useTimings?,
showMediaControls?, from?, to?, custom?: name}` (`crates/engine/src/cmd/review.rs`).
`show.start {from?, custom?, reading?, rehearse?, transitionPreview?, presenter?}` plays a show;
`presenter: true` forces Presenter View (including in reading mode); `transitionPreview` cannot
combine with `rehearse`, `presenter` or a custom show; show keys live in `ShowCommands`
(`crates/ui-egui/src/show/commands.rs`).

- `speaker` fills the screen (the presenter window is a second viewport).
- `browsed` runs the show **in a window** (`crates/ui-egui/src/show.rs::show_fills_screen`); it
  round-trips to and from PPTX `p:showPr`.
- `kiosk` fills the screen and loops until Esc (`crates/anim/src/show.rs`).
- The default Presenter View start is `Setting`: it opens only when the host reports zero (cannot
  count) or at least two monitors; one monitor keeps only the show window.
- `showMediaControls` round-trips through `p14:showMediaCtrls` (craft-libs `crates/pptx/src/write.rs` and
  craft-libs `crates/pptx/src/read.rs`); the rest of the media playback options (#74) are still not written.

<!-- os:macos -->
## Desktop file hand-off (macOS)

- `CFBundleDocumentTypes` declares DeckCraft Presentation (`.deckcraft`, `LSHandlerRank Owner`),
  PowerPoint Presentation/Template/Slide Show (`.pptx`/`.potx`/`.ppsx`, rank `Alternate`), and
  PowerPoint 97–2003 Presentation (`.ppt`/`.pot`/`.pps`, role `Viewer`, rank `Alternate` — import
  only), with content types and MIME types (`packaging/macos/Info.plist.in`; identical in the
  installed bundle).
- Finder open-document and quit Apple events are handled by `craft::platform::open::apple_events`
  (installed before the event loop in `apps/deckcraft/src/main.rs`) and fed into the shared
  `FileIntake`; the app drains the intake in `SlideApp::drain_intake`, opening batches through
  `open_from_system` and turning a quit request into a window close (so a dirty deck still gets the
  Save / Don’t Save / Cancel prompt) (`crates/ui-egui/src/app.rs`).
- `open_from_system` starts a show when the last file is `.ppsx` or the 97–2003 `.pps`, from the
  command line and from Finder alike (`crates/ui-egui/src/app/files.rs`).
- Running from a mounted disk image or a Gatekeeper translocation shows a standing notice to drag
  the app to Applications (`apps/deckcraft/src/install_location.rs`).
<!-- os:end -->
<!-- os:linux -->
## Desktop file hand-off (Linux)

- The desktop file declares `.deckcraft`, the PowerPoint presentation, template and show types, and the
  97-2003 types (`packaging/linux/ai.storyteller.deckcraft.desktop`).
- The command line and desktop launches use `open_from_system`, which starts a show when the last
  file is `.ppsx` or `.pps` (`crates/ui-egui/src/app/files.rs`).
<!-- os:end -->
<!-- os:windows -->
## Desktop file hand-off (Windows)

- The MSI lists DeckCraft for `.deckcraft`, `.pptx`, `.potx`, `.ppsx`, `.ppt`, `.pot` and `.pps`, and
  registers `deckcraft.exe` under App Paths (`packaging/windows/deckcraft.wxs`).
- The command line and file associations use `open_from_system`, which starts a show when the last
  file is `.ppsx` or `.pps` (`crates/ui-egui/src/app/files.rs`).
<!-- os:end -->

## Paths

Per-user runtime paths, not repo paths.

<!-- os:macos -->
| What | Location | Source |
|---|---|---|
| Settings (`ui.json`, `prefs.json`, `agents.json`, agent link files) | `~/Library/Application Support/DeckCraft` | `apps/deckcraft/src/app_dirs.rs`, `apps/deckcraft/src/agent_settings.rs` |
| Logs | `<settings>/logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB | `craft::platform::logs` (`apps/deckcraft/src/main.rs`) |
| Recovery | `…/DeckCraft/Recovery`; `<uid>.deckcraft` + `<uid>.json`, `owner-<instance>.lock`; owner-only folder on Unix | `crates/engine/src/recovery.rs` |
| Dictionaries | `DECKCRAFT_DICTIONARIES` first; `~/Library/Application Support/DeckCraft/Dictionaries`, `~/Library/Spelling`, `/Library/Spelling` | `crates/engine/src/spell.rs` |
| Save temporary | `.deckcraft.<pid>.<n>.saving` in the target's directory, created exclusively, renamed over the target, removed on failure; must pass the automation write-root check | `crates/engine/src/io.rs` |
<!-- os:end -->
<!-- os:linux -->
| What | Location | Source |
|---|---|---|
| Settings (`ui.json`, `prefs.json`, `agents.json`, agent link files) | `$XDG_CONFIG_HOME/deckcraft` or `~/.config/deckcraft` | `apps/deckcraft/src/app_dirs.rs`, `apps/deckcraft/src/agent_settings.rs` |
| Logs | `<settings>/logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB | `craft::platform::logs` (`apps/deckcraft/src/main.rs`) |
| Recovery | `$XDG_DATA_HOME/deckcraft/recovery` (or `~/.local/share/deckcraft/recovery`); `<uid>.deckcraft` + `<uid>.json`, `owner-<instance>.lock`; owner-only folder on Unix | `crates/engine/src/recovery.rs` |
| Dictionaries | `DECKCRAFT_DICTIONARIES` first; then the XDG data and hunspell/myspell folders | `crates/engine/src/spell.rs` |
| Save temporary | `.deckcraft.<pid>.<n>.saving` in the target's directory, created exclusively, renamed over the target, removed on failure; must pass the automation write-root check | `crates/engine/src/io.rs` |
<!-- os:end -->
<!-- os:windows -->
| What | Location | Source |
|---|---|---|
| Settings (`ui.json`, `prefs.json`, `agents.json`, agent link files) | `%APPDATA%\DeckCraft` | `apps/deckcraft/src/app_dirs.rs`, `apps/deckcraft/src/agent_settings.rs` |
| Logs | `<settings>/logs/deckcraft.log`, rotated to `deckcraft.1.log`/`deckcraft.2.log`, capped at 16 MiB | `craft::platform::logs` (`apps/deckcraft/src/main.rs`) |
| Recovery | `%APPDATA%\DeckCraft\Recovery`; `<uid>.deckcraft` + `<uid>.json`, `owner-<instance>.lock` | `crates/engine/src/recovery.rs` |
| Dictionaries | `DECKCRAFT_DICTIONARIES` first; `%APPDATA%\DeckCraft\Dictionaries` | `crates/engine/src/spell.rs` |
| Save temporary | `.deckcraft.<pid>.<n>.saving` in the target's directory, created exclusively, renamed over the target, removed on failure; must pass the automation write-root check | `crates/engine/src/io.rs` |
<!-- os:end -->

Environment variables:

| Variable | Effect |
|---|---|
| `DECKCRAFT_CONTROL_PORT` | default port when `--control` is not given |
| `DECKCRAFT_CONTROL_TOKEN`, `DECKCRAFT_CONTROL_TOKEN_FILE` | fallback control token when `--control-token`/`--control-token-file` are absent |
| `DECKCRAFT_LANGUAGE` | force the interface language for a run (`en`, `de`, `fr`, `es`, or a matching locale tag) |
| `DECKCRAFT_NO_PREFS` | don’t load or save `ui.json`/`prefs.json`, and keep the agent link off |
| `DECKCRAFT_NO_AUDIO` | play media silently |
| `DECKCRAFT_NO_RECOVERY` | skip AutoRecover and the recovery prompt |
| `DECKCRAFT_DICTIONARIES` | extra dictionary folders (OS path list) |
| `RUST_LOG` | log filter (default `info` for DeckCraft crates, `warn` otherwise) |
| `DECKCRAFT_WAYLAND`, `DISPLAY`, `WAYLAND_DISPLAY` | Linux display backend selection |
| `CRAFT_FONTS_DIR` | build-time checkout of `storytold/craft-fonts` |
| `CRAFT_I18N_DIR` | build-time checkout of `storytold/craft-i18n`; unset gives an English-only UI (releases require it) |
| `DECKCRAFT_BUILD_SHA`, `DECKCRAFT_BUILD_DATE` | set by the release workflow; shown in About |
| `WGPU_BACKEND`, `WGPU_DX12_COMPILER` | Windows troubleshooting only (README.md §Downloads) |

## Launch surfaces

- App: `deckcraft [--control PORT] [--control-token TOKEN | --control-token-file PATH] [--sample]
  [--show] [FILE...]`, plus `--help`/`-h` and `--version`/`-V` (both exit before the window and the
  log file). `-psn_*` is ignored. A `.ppsx` (or `.pps`) given last on the command line starts its
  show (`apps/deckcraft/src/main.rs`; `crates/ui-egui/src/app/files.rs`). The desktop parser is
  hand-rolled: an unknown argument is treated as a file path, so a mistyped flag shows up as a
  failed open, not a usage error. `deckcraft-cli` rejects unknown options.
- CLI: `deckcraft-cli help`, per-subcommand `--help`, `--version` → `deckcraft-cli <version>`.
- Web: `apps/deckcraft-web` with `trunk build --release`; query flags `?webgl`, `?blank`, `?show`,
  and `?host=parent` (+ `&author=`, `&presenter=false`) for a same-origin framing page that sends files and stores saves
  (`apps/deckcraft-web/src/host.rs`). Every build also installs `window.deckcraft`
  (`apps/deckcraft-web/src/api.rs`). Otherwise: no TCP control channel, no audio output, no
  persisted preferences; files download.
