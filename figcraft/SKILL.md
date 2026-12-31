---
name: figcraft
description: >-
  FigCraft is an open-source offline interface-design, prototyping and whiteboard app
  (a clean-room Figma Design reimplementation): frames, auto layout, components, styles, variables,
  vector networks, keyframe motion, video fills, boards, a design audit, plus a built-in AI agent
  and MCP/control surfaces. Trigger it when the user mentions FigCraft or a `.figcraft` file, asks
  what it can or cannot do, which formats it opens or writes, how to script, automate, batch or
  drive it headlessly (figcraft-cli, MCP, the control/agents channel), wants assets prepared, output
  verified, a build compared with its frame, or a design audited for AI-slop tells — and when the
  job is unnamed: "make a mockup", "design a screen", "build a design system", "export frames to
  PNG/PDF/SVG/HTML", "open this .fig/.xd file", "audit this design". Not for page layout, print or
  PDF/X (that is DesignCraft), and not Figma — it runs no Figma plugins.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches FigCraft 0.21.0.

# FigCraft

**Start here.** Offline, Figma-shaped UI/UX design, prototyping and whiteboard app; documents are
`.figcraft` zips. Alpha: verify every artefact (see Verification protocol).
- **Route:** headless `figcraft-cli` (`info`, `diff`, `export`, `convert`, `render`, `run`) → MCP
  (`figcraft-cli mcp`, 27 tools) → `--control`/agents channel on an open window → GUI.
<!-- os:macos -->
- **Version check:** `"/Applications/FigCraft.app/Contents/MacOS/figcraft-cli" --version` prints
  `figcraft-cli 0.21.0`; on a mismatch the installed build wins — re-read ids and counts below.
<!-- os:end -->
<!-- os:linux -->
- **Version check:** `figcraft-cli --version` (Linux; the `.deb` and `.rpm` put it in `/usr/bin`)
  prints `figcraft-cli 0.21.0`; on a mismatch the installed build wins: re-read ids and counts below.
  With the AppImage, run `FigCraft.AppImage cli --version`.
<!-- os:end -->
<!-- os:windows -->
- **Version check:** `& "$env:LOCALAPPDATA\Programs\ArtCraft\FigCraft\figcraft-cli.exe" --version`
  (Windows PowerShell; for an all-users install the folder is `$env:ProgramFiles\ArtCraft\FigCraft`)
  prints `figcraft-cli 0.21.0`; on a mismatch the installed build wins: re-read ids and counts below.
<!-- os:end -->
- **Never promise:** real-Figma fidelity (`.fig`/`.jam` best-effort, unproven on real documents),
  Figma plugins, or generative image/video media (`vector.generate` draws a model-written icon, not
  media).
Read `references/automation-surfaces.md` for the method/tool tables, confinement and recipes.

## Overview

FigCraft is a native, offline interface-design and prototyping app written entirely in Rust
(egui/eframe UI, tiny-skia CPU renderer, no Electron), built from public documentation
and observed behaviour against Figma Design (`README.md`, `docs/target-app-parity.md`). It is
**alpha**: the README status line estimates **~49%** of the way to replacing proprietary tools for
real work, while the measured table still says **~53% ready**, **~85% feature breadth** and
**~94% core-editor breadth** (`docs/target-app-parity.md`
› Headline). It runs on macOS, Windows, Linux, FreeBSD and in the browser via WebAssembly; source is
GitHub `storytold/figcraft`, MIT OR Apache-2.0. Every user-visible action is a command in one
registry — **809 registered specs** (573 in `crates/engine/src/cmd/`) — covering the catalogued menu
tree (`crates/engine/src/cmd.rs` `spec!`, `crates/engine/src/catalog.rs`) and dispatched identically
by the UI, CLI, control channel, agents channel, MCP server, in-app agent and plugins.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Model and editing; Formats it opens; Formats it writes.
- [Capabilities (2)](references/guide-capabilities-02.md): Automation surfaces; Platform and runtime facts.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Getting the CLI.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [FigCraft automation surfaces — operational detail](references/automation-surfaces.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
