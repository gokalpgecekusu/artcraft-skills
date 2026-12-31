---
name: anicraft
description: >-
  AniCraft is an Adobe-Animate-shaped 2D vector animation studio (early alpha) for macOS, Windows, Linux and the web: stage, timeline, layers, keyframes, tweens, symbols,
  bones, a camera layer, sound, text fields, brushes and a 406-command engine scriptable through
  `anicraft-cli` (info, render, gif/apng/webp/export, run, exec, serve, MCP) and a five-tool MCP server.
  Trigger this skill whenever the user mentions AniCraft, asks what it can or cannot do, which formats it opens or
  writes (.anicraft, .fla, .xfl, SVG, PNG, JPEG, WAV, Ogg, MP3; PNG/SVG/GIF/APNG/WebP/Lottie/HTML/video
  export), its shortcuts, scripting, automation or troubleshooting — or describes the job without naming
  the app: "animate this character", "make a bouncing ball", "open this Animate file", "export a sprite
  sheet". Not for non-linear video editing or motion-graphics compositing (FilmCraft, EffectCraft); do
  not infer Animate or SWF behaviour.
---

Matches AniCraft 0.4.0.

[Release 0.4.0 · 7d1f5c7](https://github.com/storytold/anicraft/releases/tag/v0.4.0) — A red slash on a Tools swatch means No colour. Closing the picker returns input to the stage. Watch the status bar for failed background-tab autosaves, which retry automatically. On Publish, check the report for failed formats and omitted artwork even if some outputs succeeded. Check GIF and sprite-sheet timing above 50 fps.

# AniCraft

**Start here.** AniCraft is a 2D vector animation studio for frame-by-frame and tweened animation; it is early alpha.

- Route ladder: headless `anicraft-cli` → stdio `mcp` → JSON-lines `serve` → live-window bridge (`anicraft --control <port>`, `anicraft-cli mcp --bridge <port>`); the GUI has no click API.
<!-- os:macos -->
- Installed version: `"/Applications/AniCraft.app/Contents/MacOS/anicraft-cli" --version` must say `anicraft-cli 0.4.0`; the bundle's `CFBundleShortVersionString` must agree.
<!-- os:end -->
<!-- os:windows -->
- Installed version: `& "$env:LOCALAPPDATA\Programs\ArtCraft\AniCraft\anicraft-cli.exe" --version` must say `anicraft-cli 0.4.0` (all-users install: `C:\Program Files\ArtCraft\AniCraft`). The `ProductVersion` of `anicraft.exe` must agree.
<!-- os:end -->
<!-- os:linux -->
- Installed version: `anicraft-cli --version` must say `anicraft-cli 0.4.0`; a deb or rpm install puts it at `/usr/bin/anicraft-cli`.
<!-- os:end -->
- Biggest limit: no SWF in or out, and ActionScript is a bounded subset — never promise either.
- Read `references/cli.md` before a client config: MCP needs two automation roots, and frame bases differ.

## Overview

AniCraft is an open-source, independent reimplementation of Adobe Animate's 2D vector animation workflow, written in **pure Rust** with an egui/eframe shell — no Electron, Tauri or webview (`README.md`, `Cargo.toml`). A document is plain data and the picture at a frame is a pure function, `evaluate(doc, frame)`; the CPU renderer is the reference oracle, and the stage can draw with wgpu (`crates/doc/src/eval.rs`, `crates/render/`, `crates/gpu/`). It runs natively on macOS, Windows, Linux and FreeBSD and builds for the browser as WebAssembly (`scripts/build-web.sh`, `docs/web.md`). The repo is `storytold/anicraft`, **MIT OR Apache-2.0**, in 16 crates with a strict downward-only layer stack and no `unsafe` (`Cargo.toml` `unsafe_code = "forbid"`; `src/architecture_tests.rs`). It is **early alpha**: capable authoring, interchange, headless automation and an MCP server exist, but it is not production animation software (`src/app.rs` `RELEASE_STAGE`; `README.md` status note). This skill documents AniCraft only — do not infer Adobe Animate menus, SWF export or the full ActionScript API from it.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities](references/guide-capabilities.md): Command engine and automation surface; Stage, drawing and timeline; Files and interchange; Platform notes.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Getting the CLI (the launcher installs the app, not the CLI).
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions. Topics: Legitimate work around AniCraft; What not to attempt; A safe agent loop.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [AniCraft CLI and MCP — operator reference](references/cli.md)
- [AniCraft command registry, shortcuts and recipes](references/commands.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
