# figcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

**Automation surfaces**
- **`figcraft-cli`** — headless engine with **11 subcommands**: `info`, `diff`, `export`,
  `convert`, `render`, `run`, `commands`, `mcp`, `plugin publish`, `connect publish`, `perf`
  (`apps/figcraft-cli/src/{args,diff}.rs`, `docs/cli.md`).
<!-- os:macos -->
  It ships **inside the app bundle**.
<!-- os:end -->
<!-- os:linux -->
  The `.deb`, `.rpm` and tarball ship `figcraft-cli` beside `figcraft`.
<!-- os:end -->
<!-- os:windows -->
  `figcraft-cli.exe` ships beside `figcraft.exe`.
<!-- os:end -->
  `export --layout flat|flutter|ios|android`, `--format` adds `jam`/`mp4`/`webm`,
  `--output-intent`, `convert --library <path>`, `mcp --when-closed launch|headless|error`;
  `mcp --attach` is **deprecated**. `figcraft-cli commands --json` is the live catalog (809 entries).
- **`diff`** compares two files by kind and exits 1 when a count differs — the cheapest round-trip
  check (`apps/figcraft-cli/src/diff.rs`).
- **Control channel** — `figcraft --control <port>`, loopback-only, newline-delimited JSON, **19
  methods**: `engine.execute`, `engine.commands`, `events.poll`, `document.inspect`, `node.get`,
  `ui.inspect`, `ui.pointer`, `ui.key`, `ui.type`, `ui.input`, `ui.menu.invoke`, `ui.set`,
  `ui.screenshot`, `ui.render`, `window.new`, `window.list`, `window.focus`, `agent.folders`,
  `app.quit` (`crates/ui-egui/src/control.rs`, `apps/figcraft/src/control_server.rs`,
  `docs/control-protocol.md`). Authenticates with a per-launch token in
  `<settings folder>/control/<port>.token` (or `FIGCRAFT_CONTROL_TOKEN`, ≥32 chars);
  `pref.agents` refuses changes from the control channel or any agent.
- **Agents channel** — `craft_automation::agents::AgentLink`: a second loopback channel while the
  person allows agents — **Preferences › AI agents… › Let AI agents use this window** (off by
  default), or with the suite's `AI-MCP` flag the ArtCraft Launcher's switch naming FigCraft — with
  a persistent owner-only token (`<settings folder>/agent-control.token`) named with the port in
  `agent-connection.json`, and a **challenge handshake** (`auth.challenge`/`auth`) or
  `auth {token}`; requests ≤1 MiB, replies ≤8 MiB, confined to the agent folders or the app's own
  automation roots (`apps/figcraft/src/agents.rs`, `crates/ui-egui/src/agents.rs`). A `--control`
  window has no agents channel; a Nightly never listens.
- **MCP server** — `figcraft-cli mcp` (**routes to the open app while agents are allowed, else runs
  headless for its whole run**), `mcp --headless`, or deprecated `mcp --attach <port>`; **both
  automation roots are required on every route except `--attach`**; **27 tools**, **3 resources + 3
  templates**, **8 prompts** (`crates/mcp/src/{tools,resources,prompts}.rs`, `docs/mcp.md`).
  `list_commands` takes `brief: true`; tools include `design_documents` and `mermaid_to_board`;
  `export` is non-read-only; `figcraft://markdown/{id}` is a resource template.
- **In-app agent** — uses `figcraft_mcp::tool_definitions` over a UI-thread bridge; subscription
  CLIs get an ephemeral loopback MCP endpoint (`crates/agent/src/mcp_http.rs`).
- **Web page API** — `window.figcraft` with `?control` or `data-control`: `request`, `execute`,
  `commands`, `docInspect`, `uiInspect`, `screenshot`, `inspect`, `openFile`, `captureDownloads`,
  `files`, `readFile` (`apps/figcraft-web/src/api.rs`).
- **Live sessions from a script** — **26 `collab.*` commands**, including `collab.serverFiles`,
  embed codes (`collab.embedCode`), link expiry (`expires`), emotes and high-fives; off-loopback
  hosts serve pinned TLS with a per-session Ed25519 certificate (`crates/collab-net/src/cert.rs`,
  `docs/collab-protocol.md`).
- **Plugins** — sandboxed WebAssembly (wasmi, metered; no fs/sockets/clock/randomness; host-proxied
  HTTPS by manifest host); **API version 16** (panels, widgets, shipped/team libraries, network
  reads and data-sending, code generators, editor-change callbacks); per-plugin document data
  (`document.pluginData`/`setPluginData`), layer `guid`s, directories with install/update/ratings
  (`plugin.directory.*`; `crates/plugin/src/manifest.rs`, `docs/plugins.md`).
- **Templates and examples** — **nine design starters** (incl. 54-icon set and **watch face** 466×466
  with AOD twin), **five board templates**, **five example documents**, **11 example plugins**
  (README says nine; the directory has 11) (`crates/engine/src/content/templates.rs`,
  `plugins/examples/`).
- **Custom shortcuts and fonts** — `pref.shortcut`, `pref.shortcutsReset`,
  `pref.shortcutsExport`/`pref.shortcutsImport` (`figcraft.shortcuts` JSON file), Keyboard shortcuts
  panel (`crates/engine/src/keymap/custom.rs`); font stand-ins (`FIGCRAFT_FONT_STAND_INS`,
  `text.standIn`/`standIns`/`clearStandIn`) and `font.replace` (`crates/engine/src/fonts.rs`).

**Platform and runtime facts**
- WebAssembly build: **yes**. Browser build joins/publishes live sessions but cannot host
  local-network ones, keeps one window, has no system fonts/accessibility tree/Agent tab, no
  HEIC/AVIF/video decode, no camera-raw development, no MP4/WebM motion export and silent or absent
  timeline audio (`crates/format/src/{penpot_web,sketch_web,video_web}.rs`, `docs/harness.md`).
- Releases: macOS universal, Windows x64/arm64 (32-bit x86 from source), Linux (AppImage, deb, rpm,
  Flatpak, tarball), FreeBSD 15.1+, web (`packaging/`, `README.md`).
<!-- os:macos -->
  macOS also installs with `brew install --cask figcraft`.
<!-- os:end -->
- **Session restore and tabs**: reopens windows, tabs and **tab groups** (`tabGroup.*`,
  named/coloured/folded; `file.moveTab`); `--fresh` or holding Shift at start (Windows/macOS/X11)
  skips the saved session; unreachable online files reopen retryable (`session.retry`); file watcher
  syncs saved files across instances; `file.reopenClosed` restores closed tabs
  (`apps/figcraft/src/{args,file_watch}.rs`, `crates/engine/src/restore.rs`).
- Accessibility: AccessKit names/roles on every desktop window, board objects read in reading
  order, F6 cycles regions, reduced motion, interface accent colour (`pref.accentColor`); browser
  `#present=` link is view-only (`crates/ui-egui/src/{a11y,view_only}.rs`).
- Several **windows** with tabs/groups and panels; first run opens the **home screen** (Recents,
  Online, Templates, project folders/favourites via `projects.*`, needing a window)
  (`crates/ui-egui/src/{windows,home}.rs`, `crates/engine/src/cmd/projects.rs`).
- Shared code pinned to one `storytold/craft-libs` rev `6086036` (`Cargo.toml`): `craft-fig`,
  `craft-figcraft-format`, `craft-svg`, `craft-pdf`, `craft-penpot`, `craft-sketch`, `craft-zip`,
  `craft-figma-rest`, `craft-raw`, `craft-develop`, `craft-image-codecs`, `craft-video`/
  `craft-media`, `craft-audio`, `craft-tablet` (pen pressure), `craft-control`,
  `craft-automation`, `craft-atomic`, `craft-web-api`.
