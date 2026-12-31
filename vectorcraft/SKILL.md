---
name: vectorcraft
description: >-
  VectorCraft is a free, open-source, pure-Rust vector app — a clean-room reimplementation of Adobe
  Illustrator for macOS, Windows, Linux, FreeBSD and the web (WASM) — with 1,155 commands, MCP
  (34 tools), an authenticated control channel (35 methods), browser JS API (11 calls), a headless
  CLI (8 subcommands, shipped with the app) and JS scripting (ES modules, ScriptUI, XMP). Use whenever
  the user mentions VectorCraft (or "the vector app", a `.vectorcraft` file), asks about formats it
  opens/saves/exports (DWG/DXF, CGM, SVG, PDF, `.ai`, EPS, CDR/CMX, PSD, HEIC, JPEG XL, cutter
  languages); wants to create, edit, automate, script, batch-convert, cut, build fonts or export art; needs
  assets prepared (SVG/PDF/EPS/DXF/DWG/PSD/rasters/fonts); wants output verified/repaired; or
  troubleshoots it — even unnamed, for Illustrator-style vector work ("draw a logo", "make an SVG",
  "edit this .ai"). Not for CAD drafting/engineering drawings (CADCraft).
---

Matches VectorCraft 0.27.0.

# VectorCraft

**Start here.** Act from this block; the rest is detail.
- **What it is:** an Illustrator-shaped vector studio for desktop and the web — drawing, paint, type, 3D effects, Image Trace, DWG/DXF/CGM interchange, font building and cutting-file output.
- **Route ladder:** headless `vectorcraft-cli` (`run`, `convert`, `info`) → `vectorcraft-cli mcp` (34 tools, stdio; plain `mcp` drives the open window) → `vectorcraft --control PORT` (loopback, token-authenticated, 35 methods) → GUI. Prefer the first three for anything scripted.
- **Installed version:** `--version` must print `vectorcraft-cli 0.27.0`. If it prints another version, the installed build wins — re-read ids and counts with `vectorcraft-cli commands` before acting.
  <!-- os:macos -->
  - macOS: `/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli --version`
  <!-- os:end -->
  <!-- os:windows -->
  - Windows (PowerShell): `& "$env:LOCALAPPDATA\Programs\ArtCraft\VectorCraft\vectorcraft-cli.exe" --version`
  <!-- os:end -->
  <!-- os:linux -->
  - Linux: `vectorcraft-cli --version` (the deb and rpm put it in `/usr/bin`); Flatpak: `flatpak run --command=vectorcraft-cli ai.storyteller.vectorcraft --version`
  <!-- os:end -->
- **Biggest limit:** alpha software, not a drop-in Illustrator: `.ai`/EPS exchange and the script DOM are partial, 3D import does not exist, and automation cannot send cut jobs to a cutter (only the Cut dialog's person-started Send can). Verify every artefact (see Verification protocol).

## Overview

VectorCraft is an open-source reimplementation of the Adobe Illustrator workflow, written from scratch in pure Rust (`README.md`). It runs natively on macOS, Windows, Linux and FreeBSD and in the browser via WebAssembly (`apps/vectorcraft-web/`). Maturity: **alpha** — the project self-assesses ~96% feature breadth, ~79% depth and ~67% ready for real work for a full Illustrator user (~65% mainstream, ~77% essentials); treat those percentages as self-assessments and the code as authoritative (`ROADMAP.md` numbers lag the code). Source: GitHub `storytold/vectorcraft`. Most user-visible actions are commands reachable over MCP, JSON control, browser API, CLI and scripts with a growing Illustrator-style DOM (`AGENTS.md`; `docs/mcp.md`); exceptions are person-only buttons (Cut dialog Send, cutter-panel read/write). The UI is egui with craft-ui docking; Concept to Vector, Swatch Strip, Repeater, Create Font and Cutting live there.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Automation surface at a glance; Documents and UI; Drawing, paths and paint; Type.
- [Capabilities (2)](references/guide-capabilities-02.md): Fonts; Effects and 3D; Concept to Vector (offline); Files; Cutting and print-and-cut.
- [Capabilities (3)](references/guide-capabilities-03.md): Scripting, automation and extensions; Platform.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Getting the CLI.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
