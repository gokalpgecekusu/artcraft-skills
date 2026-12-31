# DesignCraft — MCP tools

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 3. MCP tools (`designcraft-cli mcp`) — 27

Source: `crates/mcp` (`tools.rs` — `tool_definitions`, `dispatch`; `server.rs`, `headless.rs`,
`backend.rs`); `docs/mcp.md`. Every input schema is closed (`additionalProperties: false`) and the
server checks keys at every level it lists (a misspelt key in a `batch` step, a `pointer` event or
`mods` is a `-32602` naming its path); every tool carries all four MCP hints — `readOnlyHint`,
`destructiveHint`, `idempotentHint`, `openWorldHint`. Protocol: newline-delimited JSON-RPC 2.0 on
stdin/stdout through the shared `craft-mcp-server`; logs on stderr. An argument a tool
doesn't take, and a command `params` key the command doesn't name, are invalid-params errors;
`execute` and `batch` check every step before the first runs.

| Group | Tools |
|---|---|
| commands (3) | `list_commands` (filter, enabledOnly; returns `{count, commands}`), `execute`, `batch` |
| document (7) | `inspect_document`, `get_story`, `set_story_text`, `new_document`, `open_document`, `save_document`, `place_image` |
| render (3) | `render_page`, `export_png`, `screenshot` |
| input (5) | `select_tool`, `pointer`, `key`, `type_text`, `ime` |
| window (8) | `click`, `drag`, `menu_list`, `ui_inspect`, `ui_set`, `dialog_set`, `dialog_confirm`, `dialog_cancel` |
| agent (1) | `agent_folders` |

- Headless: in-process `designcraft_engine::Session`, starts with an empty Letter document;
  `--sample` opens the sample magazine. `--automation-read-root`/`--automation-write-root` confine
  file access (in-process only, repeatable).
- Connected: `--connect PORT` (or `HOST:PORT`) proxies to the window that takes agents on that
  port (inside its agent folders, no roots of its own; it refuses an app started with
  `designcraft --control PORT`, which keeps agents inside no folders, and never falls back
  headless). With both automation roots, plain `mcp` likewise uses the open window while agents
  may use it and its agent folders lie inside the roots, else works headless inside them. Window
  tools (`screenshot`, `click`, `drag`, `menu_list`, `ui_inspect`, `ui_set`, `dialog_*`) return an
  error in headless mode, and UI-only commands (`view.*`, `window.*`, `help.*`,
  `edit.dynamicSpelling`, `app.*` except `app.links`) error too (`docs/mcp.md` "Modes"). This is
  how `window.importShortcuts`, `view.goBack`/`view.goForward`, `view.linkBadge`, `window.theme`
  and the paragraph dialogs are reached from MCP. An agent in a window cannot run
  `app.agentSettings` (it chooses the agent folders); the person's `--control` channel can.
- Connected `list_commands` returns engine **and** UI commands (UI entries carry `"ui": true`);
  headless `list_commands` returns engine commands only.
- Resources: `designcraft://document`, `designcraft://commands` (`resources/list` / `resources/read`).
  `app.links` works everywhere; `help.about {tab?}` opens the About window in the
  running app.
- **Schema keys:** `new_document` takes `binding: leftToRight|rightToLeft`;
  `ui_set` takes `linkBadge` (View › Extras › Show/Hide Link Badge) and `theme`, `appearanceMode`,
  `contrast`, `motion`, `scope` (the suite-shared appearance; `brightness` keeps its levels).
- **Tables without a selection:** a table command whose params list `story?`/`table?` can be
  driven by `table` (the id `table.insert`/`table.get` return) and optionally `story`, even with
  nothing in a table selected; a range is optional and the whole table is the default. A missing
  table, or one not in the given story, is an error (`docs/mcp.md` §Tables without a selection;
  `crates/engine/src/cmd/table/target.rs`).
