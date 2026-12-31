---
name: deckcraft
description: >-
  DeckCraft is the ArtCraft open-source PowerPoint-compatible presentation app for macOS (also
  Windows, Linux, FreeBSD and the web): slides, masters and layouts, shapes, 3-D, text, tables, charts,
  SmartArt, media, transitions and animations; `.pptx`/`.potx`/`.ppsx` and `.deckcraft` read/write,
  `.ppt`/`.pot`/`.pps` import, PDF/PNG/JPEG/GIF export. Driven by 333 scriptable commands, a 12-subcommand
  `deckcraft-cli`, a JSON control channel, a 27-tool MCP server and the web build's `window.deckcraft`
  page API. Use whenever the user mentions DeckCraft, `.deckcraft` or `deckcraft-cli`, asks what it can
  do, wants to build, edit, render, present, export, verify, repair, troubleshoot or script a deck — even
  if the app is not named but the job is presentation work ("make a deck", "turn this outline into
  slides", "export these slides to PDF", "why did my PPTX lose its animations?"). Not for page layout
  (brochures, books) — that is DesignCraft.
---

Matches DeckCraft 0.21.0.

# DeckCraft

**Start here.** DeckCraft makes and exports PowerPoint-compatible decks: slides, masters, layouts, shapes, text, tables, charts, SmartArt, media, transitions and animations; it reads/writes `.pptx`/`.potx`/`.ppsx` and `.deckcraft`, imports `.ppt`, and exports PDF/PNG/JPEG/GIF.

- **Route:** headless `deckcraft-cli` (`run`, `render`, `convert`, `info`, `mcp --headless`) → stdio MCP (`deckcraft-cli mcp`, which uses the open window while the ArtCraft Launcher's Settings › AI agents switch allows it and otherwise runs headless) → token-authenticated loopback control channel (`deckcraft --control PORT --control-token-file PATH`) → GUI; a web build installs `window.deckcraft`.
<!-- os:macos -->
- **Installed-version check:** `/Applications/DeckCraft.app/Contents/MacOS/DeckCraft --version` must print `deckcraft 0.21.0`, and `/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli --version` must print `deckcraft-cli 0.21.0` (the bundle ships the CLI beside the app). A `deckcraft-cli` already on `PATH` can be an older build even when its command count matches.
<!-- os:end -->
<!-- os:linux -->
- **Installed-version check:** `deckcraft --version` must print `deckcraft 0.21.0`, and `deckcraft-cli --version` must print `deckcraft-cli 0.21.0` (the `.deb` and `.rpm` put both in `/usr/bin`). A `deckcraft-cli` already on `PATH` can be an old build even when its command count matches.
<!-- os:end -->
<!-- os:windows -->
- **Installed-version check:** `& "$env:LOCALAPPDATA\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe" --version` (Windows PowerShell; an all-users install is under `$env:ProgramFiles\ArtCraft\DeckCraft`) must print `deckcraft-cli 0.21.0`; it is installed beside `deckcraft.exe`. A `deckcraft-cli` already on `PATH` can be an old build even when its command count matches.
<!-- os:end -->
<!-- os:macos -->
- **A stale CLI is drift, not a correction:** the app bundle decides; use the matching 0.21.0 CLI — the one inside `DeckCraft.app` — before using `commands`/`describe`, and never rewrite the counts below from an older CLI. If the app bundle itself is not 0.21.0, the installed app wins — re-derive ids and counts from a CLI that matches it.
<!-- os:end -->
<!-- os:linux -->
- **A stale CLI is drift, not a correction:** the installed app decides; use the 0.21.0 CLI that ships with it before using `commands`/`describe`, and never rewrite the counts below from an older CLI. If the installed app itself is not 0.21.0, it wins: re-derive ids and counts from the CLI that ships with it.
<!-- os:end -->
<!-- os:windows -->
- **A stale CLI is drift, not a correction:** the installed app decides; use the 0.21.0 CLI that ships with it before using `commands`/`describe`, and never rewrite the counts below from an older CLI. If the installed app itself is not 0.21.0, it wins: re-derive ids and counts from the CLI that ships with it.
<!-- os:end -->
<!-- os:macos -->
- **Fast loop:** `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`, then `deckcraft-cli info probe.deckcraft` and `deckcraft-cli render probe.deckcraft --all out/`.
<!-- os:end -->
<!-- os:linux -->
- **Fast loop:** `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`, then `deckcraft-cli info probe.deckcraft` and `deckcraft-cli render probe.deckcraft --all out/`.
<!-- os:end -->
<!-- os:windows -->
- **Fast loop:** `& $cli run --cmd 'file.new={}' --cmd 'slide.new={\"title\":\"Probe\"}' --save probe.deckcraft`, then `& $cli info probe.deckcraft` and `& $cli render probe.deckcraft --all out/`. Set `$cli` as under Getting the CLI.
<!-- os:end -->
- **Biggest limit:** no MP4/MOV export, no `.ppt` writer, no `.odp`/macros/password protection; PDF artwork is raster, a PPTX round-trip is lossy, and real-world deck fidelity is unmeasured.
<!-- os:linux -->
- On Linux, read `Cmd` as `Ctrl` in every shortcut in this file.
<!-- os:end -->
<!-- os:windows -->
- On Windows, read `Cmd` as `Ctrl` in every shortcut in this file.
<!-- os:end -->

## Overview

DeckCraft is an open-source (MIT OR Apache-2.0), pure-Rust presentation application targeting Microsoft PowerPoint for Mac parity — and better speed, openness and agent control (README.md; AGENTS.md; `Cargo.toml`). It builds decks with masters, eleven layouts, eight original themes, shapes, text, tables, charts, SmartArt, audio and video; presents them full screen or in a window with transitions and animations; and exchanges PowerPoint `.pptx` (plus 97–2003 `.ppt` on import) and its own `.deckcraft` (README.md §"What works today"; `crates/ppt/src/lib.rs`). It is **alpha**: the parity docs claim **84% feature breadth** (P0 92%, P1 82%, P2 55%) and **~55% ready for real work**, both by the project's own measurement (ROADMAP.md; `docs/target-app-parity.md`; `docs/parity-checklist.md`). The workspace is **15 crates plus three apps** (`apps/deckcraft`, `apps/deckcraft-cli`, `apps/deckcraft-web`) on Rust edition 2024 (`Cargo.toml`); shared layers live in `storytold/craft-libs` on one pin (`c7f3ca30…`) — `craft`, `craft-video`, `craft-metafile`, `craft-drawingml`, `craft-pptx`, `craft-deckcraft-format`, `craft-pdf`, `craft-ui`, `craft-i18n`, `craft-nightly`, `craft-mcp-server` and the framework's keymap/theme/window crates — with the in-tree crates remaining as facades that re-export the library APIs (`Cargo.toml`, `crates/geom/src/lib.rs`, `crates/media/Cargo.toml`). The UI runs on egui 0.37 through the shared `craft-ui` runtime and `craft::platform` (`crates/ui-egui/src/platform.rs`; `crates/ui-egui/src/i18n.rs`). Source: GitHub `storytold/deckcraft`.

Everything user-visible is a **command with an id**, and `Session::execute` is the single dispatch path shared by the ribbon, keyboard, CLI, control channel and MCP (`crates/engine/src/lib.rs`; `crates/engine/src/cmd.rs`). Before calling a command id, control method, MCP tool or export option you have not used in this session, read `references/commands-and-formats.md`: it holds the command, shortcut, control-method, MCP-tool and file-format tables.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Automation surface at a glance; Deck structure and design; Content; Presenting.
- [Capabilities (2)](references/guide-capabilities-02.md): Files; Platforms.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Getting the CLI; Launch; CLI.
- [How to operate (2)](references/guide-operation-02.md): Conventions that prevent most automation bugs; Documents, open/save/export; Drive a running app; Drive a web build from its page; Environment and logs.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions. Topics: Choose the surface; Prepare inputs; Inspect, repair and convert; Verify exports; Do not.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [DeckCraft — commands, shortcuts, control methods, MCP tools and file formats (agent reference)](references/commands-and-formats.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
