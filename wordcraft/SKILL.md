---
name: wordcraft
description: >-
  WordCraft is a Rust reimplementation of Word (alpha): a ribbon word processor that reads and writes
  .docx (password-protected, AES-encrypted), opens legacy .doc,
  reads/writes .odt/.ott/.fodt/.rtf/.html/.md/.tex, exports PDF/PNG with a strict silent-loss check,
  and ships wordcraft-cli (11 subcommands, incl. a structural .docx validator), a 19-tool MCP server
  driving the open window or a headless session, and a 29-method localhost control channel/agent
  link. Trigger on any mention of WordCraft, .docx/.doc/.odt/.rtf documents, wordcraft-cli, its MCP
  tools/control channel, templates, the Normal template, Set As Default, mail merge, macros or track
  changes, or a request to script, automate, batch-convert, validate, verify or repair it — even
  plain word-processor work ("write a .docx", "convert this .doc to PDF"). Not for PDF editing,
  organizing or PDF-to-Word (PdfCraft): PDF is only an export here.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches WordCraft 0.22.0.

# WordCraft

**Start here.**
- WordCraft is the WordCraft app — a Word-shaped word processor for `.docx` and other document formats, driven by a command engine, not a `.docx` library.
- Route ladder: `wordcraft-cli` headless → `wordcraft-cli mcp` (stdio; always pass `--automation-read-root DIR --automation-write-root DIR`; add `--headless` for a windowless session, or give the window's agent folders as both roots to drive the open window) → the authenticated `--control <port>` channel → the GUI.
<!-- os:macos -->
- Installed-version check: run `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version` (macOS). It must print `wordcraft-cli 0.22.0`. If it differs, the installed build wins: re-run `commands --json` and re-check every count and id here before acting.
<!-- os:end -->
<!-- os:linux -->
- Installed-version check: run `wordcraft-cli --version` (Linux; the `.deb` and `.rpm` put it in `/usr/bin`). It must print `wordcraft-cli 0.22.0`. If it differs, the installed build wins: re-run `commands --json` and re-check every count and id here before acting.
<!-- os:end -->
<!-- os:windows -->
- Installed-version check (Windows PowerShell): run `& "$env:LOCALAPPDATA\Programs\ArtCraft\WordCraft\wordcraft-cli.exe" --version`. For an all-users install the folder is `$env:ProgramFiles\ArtCraft\WordCraft`. It must print `wordcraft-cli 0.22.0`. If it differs, the installed build wins: re-run `commands --json` and re-check every count and id here before acting.
<!-- os:end -->
- Biggest limit: real-world `.docx` fidelity is unverified (no Word-made corpus, no comparison), so round-trip the user's own file; `--strict` proves only that every character and picture would be drawn, not layout.
- Prefer headless for scripted work; agent requests through the live window are confined to its agent folders, and the `--control` channel is not.

## Overview

WordCraft is an open-source reimplementation of Microsoft Word (Microsoft 365) in pure Rust — "writing and document design" — by the ArtCraft team (`README.md`). It is at **alpha** (`ROADMAP.md`: ~63% ready for real work, ~56% for a mainstream practitioner's week, ~62% for everyday essentials), with **517 of 529** ribbon/menu catalog features wired to live commands (97.7%, from `crates/engine/src/catalog.rs` against the registry). One codebase serves macOS, Windows, Linux, BSD and the web: egui/eframe through the craft UI framework on the GPU, no Electron. Source: GitHub **storytold/wordcraft**, MIT OR Apache-2.0. It reads and writes Microsoft's formats; Word 6.0/95 `.doc` has no public specification, so its reader follows observed file layouts. The format engines live in `storytold/craft-libs` (`craft-docx`, `craft-doc-binary`, `craft-rtf`, `craft-odf`, `craft-image-codecs`, `craft-zip`, `craft-pdf`, `craft-proof`), all pinned to one shared revision; the in-tree `crates/docx`, `crates/docbin` and `crates/formats` are adapters that keep the public APIs stable (`crates/docx/src/lib.rs`, `crates/docbin/src/lib.rs`, `crates/formats/src/odt.rs`).

Everything user-visible is a **command with an id**; the ribbon, keyboard, command search, CLI, control channel and MCP all dispatch the same registry. **Several documents can be open at once**, each in its own native window, and one document can have several windows (`crates/ui-egui/src/windows.rs`). Automation addresses a *document* by id and a *window* by the key `ui.inspect` reports.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Automation surface at a glance; Editing, formatting, document features; Import / open (by extension, crates/engine/src/io.rs OPEN_EXTS, 23 literals); Save / native format / export (crates/engine/src/io.rs SAVE_EXTS, 16 literals); Personal templates.
- [Capabilities (2)](references/guide-capabilities-02.md): Automation surfaces (all drive the same commands); Platform.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Getting the CLI.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
