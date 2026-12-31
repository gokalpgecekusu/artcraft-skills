---
name: craft-anything
description: >-
  The Craft Anything workbench is ArtCraft's open-source, pure-Rust reverse-engineering tool:
  point it at a website, desktop app, game or file, and it studies the original with real
  inspection tools (disassembler, decompiler, archives, browsers, databases), has a coding agent
  build a new project in the stack you name, and checks the result against the original. Trigger
  this skill whenever the user mentions Craft Anything (or `craft-anything-cli`, `craft.json`,
  `.cany`, "rebuild this website/app/game"), asks to inspect or reverse-engineer software they
  own, wants an agent-driven study-to-build-to-check pipeline, asks about its 313-tool engine
  (334 with extras), MCP server or Clean room/Deep modes, and when they never name it but describe
  the job ("figure out how this site is built", "make me a clone of this app"). Not for ordinary
  development where nothing is studied or compared; do not infer IDA/Ghidra behaviour.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches Craft Anything 0.8.0.

[Release 0.8.0 · 44739ae](https://github.com/storytold/craft-anything/releases/tag/v0.8.0) — Review the spending cap and command timeout before starting a build. API-key builds stop at the spending limit. Auto mode can refuse commands that affect files outside the project. Keep writes inside the project and inspect the proposed command before retrying.

# Craft Anything

**Start here.** Pick this when someone wants to learn how a website, app, game or file works and have a coding agent build a matching project, then check the copy against the original. Not for ordinary development where nothing is studied or compared.
<!-- os:macos -->
Route: `/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli` (every tool) → `craft-anything-cli mcp` (the same tools over stdio) → no loopback control channel → the GUI (`open -a "Craft Anything"`), where the person answers questions, approvals and asset spending; a `craft-anything-cli` on `PATH` is a separate install.
Version: `"/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli" --version` must print `craft-anything-cli 0.8.0`.
<!-- os:end -->
<!-- os:linux -->
Route: `craft-anything-cli` (every tool) → `craft-anything-cli mcp` (the same tools over stdio) → no loopback control channel → the GUI (`craft-anything`), where the person answers questions, approvals and asset spending. If `craft-anything-cli` is not on `PATH`, see [Getting the CLI](references/guide-operation.md).
Version: `craft-anything-cli --version` must print `craft-anything-cli 0.8.0`.
<!-- os:end -->
<!-- os:windows -->
Route: `craft-anything-cli.exe` (every tool) → `craft-anything-cli mcp` (the same tools over stdio) → no loopback control channel → the GUI (`craft-anything.exe`, Start Menu "Craft Anything"), where the person answers questions, approvals and asset spending. The installer does not add the CLI to `PATH`: in this guide `craft-anything-cli` means `& $cli`, set in [Getting the CLI](references/guide-operation.md).
Version: `& "$env:ProgramFiles\Craft Anything\craft-anything-cli.exe" --version` must print `craft-anything-cli 0.8.0`.
<!-- os:end -->
On any other version the installed build wins: re-run `capabilities` and `commands` before trusting an id, a count or a flag below.
Biggest limit: Clean room is not an OS sandbox — it only withholds Craft Anything's own look-inside tools, and the coding agent you sign in still acts with your permissions.
App and game behaviour checks are partial; website checks are the mature path.

## Overview

Craft Anything is "See how any website, app or game works, then have AI build your own version" — an open-source, clean-room engine in pure Rust by the ArtCraft/storytold project (`README.md`, MIT OR Apache-2.0). It works in four steps — **Study → Build → Check → Ready** — asking the person question/approval cards when a decision is theirs; each project carries its own approval policy, asset budget and chosen builder. Two UI modes drive the same engine: **Simple** (a project page with the four steps) and the **Advanced** workbench (functions, pseudo-C, disassembly, hex, call graphs, evidence ledger, agent console). **Clean room** (default) inspects only what a visitor can see and refuses look-inside tools; **Deep** reads code and files with the built-in engines and Ghidra when installed (`README.md` "Clean room or Deep"; `crates/engine/src/tools/deep.rs`). Building needs a coding agent signed in on the machine — **Claude Code** is supported first (your own unmodified `claude`, your own sign-in); Codex, Copilot, Grok Build, Kimi Code, OpenCode, DeepSeek Harness, Aider, Devin, ZCode and other ACP agents are built (`README.md` "AI"; `crates/ai/src/cli_agents/adapters.rs`). **Status: early alpha** — website rebuilds with three-width checks and game rebuilds in Unity/Unreal/Godot work; app/game behaviour checks are partial; some engine tools are tested only against stand-ins (`README.md` Status; `docs/STATUS.md`; `docs/tool-status.md`). Source: GitHub `storytold/craft-anything`.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities](references/guide-capabilities.md): One tool registry, three surfaces; Study (the inspection engine); Build, check, refine; Project folder and file formats (all versioned, migration steps on open); AI backends and coding agents.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Use for installation, command discovery, CLI/MCP/control usage, exact flags, app-specific operations and examples.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
