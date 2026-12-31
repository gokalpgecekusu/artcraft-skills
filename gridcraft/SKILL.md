---
name: gridcraft
description: >-
  GridCraft is an open-source Rust reimplementation of Microsoft Excel for macOS, Windows, Linux,
  BSD and the web: it reads and writes real .xlsx and can be driven headlessly through a CLI, MCP
  server and JSON control channel. Use this skill whenever the user mentions GridCraft; asks what
  it can do, or which formats or functions it has; wants to create, edit, calculate, print or
  export spreadsheets; wants to automate or script it (CLI, MCP, control channel,
  `window.gridcraft`); needs inputs prepared for it (.xlsx, CSV/TSV, JSON, or
  .xls/.xlsb/.ods/.slk converted); wants output verified or repaired; or reports a symptom (crash,
  wrong formula, content warning). Trigger it even when the job is Excel-style spreadsheet work —
  "make me an Excel file", "add a formula column", "pivot this data". Do not assume Excel parity.
  Not for a pure library task (openpyxl/pandas/xlsxwriter) where no GridCraft app is involved.
---

Matches GridCraft 0.20.0.

# GridCraft

**Start here.** GridCraft is an Excel-shaped spreadsheet app (macOS, Windows, Linux, BSD, web) whose
native format is real `.xlsx`: cells, formulas, formatting, tables, charts, PivotTables, print/PDF,
and exports to CSV/TSV/JSON/HTML. Route ladder: headless `gridcraft-cli` on files → `gridcraft-cli mcp`
(tools) → the token-authenticated JSON control channel or `mcp --connect` for the running GUI → the GUI
only for steps that are genuinely UI.
<!-- os:macos -->
On macOS check the installed version: `"/Applications/GridCraft.app/Contents/MacOS/GridCraft" --version`
must print `GridCraft 0.20.0` (and `gridcraft-cli --version`, when installed, `gridcraft-cli 0.20.0`).
<!-- os:end -->
<!-- os:windows -->
On Windows check the installed version: `(Get-Item "<folder>\gridcraft.exe").VersionInfo.ProductVersion`
must read `0.20.0`, and `gridcraft-cli.exe --version` must print `gridcraft-cli 0.20.0`. *Getting the CLI*
lists the folders.
<!-- os:end -->
<!-- os:linux -->
On Linux check the installed version: `gridcraft --version` must print `GridCraft 0.20.0`, and
`gridcraft-cli --version` must print `gridcraft-cli 0.20.0`.
<!-- os:end -->
On any other version the installed app wins, so re-check command ids and counts first. Biggest limits:
alpha (~75% breadth, ~50% "ready for real work"), Excel-repair-free output unproven, and neither macros
nor Python cells execute — do not promise Excel parity.

## Overview

GridCraft is an open-source reimplementation of Microsoft Excel's workflow in pure Rust (`README.md`), by the ArtCraft team; source: `github.com/storytold/gridcraft`. XLSX is the native document format, and the architecture is engine-first: every ribbon button, menu item, dialog OK, keystroke and mouse gesture is a *command* (`crates/engine/src/cmd/`), reachable over a JSON control channel, an MCP server, a headless CLI and (in the web build) a page-level JavaScript API. Maturity is **alpha**: the core workflow (open XLSX → edit/format → sort/filter → chart/pivot → print to PDF → save XLSX) works end to end, but the project's own estimate is ~75% feature breadth and ~50% "ready for real work" (`docs/target-app-parity.md`; `ROADMAP.md`). It runs natively on macOS 11+, Windows, Linux and BSD, and in the browser via WebAssembly (`apps/gridcraft-web`). The UI runs on egui 0.37, patched to the storytold fork (`Cargo.toml` `[patch.crates-io]`).

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Core workbook and editing; Formulas and calculation.
- [Capabilities (2)](references/guide-capabilities-02.md): Files it reads and writes; Charts, PivotTables and analysis; Text, languages and scripts.
- [Capabilities (3)](references/guide-capabilities-03.md): Automation surface (the reason to read this skill).
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate (1)](references/guide-operation-01.md): CLI usage.
- [How to operate (2)](references/guide-operation-02.md): MCP; Control channel (drive the running app); Document model and save/export flow; Keyboard essentials.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
