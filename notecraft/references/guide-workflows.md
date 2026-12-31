# notecraft — Working with an AI agent

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Working with an AI agent

* **Use `notecraft-cli` or MCP; fall back to the control channel only when the user needs the
  window** (visible screenshots, live theme, clicks). Never drive the GUI blind.
* **Read before you write.** `write_page` replaces the whole body; call `read_page` first, and
  pass `expected_body` through `execute`/`page.save` when another writer may be active.
* **Respect the page's format.** HTML pages take inner-body HTML; `cmgfm` pages take Markdown
  after the front matter. Writing the wrong format mangles the page. Keep `<meta>`/front-matter
  keys intact; unknown keys are preserved by the app but not by hand edits.
* **Stay inside the notebooks folder.** The engine resolves and confines paths for both the CLI
  and MCP. Automation over MCP or the control channel's `engine.execute` runs as a non-local
  caller and refuses every host-path command (`notebook.open`, `notebook.close`,
  `notebook.create folder=…`, `cloud.folders`, `export.write`, `backup.now`, `backup.list`,
  `backup.restore`, `calendar.events`, `task.create`, `page.attach`, `page.transcript`); run those
  through the local `notecraft-cli run` or the window instead (`crates/engine/src/commands.rs`
  `host_path_command`, `crates/engine/src/session.rs`). `docs/mcp.md` still lists older exceptions.
* **Screenshots stay in the notebooks folder.** MCP `screenshot` / control `ui.screenshot` with
  `path` writes a new `.png` inside the notebooks folder and never overwrites; omit `path` for
  base64.
* **Deleting is deliberate.** There is no delete tool; use `execute` with `node.delete` (recycle
  bin) or `recycle.purge` (permanent), and only with explicit user intent. Inside a protected
  section `node.delete` deletes permanently instead of recycling; pass
  `disposition=recycle` or `disposition=permanent` to refuse any other outcome.
* **Close what covers the window.** A first-use wizard or other modal takes its clicks and keys:
  read it from `ui.inspect` `dialog`, then close it with `ui.dialog.close` / `close_dialog`
  instead of clicking coordinates (`docs/control-protocol.md`).
* **Never edit `.notecraft/`** (versions, recycle bin, templates) or `_protected.ncsafe` by hand.
  They are app-managed; a hand edit can lose versions or corrupt a protected section.
* **A locked page is read only**: `page.read_only` reports it, and a save, title change, version
  restore or pasted picture is refused until `locked=false`, which is the user's decision, not a
  script's (`crates/store/src/page.rs`).
* **Repair by validation, not guesswork.** Run `notecraft-cli check NOTEBOOK` after any direct
  file edit; it reports missing/duplicate ids, broken names, conflict copies and paths that are
  too long (`docs/folder-format.md` §11).
* **Legitimate jobs**: bulk-create pages from an outline, rewrite or template page bodies, tag and
  search across notebooks, convert a OneNote backup, a Joplin export or an Obsidian vault into a
  notebooks folder, prepare CSV/HTML/Markdown inputs, verify exports by reopening the output
  folder as a notebook,
  and inspect tree/page metadata before a migration.
* **Do not attempt**: writing `.one` files, producing text-based PDFs, expecting OneNote menus or
  live co-authoring, editing protected sections without the password, or bulk-purging the recycle
  bin without a backup.
