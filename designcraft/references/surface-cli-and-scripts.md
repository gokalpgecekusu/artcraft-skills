# DesignCraft — CLI and script syntax

The original numbered sections below retain their section numbers for cross-references. See [the surface index](agent-surfaces.md) for other sections.

## 1. CLI (`designcraft-cli`)

Source: `apps/designcraft-cli/src/main.rs` (module doc; the `USAGE` const; subcommand dispatch in
`main`).
<!-- os:macos -->
The macOS DMG installs it **inside the bundle** at
`Contents/MacOS/designcraft-cli` (`docs/mcp.md` §Where the CLI is), and the same binary is the release
asset `designcraft-cli-0.23.0-macos-universal.zip` (148,782,449 bytes; SHA-256
`c8ebd8a51514d32f5947359c9b7acd9d00832525d7448b7ecedddab7d009cabf`) — with that entry in
`SHA256SUMS.txt`, installed into `~/.local/bin`, exactly as `Getting the CLI` in `SKILL.md` lays out.
<!-- os:end -->
<!-- os:linux -->
The Linux `.deb`, `.rpm` and tarball ship `designcraft-cli` beside the app (`packaging/linux/package.sh`); the `.deb` and `.rpm` put it in `/usr/bin`. See `Getting the CLI` in `SKILL.md`.
<!-- os:end -->
<!-- os:windows -->
The Windows MSI and portable zip ship `designcraft-cli.exe` beside the app (`packaging/windows/designcraft.wxs`, `packaging/windows/package.ps1`). See `Getting the CLI` in `SKILL.md`.
<!-- os:end -->

`cargo install --path apps/designcraft-cli --locked` / `cargo build --release -p designcraft-cli` is a
developer path only (full Rust toolchain and a source checkout), never the agent's first route.

```text
designcraft-cli run [--in FILE | --sample] [--cmd ID[=JSON]]... [--page N] [--scale S]
                    [--pdf-options JSON] [--export OUT] [--all-pages DIR]
designcraft-cli commands [FILTER]        # engine commands as JSON
designcraft-cli describe COMMAND         # label, menu, shortcut, params for one command
designcraft-cli script [FILE|-] [--in FILE | --sample] [--connect PORT]
                       [--save OUT] [--export OUT] [--keep-going]
designcraft-cli app [--port PORT] COMMAND [JSON]
designcraft-cli app [--port PORT] --method METHOD [JSON]
designcraft-cli mcp [--connect PORT] [--sample] [--headless] [--when-closed launch|headless|error]
                    [--automation-read-root DIR]... [--automation-write-root DIR]...
designcraft-cli perf [--pages N] [--frames N] [--chars N] [--images N] [--runs N] [--strict]
designcraft-cli bench FILE [--runs N]
designcraft-cli validate-pdf FILE.pdf [--standard x4|x1a]   # default: the file's own GTS_PDFXVersion
designcraft-cli thumbnail FILE.designcraft OUT.png [SIZE]   # the saved first-page preview
designcraft-cli links
designcraft-cli --version
```

- `run`: `--page`, `--scale` and `--pdf-options` apply to the exports that follow them; one after
  the last export is an error, and a bad export extension fails before anything runs.
  `--export` writes the type its extension names: `.png` or no extension (a page; `.jpg`/`.jpeg` →
  JPEG), `.pdf`, `.designcraft` (Save As), `.idml`, `.epub`, `.pptx`, `.html`/`.htm`, and
  `.rtf`/`.txt` (the story being edited or of the selected frame); any other extension is an error.
  `--cmd id={"json"}` runs commands with `$N.path` result references; results print as JSON, and a
  params key the command's description doesn't name is an error. `--all-pages DIR` writes
  `page-001.png`… at the current scale.
- `app` defaults to port 7979 (`--port`/`--connect`); `--method` calls any control-channel method.
- `mcp`: **plain `mcp` refuses to start without both roots** (`mcp needs folders to keep to…`),
  whatever Preferences › AI Agents or the launcher switch say. With both roots it works in the open
  window while agents may use it (Preferences › AI Agents › Let AI agents use this window, off by
  default, unless the suite AI-MCP flag makes the launcher switch decide) and the window's agent
  folders lie inside the roots; otherwise headless inside the roots. The automation roots confine
  every file the agent's commands read (open, placed images, data sources, libraries) and write
  (save, export, package), links followed. **Each flag may be given more than once**, in `--flag DIR`
  and `--flag=DIR` spelling; a path inside any root of its kind passes, and the roots' common parent,
  `..`, a link out of them or the other kind's roots stay refused. `--connect PORT` needs no roots —
  it drives the window that takes agents on that port inside its agent folders, refuses a
  `--control` window, and never falls back headless; roots given with it must contain those folders.
  `--headless`/`--sample` is always headless, `--when-closed` overrides the closed-app choice for
  one run, and a session that starts headless stays headless (restart the MCP server to enter a
  window opened later) (`apps/designcraft-cli/src/args.rs`, `crates/mcp/src/agents.rs`, `docs/mcp.md`).
- `script --save` is Save As after the script succeeds; `--export` routes like `run` but
  `.designcraft` writes a copy (`file.saveACopy`). A `--save` to a `.idml` name
  writes IDML and **fails** when that would lose editorial notes or endnotes (the CLI passes no
  `allowLoss`). `--export out.idml` is different: it calls `file.exportIdml`, which does not run
  the loss guard, so check `file.idmlLosses` yourself before exporting IDML for handoff.
- Exit status is non-zero on failure; `script --keep-going` records errors per step instead.
- **Launcher-only flags are refused.** `--launch-profile` and `--profile-root` belong to the
  ArtCraft Launcher's nightly-v1 protocol. The CLI answers
  `designcraft-cli: nightly-v1 is supported only by the DesignCraft desktop launcher protocol` and
  exits 2 before any subcommand parses them; a file name after `--` is still a file
  (`apps/designcraft-cli/src/main.rs`).
- `validate-pdf FILE.pdf [--standard x4|x1a]` prints `{path, standard, valid, issues, warnings}` and
  exits non-zero when a check fails; without `--standard` it picks PDF/X-1a:2003 when the file's own
  `GTS_PDFXVersion` says so, else PDF/X-4. Checks: PDF version, output intent and profile, Info and
  XMP identification, image interpolation, encryption, trim boxes, Type 3 fonts, device RGB under a
  CMYK output intent, and **fonts that draw visible text without an embedded font program**
  (including inside placed PDF forms) — with font names and pages. Render mode 3 (invisible OCR
  text) is exempt (`crates/pdf/src/pdfx.rs`, `crates/pdf/src/pdfx/fonts.rs`, `crates/pdf/src/pdfx1a.rs`,
  `docs/agents.md`).
- `thumbnail FILE.designcraft OUT.png [SIZE]` writes the document's **saved** first-page preview
  (fitted to SIZE px; nothing is rendered) and refuses an output that names the input document.
- `perf`/`bench` measure budgets on a synthetic stress document or a real file
  (`apps/designcraft-cli/src/perf.rs`); `--strict` exits non-zero when a budget is exceeded.
- **Unknown parameter keys**: `run --cmd`, `script` steps (through the backend), MCP and the control
  channel reject a key the command's params description doesn't name (`crates/engine/src/cmd/
  params.rs`, `check_params`; `apps/designcraft-cli/src/main.rs`; `crates/ui-egui/src/control.rs`).
  `Session::execute` itself only checks in `#[cfg(test)]` builds, so the in-app Scripts panel is the
  one path that may ignore an unknown key. `docs/agents.md`'s and `SCRIPT_HELP`'s "most commands
  ignore parameters they don't know" is stale for the CLI/MCP/control path.

## 2. Script syntax and limits (`designcraft-cli script`, `script.run`, MCP `batch`)

Source: `apps/designcraft-cli/src/main.rs` `SCRIPT_HELP`; `crates/engine/src/script.rs`;
`docs/agents.md`.

```text
command.id {"param": 1}            # one step per line; also command.id={json} or bare id
{"command": "command.id", "params": {...}}    # JSON-lines form, or a JSON array
# comment / // comment             # blank lines skipped; UTF-8 ± BOM; LF or CRLF
```

- `"$N.path"` = value at `path` of step N's result (0-based; comments/blank lines are not steps);
  `"$last.path"` = previous step; `"${N.path}"` interpolates inside a longer string; `"$$"` writes a
  literal `$`; any other string starting with `$` stays as written.
- Text parameters: `\n` = new paragraph, `\u2028` = forced line break (`\u000b`, Word's line
  break, is read as one too), `\t` = tab.
- Result: `{"completed": n, "results": [...]}`, plus `failedIndex`/`failedCommand`/`error` on
  failure; `--keep-going` converts failures to `{"error": …, "command": …}` results.
- `script.run` (the Scripts panel) runs the same text as one undo step and restores the document,
  selection and history when a step fails (`crates/engine/src/cmd/scripts.rs`).
- **Limits** (`crates/engine/src/script.rs`): nesting depth 8
  (`MAX_SCRIPT_DEPTH`); 100,000 steps for one outermost script including the scripts it runs
  (`MAX_SCRIPT_STEPS`); 16 MiB for one `${…}` interpolation (`MAX_INTERPOLATED_BYTES`); 64 MiB for
  one `$N.path` string copy (`MAX_REFERENCED_BYTES`); 256 MiB of strings in one step's resolved
  parameter tree (`MAX_STEP_PARAM_BYTES`). A script that reads a story and pastes it back stops at
  these limits with an error instead of doubling until memory runs out.
