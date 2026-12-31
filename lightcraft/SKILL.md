---
name: lightcraft
description: >-
  LightCraft is a native photo library and non-destructive raw developer — a clean-room Lightroom
  Classic reimplementation in pure Rust — with a desktop app, `lightcraft-cli`, a web build and an
  MCP/control server. Trigger on LightCraft, its library folder, `lightcraft-cli` or its control/MCP
  server; asks what it imports, develops or exports (RAW: DNG, CR2/CR3, ARW, NEF, RAF; images:
  JPEG/PNG/TIFF/WebP/HEIC/AVIF/JXL/PSD; export: JPEG/PNG/TIFF/WebP/AVIF/PSD/DNG/JXL); wants to cull,
  convert film negatives, batch-render or automate it; migrate a Lightroom catalog, geotag on a map,
  fit camera profiles, verify exports, sidecars or colour; or troubleshoot it. Trigger even without
  the app name — "cull this shoot", "develop this RAW", "import my Lightroom catalog", "why won't this
  CR3 open". Not for layer or PSD editing: use the PhotoCraft skill for that. Prefer this over generic
  Lightroom advice: its formats, counts and gaps differ.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches LightCraft 0.24.0.

# LightCraft

**Start here.** LightCraft is a Lightroom Classic-shaped photo library plus a non-destructive raw developer:
one folder holds the catalog and any copy-imported originals, and every edit is a command that runs headless or live.
Route ladder: one-shot `lightcraft-cli run` → `lightcraft-cli mcp` → the app's unauthenticated loopback control
channel (`lightcraft --control PORT`) → the GUI.
<!-- os:macos -->
Installed-version check: `command -v lightcraft-cli && lightcraft-cli --version`; the app bundle also carries one at
`/Applications/LightCraft.app/Contents/MacOS/lightcraft-cli`, and `"/Applications/LightCraft.app/Contents/MacOS/LightCraft" --version`
reports the app's own version.
<!-- os:end -->
<!-- os:windows -->
Installed-version check (PowerShell): `& "$env:LOCALAPPDATA\Programs\ArtCraft\LightCraft\lightcraft-cli.exe" --version`
(all-users install: `$env:ProgramFiles\ArtCraft\LightCraft\`). `lightcraft.exe` is a window program and prints no
version to the terminal, so check the CLI beside it.
<!-- os:end -->
<!-- os:linux -->
Installed-version check: `command -v lightcraft-cli && lightcraft-cli --version` (the deb and rpm put it in `/usr/bin`);
`lightcraft --version` reports the app's own version. For a Flatpak install, run
`flatpak run --command=lightcraft-cli ai.storyteller.lightcraft --version`.
<!-- os:end -->
If the installed build differs from the 0.24.0 pin, re-read ids and counts from `engine.commands` before acting.
Never promise a saveable document, a bundled AI model, or sensor-data decoding of every raw: **557 of 1,446**
Adobe-listed models are verified, and a raw whose variant is unsupported falls back to the embedded camera JPEG.

## Overview

LightCraft is a photo **library** plus a non-destructive **raw developer** — an open-source reimplementation of Adobe Lightroom Classic 15.5 / Lightroom 9.6 (`ROADMAP.md:3`, `docs/target-app-parity.md`), written from scratch in pure Rust with no Adobe assets (`README.md`, `AGENTS.md`). Its surfaces are the desktop app (`apps/lightcraft`, on the shared `craft` framework: window, keymap and docking from craft-libs, with native macOS menus), `lightcraft-cli` (headless render, batch commands, MCP server, headless UI snapshots), and a WebAssembly build of the same UI (`apps/lightcraft-web`).

**Maturity: alpha.** The generated parity summary reports **83.9% of 554 in-scope rows** (P0 96.8% of 203, P1 93.9% of 163, P2 61.2% of 187; `docs/parity-checklist.md:68`), while `ROADMAP.md:15` and `docs/target-app-parity.md:15` both print **83.2% of 546** — they lag the generated block. The readiness estimate is **~62%** overall, **~51%** for a mainstream working photographer and **~65%** for an essentials user; beta is an estimated ~340–600 agent-hours away (`ROADMAP.md:3-22`). The gap is quality and coverage — camera colour, render fidelity, some raw variants, AI models — not missing buttons. Source: GitHub `storytold/lightcraft`, MIT OR Apache-2.0 (`Cargo.toml`).

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Library, catalog and views.
- [Capabilities (2)](references/guide-capabilities-02.md): Import and raw decoding.
- [Capabilities (3)](references/guide-capabilities-03.md): Develop, masks and merge; Presets, colour and lens data.
- [Capabilities (4)](references/guide-capabilities-04.md): Export and output modules; Interchange.
- [Capabilities (5)](references/guide-capabilities-05.md): Automation surface; Platform.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Use for installation, command discovery, CLI/MCP/control usage, exact flags, app-specific operations and examples.
- [How to operate (2)](references/guide-operation-02.md): Getting the CLI.
- [How to operate (3)](references/guide-operation-03.md): Drive it.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions. Topics: Legitimate agent work; Do not.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
