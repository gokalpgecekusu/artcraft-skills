---
name: effectcraft
description: >-
  EffectCraft is an open-source, pure-Rust motion-graphics, compositing and VFX app (macOS, Windows, Linux, web):
  compositions, layers, keyframes, 308 effects, expressions, 3D, tracking, roto, After Effects interchange
  (.aep/.aepx in, .aep out — a verified subset), layered .psd/.pcraft import, a render queue, Lottie, repro
  scripts, plug-ins, driven by a CLI, an MCP server, a JSON control channel and JavaScript scripting. Trigger
  this skill whenever the user mentions EffectCraft, .ecproj/.ecpreset, effectcraft-cli, its MCP tools or
  control channel; asks what it can or cannot do, or how to script, batch, render, verify, repair or troubleshoot
  it; or describes the job without naming the app ("make a title card", "animate this logo", "key this green
  screen", "open this .aep"). Not for cutting or editing footage — that is FilmCraft's skill. .aep interchange
  is a documented subset, not parity: never promise an After Effects-identical render.
---

Matches EffectCraft 0.27.0.

# EffectCraft

**Start here.** EffectCraft composites, animates and renders motion graphics — comps, layers, keyframes,
308 effects, expressions, 3D, tracking, roto, Lottie, and an After Effects interchange that is a
documented subset. Route ladder: headless `effectcraft-cli` (`exec`/`run`, then `mcp`) → control
channel (`effectcraft --control PORT`, token-protected) → GUI.
<!-- os:macos -->
On macOS the CLI ships inside `EffectCraft.app`. Find it there or on `PATH` first, and install the 0.27.0
release zip when it is missing: never substitute another build. Confirm the version before trusting ids or
counts: `effectcraft-cli --version` (or `info`, which prints it with the mode and counts). For the app read
`CFBundleShortVersionString`.
<!-- os:end -->
<!-- os:windows -->
On Windows the CLI ships beside `effectcraft.exe`. Find it there or on `PATH` first, and install the 0.27.0
release zip when it is missing: never substitute another build. Confirm the version before trusting ids or
counts: `effectcraft-cli.exe --version` (or `info`, which prints it with the mode and counts). For the app read
`(Get-Item <path>\effectcraft.exe).VersionInfo.ProductVersion`.
<!-- os:end -->
<!-- os:linux -->
On Linux the `.deb` and `.rpm` put the CLI beside the app in `/usr/bin`. Find it there or on `PATH` first, and
install the 0.27.0 release tarball when it is missing: never substitute another build. Confirm the version
before trusting ids or counts: `effectcraft-cli --version` (or `info`, which prints it with the mode and
counts). For the app run `effectcraft --version`.
<!-- os:end -->
On a mismatch the installed build wins, so re-check ids and counts. A headless `effectcraft-cli mcp`
session opens and saves no file without granted folders (see *MCP*). Biggest limits: the app is alpha, and `.aep` import/export carries only what the reader/writer decoded
and reports the rest — never promise an After Effects-identical render.

## Overview

EffectCraft is a free, open-source reimplementation of Adobe After Effects 2026 for motion graphics and visual effects: compositions, layers, keyframes, 308 effects, layer styles, expressions, Classic and Advanced 3D, tracking, roto/paint, a render queue, Lottie and timeline interchange, and After Effects project import/export (a documented subset). It is pure Rust with no FFmpeg: media codecs come from the sibling FilmCraft project through shared craft-libs crates, pinned by revision in `Cargo.toml`. It is **alpha**: `docs/gaps.md` self-rates ≈91% feature breadth but ≈45% "ready for real work", and `README.md` says it is not yet recommended for production client work. FilmCraft is the editing/NLE sibling; EffectCraft is the compositor. Source: GitHub `storytold/effectcraft`, MIT OR Apache-2.0. Everything a user can do is an engine command (770 registered ids), so the CLI, MCP, the control channel and scripts are peer entry points rather than a separate API. Deep AEP detail is in `references/after-effects-projects.md`; plug-ins, helpers, the Library and scripts in `references/extensions.md`.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Project and document model; After Effects project interchange; PhotoCraft documents; Composition, animation, expressions; Effects, text, shapes, masks; 3D, tracking, roto and paint; Import formats (only what the code registers); Export formats.
- [Capabilities (2)](references/guide-capabilities-02.md): Automation and platform.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Launch; Getting the CLI; CLI.
- [How to operate (2)](references/guide-operation-02.md): MCP; Control channel; Document model and workflow; Open / save / export, exact formats; Keyboard shortcuts.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions. Topics: Choose the surface; Prepare inputs; Inspect and repair project files; Scripting; Replay a bug or a crash; Extensions (plug-ins, helpers, library); Verify exports; Do not; Concurrency and safety.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [After Effects projects in EffectCraft](references/after-effects-projects.md)
- [EffectCraft extensions: plug-ins, helpers, the Plug-in Library, scripts](references/extensions.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
