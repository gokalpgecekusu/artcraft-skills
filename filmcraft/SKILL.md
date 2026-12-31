---
name: filmcraft
description: >-
  FilmCraft is an open-source, professional non-linear video editor (editing, colour grading,
  effects, captions, mixing, export) in pure Rust, mirroring Adobe Premiere Pro's workflow, for
  desktop and web. Trigger this skill whenever the user mentions FilmCraft (or ".fcproj",
  "filmcraft-cli", the FilmCraft control channel or MCP server, "window.filmcraft", a `.prfpset`
  effect preset, a Lined Script), asks what it can or cannot do, which formats it reads or
  writes, how to script or automate it, how to prepare or convert media for it, how to verify
  its exports or project files, or how to troubleshoot it — and also when they never
  name the app but describe the job: "cut this footage", "export an H.264 MP4", "bake this grade
  to a LUT", "hand an EDL/AAF to an editor". Not for motion-graphics or After Effects project
  work — that is EffectCraft's job. No `.prproj` import, plug-in hosting or upload
  destinations exist.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches FilmCraft 0.21.1.

# FilmCraft

**Start here.** FilmCraft is an end-to-end NLE — timeline/multicam editing, colour grading, effects,
titles and captions, audio mix, export — for desktop and web. It is alpha (~56 % ready for real work),
so a valid-looking file proves nothing. Routes: headless `filmcraft-cli` → stdio MCP (`filmcraft-cli mcp`)
→ tokened control channel (`filmcraft --control <port>` + `FILMCRAFT_CONTROL_TOKEN`) → GUI.
<!-- os:macos -->
On macOS the launcher installs only `FilmCraft.app`, so `filmcraft-cli` is a separate download and is not inside the bundle.
Version: `"/Applications/FilmCraft.app/Contents/MacOS/FilmCraft" --version` should print `filmcraft 0.21.1`
(or `filmcraft-cli --version` when the CLI is on `PATH`).
<!-- os:end -->
<!-- os:windows -->
On Windows `filmcraft-cli.exe` ships beside `filmcraft.exe` in the MSI and the portable zip.
Version: `filmcraft-cli.exe --version` should print `filmcraft-cli 0.21.1`, and
`(Get-Item "<folder>\filmcraft.exe").VersionInfo.ProductVersion` reads the app's version. Do not run
`filmcraft.exe --version`: it opens a message box.
<!-- os:end -->
<!-- os:linux -->
On Linux the `.deb`, `.rpm`, tarball and Flatpak ship `filmcraft-cli` with the app.
Version: `filmcraft --version` should print `filmcraft 0.21.1` (or `filmcraft-cli --version` for the CLI).
<!-- os:end -->
If the version differs, the installed build wins, so
re-check command ids and counts before trusting this skill. Never promise `.prproj` import, plug-in
hosting or Whisper transcription: none exist.

## Overview

FilmCraft is an open-source professional non-linear video editor written from scratch in Rust: its panels, workspaces, tools and shortcuts mirror Adobe Premiere Pro, its renderer is its own, and its codecs and containers come from the sibling craft-libs project (ffmpeg is used only as an external test oracle). The parity target is Premiere Pro 2026 (`docs/target-app-parity.md`); the project calls itself **alpha** with an estimated **~86 % feature breadth / ~56 % ready for real work** (README.md "Status"). It runs on macOS, Windows, Linux, FreeBSD and in the browser via WebAssembly (`apps/filmcraft-web`, `docs/web.md`). The engine is headless and command-driven: the egui UI (egui 0.37 with craft-ui's shared docking), `filmcraft-cli`, a JSON-lines control channel and an MCP server dispatch the same engine command ids (`crates/engine/src/commands.rs`, plus 30 modules that extend it with their own `fn commands()`). Feature labels follow ArtCraft's descriptive naming (Color Grading, Video Scopes); the historical command and serialization ids were kept.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Editing; Lined Script; Colour, effects, motion; Audio; Titles, graphics, captions, transcripts; Import and open.
- [Capabilities (2)](references/guide-capabilities-02.md): Native project format and durability; Export; Interchange; Automation surface.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Use for installation, command discovery, CLI/MCP/control usage, exact flags, app-specific operations and examples.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [FilmCraft CLI, control channel and MCP — reference](references/cli-and-protocol.md)
- [FilmCraft file formats — what the code actually reads and writes](references/formats.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
