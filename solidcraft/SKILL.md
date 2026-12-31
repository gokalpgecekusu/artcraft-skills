---
name: solidcraft
description: >-
  SolidCraft is a parametric 3D CAD app (Tangency Labs): sketch, constrain, a feature timeline
  (extrude, revolve, loft, fillet, shell, sheet metal, surfaces, drawings, Forms), assemblies,
  welds, signed designs, WASM plugins, part generators, gears, cable routes, engineering checks,
  STEP/IGES/3MF/STL/OBJ/GLB/USD/URDF/DXF/OSD and KiCad PCB import, PMI annotations and review
  markups. Desktop, browser, CLI and MCP share one 1,268-command registry; MCP lists 11 core
  tools (42 with --all-tools), has Conjure mode and TypeScript `run_script`; a loopback token
  control channel drives the app. Trigger on any mention of SolidCraft, `.sc`/`.scprt`/`.scasm`/`.scdwg`,
  `solidcraft-cli`, "SolidCraft MCP" or port 27878, any question about what it can model or
  open/export, or a request to build a part, export a snapshot, sign a design, script a build,
  import a KiCad board, or troubleshoot it, named or not. Not for 2D drafting — CADCraft owns
  DXF/DWG work.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches SolidCraft 0.79.0.

[Release 0.79.0 · 5aa5a23](https://github.com/tangency-labs/solidcraft/releases/tag/v0.79.0) — MCP file access now defaults to the permissions of the user running SolidCraft. Start with `solidcraft-cli mcp --allow-path DIR` to restrict access. For installed assistants, choose **Ask first** to review file operations. Save before starting another design. For older models, check sketch placement on reopen. Section Analysis measures between cut edges and corners, Rib and Web support independent ends, and Zebra Analysis offers Isophotes.

# SolidCraft

Start here: SolidCraft builds parametric 3D parts and assemblies on a feature timeline; it is not a 2D drafting app.
Route: `solidcraft-cli` → MCP (`solidcraft-cli mcp --headless`, 11 core tools incl. `run_script`, 42 with `--all-tools`) → loopback control channel (115 documented method/command ids, off on a new install) → GUI.
<!-- os:macos -->
CLI inside the app bundle: `/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli`.
<!-- os:end -->
<!-- os:windows -->
CLI from the MSI: `C:\Program Files\SolidCraft\solidcraft-cli.exe`.
<!-- os:end -->
<!-- os:linux -->
CLI from the deb package: `/usr/bin/solidcraft-cli`.
<!-- os:end -->
Version: `solidcraft-cli --version` must print `solidcraft-cli 0.79.0`; if it differs, the installed build wins — re-run `solidcraft-cli commands` and re-check ids and counts before acting.
Before a non-trivial model, read `solidcraft-cli skill` (or MCP `skill_reference`; the modelling guide's `code-mode.md` teaches `run_script`); commands are ids, never dialogs.
Biggest limit: 42 `drawing.*` ids are planned, 28 with no implementation — a parts list goes through `drawing.table.add {kind: "parts_list"}`, not `drawing.parts_list`.
Also: the kernel is solidcore only (no CAM, no SolidWorks/CATIA/NX/Inventor/SAT files; Creo import is experimental), and the control channel is off until the user enables it.
Before you save a design made by an earlier release, keep a copy. Some tools give a wrong part without a warning, so measure after them (see Known limitations).

## Overview

SolidCraft is an open-source parametric 3D CAD application in pure Rust by Tangency Labs (MIT OR Apache-2.0). Sketch, constrain and build solids on an editable feature timeline; change a dimension and the model rebuilds. It is **independent and clean-room**: behaviour is designed from public documentation and general CAD conventions, reference tests use analytic values and FreeCAD as an external oracle, and it is not affiliated with any CAD vendor (`README.md` Disclaimer; `NOTICE`). **Status: early but usable for simple parts**: the generated `docs/oracle.md` reports **90/90** cases passing, while `docs/capabilities.md` says "75 of 76". `tests/oracle/` holds 91 case directories; the report leaves out `96-frame-tower`. The B-rep kernel is `solidcore`, a safe-Rust port of NVIDIA's SMLib (`solidcore/README.md`, `crates/smlib/src/lib.rs`); a `kernel-api` seam sits between the app and the kernel, but every shipped build compiles solidcore only. One command registry serves the desktop app (egui), the browser app, the CLI, the control channel, the MCP server and plugins.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): The command registry is the API (start here); Automation surfaces.
- [Part generators, sketches, constraints, solid and surface features](references/guide-capabilities-02-sketches.md).
- [Engineering checks, cable routes, assemblies and joints](references/guide-capabilities-02-analysis.md).
- [Model-based definition, PMI and technical drawings](references/guide-capabilities-02-drawings.md).
- [Linked part files, weldments, forms and built-in skills](references/guide-capabilities-02-linked-parts.md).
- [Capabilities (3)](references/guide-capabilities-03.md): Files: open and save; Platform and packaging.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Use for installation, command discovery, CLI/MCP/control usage, exact flags, app-specific operations and examples.
- [How to operate (2)](references/guide-operation-02.md): Getting the CLI (the launcher installs the app, not the CLI).
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
