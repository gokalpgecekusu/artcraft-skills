# DesignCraft agent surfaces at a glance

All paths are repo-relative to https://github.com/storytold/designcraft.

The registry holds the engine ids (count below) and **219 UI rows**; MCP has 27 tools, the control channel 29 arms /
32 method strings, the CLI 11 subcommands, the native format version 5, and hyphenation covers 23
languages. Related surfaces: save-as-IDML with its loss guard (§1, §7), `links.relinkFiles`,
`file.new {binding}` plus the `rtlFeatures` interface preference (§10), `ui.set {linkBadge}` and the
appearance keys (§4), and plain `mcp` refusing to start without both automation roots (§1, §3).

<!-- os:macos -->
Engine ids on macOS: **612**.
<!-- os:end -->
<!-- os:linux -->
Engine ids on Linux: **612**. Read `Cmd` in shortcuts as `Ctrl`, and `Option` as `Alt`.
<!-- os:end -->
<!-- os:windows -->
Engine ids on Windows: **611**. `file.printerMedia` is compiled on Unix only (`crates/engine/src/cmd/print.rs`). Read `Cmd` in shortcuts as `Ctrl`, and `Option` as `Alt`.
<!-- os:end -->

Read the relevant section below rather than the entire catalog.

## 1. CLI (`designcraft-cli`)

See [CLI and script syntax](surface-cli-and-scripts.md).

## 2. Script syntax and limits (`designcraft-cli script`, `script.run`, MCP `batch`)

See [CLI and script syntax](surface-cli-and-scripts.md).

## 3. MCP tools (`designcraft-cli mcp`) — 27

See [MCP tools](surface-mcp.md).

## 4. Control channel (`designcraft --control PORT`)

See [Live control channel](surface-control.md).

## 5. Coordinates, text offsets and page indices

See [Geometry, offsets, pages and guides](surface-geometry.md).

## 6. Guides and custom column guides

See [Geometry, offsets, pages and guides](surface-geometry.md).

## 7. Placed graphics, placed PDFs, layer options and Save as IDML

See [Placed PDFs, graphic layers and IDML loss guard](surface-graphics-idml.md).

## 8. Other engine/UI surfaces still current

See [EPUB, type, alignment and export/print](surface-export-type.md).

## 9. Shortcut import (`window.importShortcuts`)

See [Shortcuts and sample command recipes](surface-shortcuts-examples.md).

## 10. Sample commands that create or change content

See [Shortcuts and sample command recipes](surface-shortcuts-examples.md).

## 11. Live discovery and pitfalls

See [Discovery, pitfalls and newer surfaces](surface-discovery-pitfalls.md).

## 12. Newer and changed surfaces

See [Discovery, pitfalls and newer surfaces](surface-discovery-pitfalls.md).
