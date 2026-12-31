---
name: cadcraft
description: >-
  CADCraft is an open-source AutoCAD-style 2D CAD app (Rust/egui) for macOS, Windows, Linux,
  FreeBSD and the browser: DXF/DWG read and write, clipped xrefs and blocks, raster attachments,
  SHX shape fonts, editable MTEXT, PDF import, and agent control over MCP, a JSON control channel,
  a web page API and a headless CLI. Trigger this skill whenever the user mentions CADCraft (or
  "the CAD app"), asks what it can do, which formats it opens or writes, its shortcuts, wants to
  draw, edit, dimension, hatch, block, xref, clip, attach an image, make a 2D UCS, import a PDF,
  plot or export a drawing, convert/inspect/round-trip a DXF or DWG, script or automate drafting
  (AutoLISP, .scr, .pgp, MCP, control channel, cadcraft-cli), or troubleshoot it — and when they
  describe the job without naming the app ("draw a floor plan", "edit this DXF", "convert this DWG
  to PDF/PNG"). Not for parametric 3D solid modelling or STEP assemblies (SolidCraft).
---

Matches CADCraft 0.22.1.

# CADCraft

**Start here.** CADCraft is a pre-alpha 2D AutoCAD-style drafting app. DXF is the dependable
format; DWG reads and writes through a bundled bridge, but a save can drop unmodelled content, and
there is no 3D. Route ladder: headless `cadcraft-cli` → `cadcraft-cli mcp` → the app's
`--control PORT` channel or the launcher's agent link → the GUI, for a human. On another version
than 0.22.1 the installed app wins, so re-check command ids and tool/method counts before trusting
them. Never promise AutoCAD-clean output, 3D, PDF underlays or a lossless DWG round trip.

<!-- os:macos -->
The app bundle ships the CLI at `/Applications/CADCraft.app/Contents/MacOS/cadcraft-cli`.
Installed-version check: `"/Applications/CADCraft.app/Contents/MacOS/CADCraft" --version` must start
with `cadcraft 0.22.1` (the build appends its commit hash), and the bundled `cadcraft-cli --version`
must report `cadcraft-cli 0.22.1`.
<!-- os:end -->
<!-- os:windows -->
The Windows installer puts the CLI at `%LOCALAPPDATA%\Programs\ArtCraft\CADCraft\cadcraft-cli.exe`
(all-users install: `C:\Program Files\ArtCraft\CADCraft`). Installed-version check:
`& "$env:LOCALAPPDATA\Programs\ArtCraft\CADCraft\cadcraft-cli.exe" --version` must report
`cadcraft-cli 0.22.1` (the build appends its commit hash).
<!-- os:end -->
<!-- os:linux -->
A deb or rpm install puts the CLI at `/usr/bin/cadcraft-cli`. Installed-version check:
`cadcraft-cli --version` must report `cadcraft-cli 0.22.1` (the build appends its commit hash).
<!-- os:end -->

## Overview

CADCraft is an open-source (MIT OR Apache-2.0) 2D CAD and drafting application written in Rust (egui/eframe 0.37, wgpu) for macOS, Windows, Linux, FreeBSD and the web (WebAssembly). It is an independent reimplementation of Autodesk AutoCAD targeting AutoCAD 2027, 2D drafting first (`docs/target-app-parity.md`). Stage: **pre-alpha** — `ROADMAP.md` says five of the six alpha-gate rows fail (startup on older graphics hardware, large/foreign DWGs, layout units, lost clicks, hidden menus/panels); dynamic-block authoring and exact ellipse/spline geometry are on the beta list. The roadmap is direction, not a per-release status, so do not quote its row text as current.

The differentiator: every user-visible action is a command. The engine registry holds **495 commands** — 477 unique literal `CommandSpec::new("<id>")` ids plus the 18 ids the `gc!`/`dc!` constraint macros expand to, with no duplicate ids (479 `CommandSpec::new(` sites: 477 literal + 2 macro bodies). The desktop app's catalog adds **62** UI-only entries (`crates/ui-egui/src/menus.rs`), so the app-level catalog is 557. Re-derive before quoting: `cadcraft-cli commands | jq length`.

The repo's generated checklist (`docs/parity-checklist.md`) says **493 registered commands** and menu breadth 306/491 — two commands behind the registry. Trust `cadcraft-cli commands`, not the checklist.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Drawing, editing and precision; Files and formats (exact, from code).
- [Capabilities (2)](references/guide-capabilities-02.md): Automation surfaces (all over the same command registry); Platform notes.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Getting the CLI (ships with the app; not on PATH by default).
- [How to operate (2)](references/guide-operation-02.md): Headless CLI (what an agent will use most).; Browser page API (web build)..
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
