---
name: materialcraft
description: >-
  MaterialCraft is the ArtCraft team's open-source pure-Rust node-based procedural material designer:
  build tileable PBR materials from primitives and a 549-package SBS library in a node graph, preview in
  2D and on a CPU-rendered 3D model, and export maps, MaterialX OpenPBR or a procedural `.mcmat`. Native
  documents are `.sbs` packages and self-contained `.mcraft` archives; `.mcmat` materials are procedural
  recipes TextureCraft paints and re-cooks. Trigger whenever the user mentions MaterialCraft — or an
  `.sbs`, `.mcraft` or `.mcmat` material — asks what it does, how to script, automate or headlessly
  drive it (`materialcraft-cli`, MCP, the JSON control channel), wants a material built or exported,
  MaterialX baked, a material published, or the app troubleshot — and when the job is "make me a
  tileable brick material" or "export base color/normal/roughness maps". Not for painting textures onto
  a mesh (that is TextureCraft). Read this first.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches MaterialCraft 0.5.0.

# MaterialCraft

**Start here.** Node-graph procedural PBR material designer: `.sbs`/`.mcraft` documents, `.mcmat` procedural materials, map and MaterialX OpenPBR export.
- Route: headless `materialcraft-cli` (12 subcommands) → `materialcraft-cli mcp` (21 tools) → `--control <port>` JSON channel → GUI.
<!-- os:macos -->
- Version check: `"/Applications/MaterialCraft.app/Contents/MacOS/materialcraft-cli" --version` must print `materialcraft-cli 0.5.0 (...)`; the bundle CLI is not on `PATH` by default.
<!-- os:end -->
<!-- os:linux -->
- Version check: `materialcraft-cli --version` must print `materialcraft-cli 0.5.0 (...)`. The deb and rpm put it on `PATH`; for other packages see *Getting the CLI* below.
<!-- os:end -->
<!-- os:windows -->
- Version check: `& "$env:ProgramFiles\MaterialCraft\materialcraft-cli.exe" --version` must print `materialcraft-cli 0.5.0 (...)`. The installer does not add the CLI to `PATH`: in this guide `materialcraft-cli` means `& $cli`, set in *Getting the CLI* below.
<!-- os:end -->
- First move: `materialcraft-cli info <file>` to inspect a package, or `commands --filter <text>` before scripting an id.
- Biggest limit: no GPU renderer and no in-app mesh-map baker; the 3D view is CPU-only (BVH ray casts, CPU displacement).

## Overview

MaterialCraft is an open-source (MIT OR Apache-2.0), pure-Rust **node-based material designer** for
procedural, tileable PBR materials — the ArtCraft suite's material-authoring app, modelled on the
professional node-graph material workflow. It is SBS-first: the document is SBS XML (`.sbs`)
or a self-contained MaterialCraft Project (`.mcraft`), and Rust implements only native primitives,
while SBS library graphs — 549 packages including 954 reusable functions — load from the library
folder. It is in active development: `ROADMAP.md` records 494 exact cases out of 546 measured roots
and states that full numerical compatibility, reference-application reopen and arbitrary SBS round
trips are **not** established. It runs on macOS, Windows, Linux and FreeBSD and in the browser
through WebAssembly. Source: GitHub `storytold/materialcraft`.

The governing idea matches the suite: **every user-visible action is an engine command with a stable
id** (`graph.wire.insertDot`, `graph.instance.add`, `material.cook`, `file.saveAll`, … —
`crates/engine/src/commands.rs`), and the UI, `materialcraft-cli`, the JSON control channel, the
JSON-lines server and the MCP server all run commands through that one registry. A cook is
content-addressed and cached, only nodes downstream of an edit re-cook, and a superseded background
cook is cancelled.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): One command registry, several ways in; Packages, Explorer, linked graphs; Nodes, functions, patterns, library.
- [Capabilities (2)](references/guide-capabilities-02.md): Cook, export, portable materials.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Use for installation, command discovery, CLI/MCP/control usage, exact flags, app-specific operations and examples.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [MaterialCraft — engine command index](references/commands.md)
- [MaterialCraft — library, formats and presets index](references/library.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
