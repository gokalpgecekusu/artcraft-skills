# DesignCraft — Live control channel

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 4. Control channel (`designcraft --control PORT`)

Source: `apps/designcraft/src/control_server.rs` (`MAX_LINE` = 4 MiB, `MAX_CONNECTIONS` = 16);
`crates/ui-egui/src/control.rs` (`handle_request`); `docs/control-protocol.md`. Start with
`designcraft --control PORT` or `DESIGNCRAFT_CONTROL_PORT`. JSON lines on `127.0.0.1`; one
request/one reply per line (the reply echoes the request's `id`). **29 unique dispatch arms and 32
accepted method strings** (31 dotted names plus the legacy `command` alias); `ui.set` also takes the
`linkBadge` key and the appearance keys; the new method is `ui.objectStyleWitness`.

Rules that matter: only requests are read; a line that is not a JSON object with a string `method`
gets one error reply and the connection is closed, so anything after it on that connection never
runs; an HTTP request line (a browser's cross-origin `fetch`, `GET /`) is rejected and the
connection closed **before** the body runs, so a web page cannot drive the channel; max 16
connections; lines are capped at 4 MiB; **no authentication** (enable only while in use); the web
build has no control channel. Clients that get an error reply should reconnect
(`docs/control-protocol.md`).

| Method | Params / purpose |
|---|---|
| `engine.execute` / `ui.menu.invoke` / `command` | `{command, params}`; without `params`, `ui.menu.invoke` acts like choosing the menu item (opens dialogs); an unknown params key is an error |
| `engine.commands` | every engine command plus UI commands (`"ui": true`) in the running app |
| `document.inspect` | pages (incl. `gutter`, `customColumns`, `columnRects`), spreads, items, stories (overset), styles, swatches, selection (incl. `guides`), `canUndo` |
| `ui.inspect` | tool, UI state, view, canvas rect, window, documents, dialog, perf, `appearance` |
| `ui.objectStyleWitness` | diagnostics witness for the Object Style chooser: `{enable?, reset?}` toggles recording; reading returns recorded passes (keys, focus, chooser/AX facts) and never advances a frame or mutates input (`crates/ui-egui/src/control.rs` `object_style_witness`) |
| `ui.menu.list` / `ui.tool.list` / `ui.tool.select` | menus / tools / select a tool |
| `ui.pointer` | `{events:[{kind: down\|drag\|up\|move\|doubleclick, x, y, space? ("screen"\|"canvas"; default doc points), clicks?, mods?}], mods?}` through the active tool; returns selection, tool, cursor |
| `ui.key` / `ui.text` | `{key, shift?, alt?, cmd?, ctrl?}` synthetic key / `{text}` inserts at the explicit caret, or types into a focused field or dialog |
| `ui.ime` | `{preedit?, active?: [start, end], commit?}` input-method events as the system IME sends them |
| `ui.paste` | `{text}` (what Ctrl/Cmd+V delivers: text, or SVG markup as editable paths) or `{image}` (an image file as base64 into the selected empty frame); the system clipboard is never read |
| `ui.move` / `ui.click` / `ui.drag` | real egui pointer input in screen points (reaches widgets/menus/dialogs); `button?`, `count?` (1–255), `steps?` (drag, default 8) |
| `ui.set` | `brightness`, `panel`, `status`, `rulers`, `frameEdges`, `guides`, `baselineGrid`, `documentGrid`, `textThreads`, `linkBadge`, `screenMode`, `zoom`, `page` (1-based), `fit`, `controlBar`, `closePanel`, `dockExpanded`, and the appearance keys `theme`, `appearanceMode`, `contrast`, `motion`, `scope` |
| `ui.dialog.open` / `.set` / `.confirm` / `.cancel` | open a dialog by id (`{id, fields?}`) and fill/close it |
| `ui.resize` / `ui.focus` | window size / focus |
| `ui.screenshot` / `ui.render` | window PNG / headless page render (page 0-based, scale, bleed; PNG, or base64 without a path) |
| `app.open` / `app.save` / `app.export` | files (export = PNG of a page) |
| `app.quit` | quits **without** asking about unsaved changes (the `app.quit` command / Cmd+Q asks) |

<!-- os:macos -->
On macOS, the egui shortcut handler skips default shortcuts owned by the native menu (incl.
Command-Z), and `ui.key` does not synthesize Cocoa menu events.
<!-- os:end -->

Notes: after a drag wait for both the expected document state and
`document.inspect.canUndo` before testing undo;
use `ui.menu.invoke` to test a menu command (`docs/control-protocol.md`). `ui.click`/`ui.drag`
validate the whole gesture before queuing input: at most 10,003 pending events
(`MAX_PENDING_POINTER_EVENTS`, `crates/ui-egui/src/control.rs`); a click uses
1 + 2×`count`, a drag 1 + `steps` + 2×`count`; over-budget requests return `ok: false` and leave
the queue unchanged.

Panel docking is driven by UI commands through `engine.execute` (`docs/control-protocol.md` §Shared
panel docking): `window.panel.move {panel, anchor, zone?: tab|center|left|right|top|bottom, before?}`,
`window.panel.float {panel, x?, y?, width?, height?}`, `window.panel.dock {panel, anchor?, zone?,
before?}`, `window.panel.activate {panel}`, `window.panel.close {panel}`, and
`window.panel.layout {action}` with the shared MoveFloating/ResizeSplit/Move/SetStackOpen schema.

Headless window screenshots with no visible window:
`cargo run -p designcraft-ui-egui --example ui_shot -- script.jsonl`
(`crates/ui-egui/examples/ui_shot.rs`): each line is a control request, `{"shot": "out.png"}` or
`{"steps": n}`; a first line `{"empty": true}` skips the sample document.
