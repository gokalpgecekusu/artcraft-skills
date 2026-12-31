---
name: photocraft
description: >-
  PhotoCraft is the ArtCraft pure-Rust reimplementation of Adobe Photoshop — layers, masks, adjustment
  layers, layer styles, live type, vectors, smart objects, PSD read/write and PDF-page import, with
  every action exposed as one engine command shared by the UI, headless CLI, JSON control channel and
  26-tool MCP server. Trigger when the user mentions PhotoCraft, asks what it can or cannot do, which
  formats it reads or writes, its shortcuts, how to script, automate or batch it, how to verify or
  repair a .pcraft, PSD, XCF, PDF or .ora it produced — and when they never name the app but describe
  the job, e.g. "edit this photo", "open this PSD", "turn these PDF pages into layered artboards",
  "make a transparent PNG". Not for culling, cataloguing or non-destructive raw development — that is
  LightCraft. Early alpha: never promise Photoshop-grade PSD fidelity, generative AI or a stable UI;
  prefer headless CLI/MCP over driving the GUI blind.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches PhotoCraft 0.25.0.

[Release 0.25.0 · ce1b4ec](https://github.com/storytold/photocraft/releases/tag/v0.25.0) — For PSD handoff, reopen the export and inspect editable effects and DNG keywords. Check the layer choice for TIFF and compact settings for PNG. Export preferences persist after a successful export. RAW Defaults now includes resolution units. Delete immediately after Add Anchor Point removes the new point without deleting the layer.

# PhotoCraft

**Start here.** PhotoCraft is a layered pixel editor — Photoshop-shaped layers, masks, adjustment
layers, live type, vectors and smart objects, with real PSD read/write and PDF pages imported as
raster artboards.

- Route ladder: headless `photocraft-cli convert|info|run|batch|commands` (no GUI, no token) → `photocraft-cli mcp --headless` with both automation roots → `photocraft-cli mcp` on the person's open window → `--control <port>` for UI state, dialogs or pointer work → GUI last.
- Installed version: `--version` must start with `photocraft-cli 0.25.0` followed by build metadata; on any other build the installed app wins — re-check counts and ids before acting.
  <!-- os:macos -->
  - macOS: `"/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli" --version`
  <!-- os:end -->
  <!-- os:windows -->
  - Windows (PowerShell): `& "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe" --version`
  <!-- os:end -->
  <!-- os:linux -->
  - Linux: `photocraft-cli --version` (the deb and rpm put it in `/usr/bin`); Flatpak: `flatpak run --command=photocraft-cli ai.storyteller.photocraft --version`
  <!-- os:end -->
- First look at a file: `photocraft-cli info <file>` prints the document as JSON (size, mode, depth, layer tree, `warnings`); read `warnings` before trusting an export.
- Biggest limit: PSD fidelity (G1) — a re-saved PSD is never byte-identical and Photoshop may refuse it, and PDF import is raster-first. Never promise either as fidelity.

## Overview

PhotoCraft is "Image editing; an open-source, clean-room reimplementation of Adobe Photoshop, rebuilt in pure Rust" (`README.md`), MIT/Apache-2.0 dual licence, `storytold/photocraft`. The native app is egui/eframe on wgpu plus the shared `craft-ui` docking, with a CPU compositor kept as the reference oracle; the same engine and UI compile to WebAssembly (`apps/photocraft-web`). Every menu item, tool and dialog is one engine command, so the UI, `photocraft-cli`, the loopback JSON control channel, the in-app agent link and the MCP server run the same code (`crates/engine-core/src/cmd.rs`). Maturity is **early alpha**; `docs/gaps.md` is the ranked shortfall list against Photoshop 2026, and its header lags the code in several places (PDF read, tool count, dead preferences) — `docs/scorecard.md` is generated and wins. All 672 Photoshop menu items are *wired* to a command (`docs/parity-checklist.md:5`); wiring is dispatch, not behaviour.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Editing core; Files.
- [Capabilities (2)](references/guide-capabilities-02.md): Automation surfaces; Platform.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [Getting the CLI and platform launch/setup](references/guide-operation-01.md): installation, command discovery, CLI/MCP/control usage, exact flags, app-specific operations and examples.
- [How to operate (2)](references/guide-operation-02.md): Headless CLI; Document and window model; Open / save / export flow; State on disk.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
