# texturecraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

<!-- os:macos -->
1. Installed version: `"/Applications/TextureCraft.app/Contents/MacOS/texturecraft-cli" --version`
   → expect `texturecraft-cli 0.7.4 (<sha> <date>)`. If it differs, the installed build wins: re-read
   `commands --json`, MCP `tools/list`, serve `methods` and `--help`, and trust those over this
   document.
<!-- os:end -->
<!-- os:windows -->
1. Installed version: `& "$env:ProgramFiles\TextureCraft\texturecraft-cli.exe" --version`
   → expect `texturecraft-cli 0.7.4 (<sha> <date>)`. If it differs, the installed build wins: re-read
   `commands --json`, MCP `tools/list`, serve `methods` and `--help`, and trust those over this
   document.
<!-- os:end -->
<!-- os:linux -->
1. Installed version: `texturecraft-cli --version`
   → expect `texturecraft-cli 0.7.4 (<sha> <date>)`. If it differs, the installed build wins: re-read
   `commands --json`, MCP `tools/list`, serve `methods` and `--help`, and trust those over this
   document.
<!-- os:end -->
2. Live registry and counts: `texturecraft-cli commands --json` counts the registry (257 ids;
   `--filter <text>` finds one) and `--help` lists the 10 subcommands. `texturecraft-cli mcp
   --headless --read-root R --write-root R` answers `tools/list` with 23 tools; `texturecraft-cli
   serve --read-root R --write-root R` answers `methods` with 17. Expect 16 control methods
   (+`agent.folders`) and `docs/parity.md` 63/64 menu items. Never trust a static number over these
   outputs.
3. `session.inspect` after each mutation — layer stack, mask targets, fill sources, generator detail,
   tile `bakeEnabled`, baked maps, `outOfDate`, `modified`, painted tile counts and `bakePreview`.
4. Bake: `bake.settings` for the effective per-set model, `bake.run` for its `{baked, tracer}` result,
   then `bake.log` **in the same session** — a fresh one-shot `run` sees an empty log, so use `batch`
   steps or the control channel. `session.inspect` confirms each set's `baked` maps. App-only (GUI
   running, not headless): `ui.bake.start` + `ui.inspect` confirm the streamed stage.
5. Imported maps: the reply's `assigned` and `unmatched` lists are the receipt; a file that matches
   no set or map, a duplicate slot or tile, and a UV-tiled set missing a tile are listed.
6. Exports: `textures_export`/`export` returns the written files; check names, packing, per-format
   bit depth, UDIM tiles and companion USD/MaterialX output against the preset.
7. Frame-loop work: `debug.frames` before/after; `strokeEnd` names the frame a scripted stroke
   committed.
