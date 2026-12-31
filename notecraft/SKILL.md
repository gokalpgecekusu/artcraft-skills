---
name: notecraft
description: >-
  NoteCraft is a clean-room reimplementation of Microsoft OneNote in pure Rust, with local-first
  notebooks stored as folders. Trigger this skill whenever NoteCraft is mentioned; asks
  what it can or cannot do, which formats it reads or writes, its shortcuts, folder or page format,
  themes or languages; wants to automate, script, batch-import, verify or repair notebooks and
  pages; or needs its CLI, loopback control channel or MCP server. Notebooks hold section groups,
  sections and pages (HTML or CommonMark+GFM), free-form canvas boxes, 12 tags, TeX equations,
  Mermaid diagrams, ink, RTL text and attachments; imports .one/.onetoc2/.onepkg, Joplin and
  Obsidian vaults;
  exports original-format folders and prints raster PDFs. Also trigger for unnamed jobs: "take
  notes", "open or convert a OneNote notebook", "write a notebook page". Not for .docx or
  Word-style documents — that is wordcraft. Alpha, unstable format. Do not assume OneNote parity.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches NoteCraft 0.0.46 (skill authored from its public source).

[Release 0.0.46 · d7eb160](https://github.com/AlienTechSoftware/notecraft/releases/tag/v0.0.46) — Use the Calendar template category for monthly and yearly planners. Choose a layout and colours, then place calendars side by side or add a ruled notes box. Apply paper and colour to an individual block to preserve the page background. Adding a file while editing a table cell keeps it in that cell, and a click follows a cell link.

# NoteCraft

**Start here.** NoteCraft is alpha and OneNote-shaped: one HTML or CommonMark+GFM file per page
plus `assets/`, in a plain folder tree with no database. Route: `notecraft-cli` (headless) →
`notecraft-cli mcp` (stdio, 10 tools headless; 13 defined) → loopback control channel (30 methods) → GUI.

<!-- os:macos linux -->
```sh
command -v notecraft-cli && notecraft-cli --version             # must answer: notecraft-cli 0.0.46
```
<!-- os:end -->
<!-- os:windows -->
```powershell
& "$env:ProgramFiles\NoteCraft\notecraft-cli.exe" --version     # must answer: notecraft-cli 0.0.46
```
<!-- os:end -->

A missing CLI means install the release asset or the app, which carries it. Another version
wins over the pin — re-read `notecraft-cli commands` and the MCP `tools/list`. Biggest limit: folder
format 0 and no `.one` writer — never promise OneNote parity, OneNote export or a stable disk format.

## Overview

NoteCraft is an open-source, clean-room note-taking and organization app with a OneNote-shaped
notebook model, written in pure Rust with an egui/eframe window (`README.md`, `Cargo.toml`). A
notebook, section group, section and page are all **plain folders** on disk: pages are one HTML
or CommonMark+GFM file plus an `assets/` folder, with no database, account or NoteCraft server
(`docs/folder-format.md`). It is a **community** app in the ArtCraft launcher catalog (publisher
AlienTech), repo `AlienTechSoftware/notecraft`, dual-licensed MIT OR Apache-2.0 and **alpha**;
folder format 0 can still change (`Cargo.toml`; `docs/folder-format.md` §1). The same engine is
driven by the window, by `notecraft-cli`, by a loopback JSON-lines control channel and by an MCP
server, so automation never needs the GUI (`crates/engine/src/commands.rs`, `apps/notecraft-cli/src/main.rs`,
`crates/mcp/`, `crates/ui-egui/src/control.rs`). Do not infer OneNote menus or `.one` writing
from it.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Automation surface (the highest-value part); Notebook structure and storage.
- [Capabilities (2)](references/guide-capabilities-02.md): Writing and page content; Import, export, print; Platform, languages, themes.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Command line; Control channel (drive a running window)..
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [NoteCraft automation surface — CLI, MCP and control channel](references/automation-surface.md)
- [NoteCraft engine commands — 74 ids in 22 namespaces](references/commands.md)
- [NoteCraft folder and page format — what an agent may write](references/folder-format.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
