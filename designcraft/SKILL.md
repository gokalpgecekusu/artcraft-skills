---
name: designcraft
description: >-
  DesignCraft is the ArtCraft team's clean-room, open-source InDesign-class page-layout app (pure
  Rust; `.designcraft`; IDML/INDD/INDT import, Save as IDML; PDF/X-4, PDF/X-1a, PDF/A-2b; EPUB 3 with
  Split Document; editable PPTX, HTML, PNG, JPEG; preflight; headless CLI, MCP server, JSON control
  channel). Trigger this skill whenever the user mentions DesignCraft — or a `.designcraft`/`.idml`
  file — asks what it can or cannot do, which formats it opens or writes, its shortcuts, how to
  automate or script it, or how to verify, repair or troubleshoot its output. Also trigger when the
  job is described without naming the app — "lay out a magazine", "thread this story across three
  columns", "export a PDF/X-4", "save this as IDML", "batch-export every page to PNG", "why did my
  white object vanish on press". Do not infer its capabilities from InDesign — read this first. Not
  for interface/UI design or prototyping — that is FigCraft's job.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches DesignCraft 0.23.0.

# DesignCraft

**Start here**
- DesignCraft is an InDesign-class page-layout app for long documents — spreads, parent pages, threaded stories, preflight, print, PDF and EPUB — but it is pre-alpha: treat every export as unverified until you reopen it or look at the render.
- Route ladder: `designcraft-cli run --cmd` / `script` (headless) → `designcraft-cli mcp` (stdio MCP) → `designcraft --control PORT` (loopback, unauthenticated) → GUI.
<!-- os:macos -->
- Version check before anything else: `"/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" --version` must print `designcraft-cli 0.23.0`; a different installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this file.
<!-- os:end -->
<!-- os:linux -->
- Version check before anything else: `designcraft-cli --version` (Linux; the `.deb` and `.rpm` put it in `/usr/bin`) must print `designcraft-cli 0.23.0`; a different installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this file.
<!-- os:end -->
<!-- os:windows -->
- Version check before anything else: `& "$env:LOCALAPPDATA\Programs\ArtCraft\DesignCraft\designcraft-cli.exe" --version` (Windows PowerShell; an all-users install is under `$env:ProgramFiles\ArtCraft\DesignCraft`) must print `designcraft-cli 0.23.0`; a different installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this file.
<!-- os:end -->
- Biggest limits: an IDML save is refused when editorial notes or endnotes would be lost (run `file.idmlLosses`, pass `allowLoss` only when accepted), and an own-file save is refused with `onDiskChanged` when another writer changed the file under you; INDD/INDT files and IDML round-trips are unproven on real files. Plain `designcraft-cli mcp` now refuses to start without **both** `--automation-read-root` and `--automation-write-root` (or `--connect PORT` for an agent window).
- Use the targeted surface links below for exact CLI flags, MCP tools, control methods, geometry, layer options, table targeting, shortcut import, EPUB or save-as-IDML. The [surface index](references/agent-surfaces.md) maps legacy section numbers.
- Never guess a command's parameters: `designcraft-cli commands [FILTER]` lists ids and `designcraft-cli describe ID` returns the exact params.

## Overview

DesignCraft is a page-layout and publishing application written from scratch in Rust: "an open-source, modern desktop publishing and page layout studio" (`README.md`). It aims at full Adobe InDesign 2026 parity — "faster, open (documented JSON format + IDML), scriptable by agents (MCP), and available on the web" (`ROADMAP.md`) — as a ground-up reimplementation (`AGENTS.md`). It runs natively on macOS, Windows and Linux, and in a browser as WebAssembly (`README.md` §Web, `apps/designcraft-web`). The UI runs on egui 0.37 with craft-ui's shared docking. Maturity is **pre-alpha**: the alpha gate is still blocked by fixes to Smart Text Reflow on the Primary Text Frame (#165), ~5–7 h away (`ROADMAP.md:10`, `docs/gaps.md` §0); the maintainers estimate ~80% feature breadth and ~47% "ready for real work" (`docs/target-app-parity.md` §Headline). Source: GitHub `storytold/designcraft`, MIT OR Apache-2.0 (`Cargo.toml`), a layered Cargo workspace enforced by `cargo xtask layers`; shared craft-libs crates provide printing, ICC colour management, atomic writes, PDF writing (overprint/knockout/CMYK blending and spot gradients, plus the craft-prepress flattener for PDF/X-1a) and the native document format (`Cargo.toml`).

The one idea that governs everything: **every user-visible action is a command** with a stable id and JSON parameters (`crates/engine/src/cmd.rs` `command_specs`), and the UI, CLI, control channel and MCP all go through `Session::execute` (`crates/engine/src/lib.rs`). Prefer commands over GUI poking.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Layout, guides and the document model; Placed PDFs and placed-graphic layer options.
- [Capabilities (2)](references/guide-capabilities-02.md): Text engine; Preflight and links; Import / open.
- [Capabilities (3)](references/guide-capabilities-03.md): Native format and Save; Export.
- [Capabilities (4)](references/guide-capabilities-04.md): Automation surfaces; Platforms.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Getting the CLI; CLI reference (exact, from apps/designcraft-cli/src/main.rs).
- [How to operate (2)](references/guide-operation-02.md): Document and window model; Worked recipes; Open / save / export flows.
- [How to operate (3)](references/guide-operation-03.md): End-to-end examples.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions. Topics: Legitimate and productive; Do not attempt.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [CLI and script syntax](references/surface-cli-and-scripts.md)
- [MCP tools](references/surface-mcp.md)
- [Live control channel](references/surface-control.md)
- [Geometry, offsets, pages and guides](references/surface-geometry.md)
- [Placed PDFs, graphic layers and IDML loss guard](references/surface-graphics-idml.md)
- [EPUB, type, alignment and export/print](references/surface-export-type.md)
- [Shortcuts and sample command recipes](references/surface-shortcuts-examples.md)
- [Discovery, pitfalls and newer surfaces](references/surface-discovery-pitfalls.md)
- [Original numbered surface index](references/agent-surfaces.md)

### Common task paths

- Capability question: consult just the relevant capability section and search the limitations for the feature; no CLI or workflow reference unless you actually need it.
- PDF/X or print deliverable: start with [export capabilities](references/guide-capabilities-03.md) and the print/preflight checks in [verification](references/guide-verification.md); open [export and print commands](references/surface-export-type.md) only for exact command syntax.
- IDML handoff: start with [placed graphics and Save as IDML](references/surface-graphics-idml.md), run the loss guard, and follow [verification](references/guide-verification.md) before sending the output.
- MCP setup: [MCP tools](references/surface-mcp.md). A live GUI connection instead needs [control](references/surface-control.md).

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
