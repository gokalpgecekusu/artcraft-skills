---
name: soundcraft
description: >-
  SoundCraft is an open-source, pure-Rust digital audio workstation (a clean-room Pro Tools-style
  DAW) for macOS, Windows, Linux and the web: multitrack audio/MIDI editing, a full mixer with
  built-in and CLAP/VST3/AU plug-ins, automation, recording, MIDI input, AAF import,
  bounce, video and surround — and every action is a command reachable from the CLI, a control
  channel and an MCP server. Trigger this skill whenever the user mentions SoundCraft (or
  `.scraft`, `.scraftz`, `.scgrp`, `soundcraft-cli`, its control channel/MCP, or "the
  SoundCraft app"), asks what it can or cannot do, which audio/MIDI/session formats it reads or
  writes, its keyboard shortcuts, or how to script, automate, inspect or troubleshoot it — and
  when they never name it but describe the job ("edit this multitrack session", "bounce a mix to
  WAV", "import this AAF", "drive a DAW from an agent"). Not for cutting picture — that is
  FilmCraft's skill.
---

Matches SoundCraft 0.21.0.

# SoundCraft

**Start here.** SoundCraft is a pre-alpha, clean-room Pro Tools-shaped DAW — multitrack audio/MIDI sessions, a mixer with CLAP/VST3/AU hosting, automation, recording, bounce — one session per app, no tabs.

- **Route ladder:** `soundcraft-cli` headless (`run`, `script`, `commands`, `describe`, `info`, `convert`) → `soundcraft-cli mcp` (stdio, 17 tools) → a running app's control channel (`--control <port>`, 18 methods, loopback, no authentication) → GUI.
- **Installed version:** `soundcraft-cli --version` must print `soundcraft-cli 0.21.0`. If it differs, the installed build wins — re-check ids with `soundcraft-cli commands --json` and `describe ID` before trusting any count or parameter below.
  <!-- os:macos -->
  With no CLI, `"/Applications/SoundCraft.app/Contents/MacOS/SoundCraft" --version` prints `soundcraft 0.21.0 (macos aarch64)`.
  <!-- os:end -->
  <!-- os:windows -->
  The CLI adds the platform: `soundcraft-cli 0.21.0 (windows x86_64)`. The installed copy is `"$env:LOCALAPPDATA\Programs\ArtCraft\SoundCraft\soundcraft-cli.exe"`.
  <!-- os:end -->
  <!-- os:linux -->
  The CLI adds the platform: `soundcraft-cli 0.21.0 (linux x86_64)` on x86_64. A deb or rpm install puts it at `/usr/bin/soundcraft-cli`.
  <!-- os:end -->
- **Biggest limit:** session interchange is import-only — no AAF/OMF/`.ptx` export and no rate conversion of AAF media. Never promise that, MIDI output/clock, MP3/AAC export, ADM/Atmos or video export.
<!-- os:macos -->
- **Install reality:** a launcher-only install has no CLI (the bundle holds only `SoundCraft`).
<!-- os:end -->
<!-- os:windows -->
- **Install reality:** the Windows installer and portable zip hold `soundcraft-cli.exe`, but the installer does not add it to `PATH`.
<!-- os:end -->
<!-- os:linux -->
- **Install reality:** deb, rpm, Flatpak and tarball packages hold `soundcraft-cli`; the AppImage starts the desktop app only.
<!-- os:end -->
- **Agent runs:** use `--no-audio` and a throwaway `SOUNDCRAFT_CONFIG_DIR`.

## Overview

SoundCraft is an open-source, pure-Rust digital audio workstation: an independent reimplementation of the Avid Pro Tools workflow (recording, editing, mixing, automation, bounce) that also runs in a browser (`README.md`, `docs/target-app-parity.md`). The parity target is Pro Tools Ultimate 2026.4.1. It is a Cargo workspace of **14** library crates plus three entry points — the desktop app (egui 0.37), `soundcraft-cli` (clap, following the repo's RFC-0012), and a WebAssembly build — and `xtask`; the model and time layers are facades over shared craft-libs crates, and the MIDI/session/video format code is shared (`Cargo.toml`, `docs/architecture.md`). It is **pre-alpha**: the repo's generated report counts 397/512 target menu leaves implemented by the engine (77.5 %, `docs/parity-checklist.md`), and the alpha gate fails on audio-interface routing, MIDI recording on macOS/Windows, and session interchange (`docs/roadmap.md` "Alpha gate").

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): The command layer is the API (start here); Editing and arrangement.
- [Capabilities (2)](references/guide-capabilities-02.md): Mixing, automation and plug-ins; Recording, MIDI input and audio devices; MIDI, notation, instruments and time; Audio and session formats.
- [Capabilities (3)](references/guide-capabilities-03.md): Export, bounce and delivery; Video, surround, localization and platforms.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Getting the CLI (the launcher installs the app, not the CLI); Document and window model; Positions, references and ranges; Open, import, save, export.
- [How to operate (2)](references/guide-operation-02.md): Keyboard shortcuts; Recipes; Discover the build you are talking to.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
