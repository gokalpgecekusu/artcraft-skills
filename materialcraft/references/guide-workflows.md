# materialcraft — Working with an AI agent

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Working with an AI agent

- Treat `command_list`, `library_list`, `library.tree`/`library.functions` and `nodes` as the
  discovery contract; never invent a node id, primitive name, command id or parameter name. Every
  command reports whether it is enabled in the current session.
- **Verify a cook, don't assume it**: `session.inspect` returns node cook errors, output sizes and
  mean values; `cook` prints per-node timings and errors; `render` gives a PNG you can inspect
  without a GUI. Linked instances whose source is missing report a cook error — not an empty
  material.
- **Choose the container on purpose**: `.mcraft` is one file (best for transfer, including linked
  dependencies); `.sbs` is XML plus `resources/` (best for review and version control). Both
  round-trip the same package; do not claim a lossless round trip for a file you did not save and
  reopen.
- **A `.mcmat` v3 is a procedural recipe, not a texture bake**: it holds `source.sbs` and reachable
  dependencies/resources; the consumer re-cooks at its own size/values. If you need images, export
  them yourself (`--profile maps` or `materialx`), and do not tell a user a `.mcmat` contains
  ready-made maps.
- When importing SBS, read the warnings: unsupported parameters and missing nodes become warnings
  and placeholders, not silent value changes. `library.tree` entries marked `missing` refuse to
  insert with a reason.
- Do not drive the GUI blind; the only window automation is the control channel's synthetic input
  (`ui.input`, `ui.click`, …), in the open window or through the deprecated bridge. If a command
  does not exist, say so rather than scripting a click sequence.
- Mind the sandbox: in the open window agents read/write only the agent folders (`agent_folders`
  prints them); headless MCP is confined to `--read-root`/`--write-root` (2 GiB per read,
  `crates/automation/src/workspace.rs`). `command.run` refuses host paths and every `file.*`
  command; `ui.menu.invoke` refuses File ▸ Save/Save all/Send to TextureCraft, and `ui.set` refuses
  `recent`/`export`/`exportDraft`. Use `package_open`, `package_save`, `bitmap_import`,
  `outputs_export`, `material_export`.
- The control token grants full command authority, including host files — treat it as a secret and
  never print it into a shared log. In the open-window setup there is no token in the MCP config:
  the app publishes it in a user-only file.
