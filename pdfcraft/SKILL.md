---
name: pdfcraft
description: >-
  PdfCraft is the ArtCraft PDF workbench, an Acrobat-shaped PDF editor for macOS, Windows, Linux and the web. Use this skill whenever the user mentions PdfCraft or pdfcraft-cli, asks what it can do or which formats it supports, or asks to read, render, search, organize, combine, split, rotate, annotate, fill, sign, redact, OCR, compare, print, protect, measure, prepress or convert PDFs (Word/Excel/PowerPoint to PDF and PDF to Word); when driving it headlessly through the CLI, the MCP server or the UI control channel; or when verifying, repairing or troubleshooting its output — even if the app is not named (for example "merge these PDFs", "make this scan searchable", "fix this form's calculation order", "redact this contract", "convert this PDF to Word", "fix these hairlines"). Not for editing the source .docx/.pptx/.xlsx/.idml — that stays in WordCraft, DeckCraft, GridCraft or DesignCraft; PdfCraft only converts between them and PDF.
---

Matches PdfCraft 0.23.2.

# PdfCraft

**Start here.** PdfCraft is an alpha, Acrobat-shaped PDF workbench: read and render, organize pages, combine/split, annotate and fill forms, sign, redact, OCR, compare, print, partial prepress, and convert between PDF and Office. Route ladder: headless `pdfcraft-cli` → `pdfcraft-cli mcp` (stdio) → the opt-in UI control channel (`--control PORT` plus a token) → the GUI.
<!-- os:macos -->
On macOS `pdfcraft-cli` is a separate release asset, not inside the `.app`.
<!-- os:end -->
<!-- os:windows -->
On Windows `pdfcraft-cli.exe` ships beside `pdfcraft.exe`.
<!-- os:end -->
<!-- os:linux -->
On Linux the `.deb`, `.rpm`, tarball and Flatpak ship `pdfcraft-cli` with the app.
<!-- os:end -->
Check the install before trusting any flag or tool id:
<!-- os:macos -->
```sh
"/Applications/PdfCraft.app/Contents/MacOS/PdfCraft" --version   # pdfcraft 0.23.2
pdfcraft-cli --version                                            # only if the CLI is installed
```
<!-- os:end -->
<!-- os:windows -->
```powershell
(Get-Item "$env:LOCALAPPDATA\Programs\ArtCraft\PdfCraft\pdfcraft.exe").VersionInfo.ProductVersion   # 0.23.2
& "$env:LOCALAPPDATA\Programs\ArtCraft\PdfCraft\pdfcraft-cli.exe" --version                          # pdfcraft-cli 0.23.2
```
<!-- os:end -->
<!-- os:linux -->
```sh
pdfcraft --version       # pdfcraft 0.23.2
pdfcraft-cli --version   # pdfcraft-cli 0.23.2
```
<!-- os:end -->
The installed version wins over this pin: on a mismatch re-check `pdfcraft-cli tools`, `--help` and the `ui.*` method names first. Biggest limit: rendering is borrowed from `hayro` 0.7.x and unmeasured against Acrobat, and the app is alpha — never promise Acrobat-identical output.

## Overview

PdfCraft is an open-source, pure-Rust PDF reader and editor ("The PDF workbench; an open-source, modern PDF reader and editor", `README.md`), built with Adobe Acrobat Pro as the documented parity target (`docs/target-app-parity.md`). It is **alpha** (README: 57 % of tracked Acrobat features, 94 % of core essentials, about 55 % ready for everyday work) and runs on macOS, Windows, Linux and FreeBSD plus a WebAssembly shell (`apps/pdfcraft-web`, `docs/architecture.md`). Source: GitHub storytold/pdfcraft. The UI is egui 0.37 on the pinned storytold fork (`Cargo.toml` `[patch.crates-io]`), with side panels on a craft-ui dock workspace (`DockArea`), framework widgets and native macOS menus from craft-menu.

The PDF object graph is the document model: there is no separate project file, so the `.pdf` **is** the project (`docs/architecture.md` §Data model and editing). Pages are drawn by the vendored `hayro` 0.7.x family while PdfCraft's own renderer is built (`docs/gaps.md` gap 2; `vendor/README.md`), so rendering is good but not Acrobat-measured. Every capability below is grounded in the code of PdfCraft 0.23.2; where a claim is only promised by a doc it says **claimed but unverified**.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Automation surface at a glance; Reading, navigation and text; Page organization, combine, split, create; Comments, bookmarks, forms, layers, attachments.
- [Capabilities (2)](references/guide-capabilities-02.md): Protect, redact, sanitize, standards; Signatures; OCR, print, export, optimize, accessibility, measuring, editing; Platform, interface and packaging.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): Headless CLI; MCP (opt-in, stdio, no port).
- [How to operate (2)](references/guide-operation-02.md): UI control channel (opt-in); Document model, save and export; Panels and keyboard.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions. Topics: Legitimate work.; Must not..
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [PdfCraft automation tool table (names, titles, hints)](references/automation-tools.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
