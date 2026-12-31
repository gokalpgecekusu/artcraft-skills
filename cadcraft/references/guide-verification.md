# cadcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

<!-- os:macos -->
1. Version first: `"/Applications/CADCraft.app/Contents/MacOS/CADCraft" --version` must start with `cadcraft 0.22.1` (the build appends its commit hash) and `/Applications/CADCraft.app/Contents/MacOS/cadcraft-cli --version` must report `cadcraft-cli 0.22.1`. If either differs, the installed app wins: re-derive the catalog (`cadcraft-cli commands`), MCP tools (13 headless, 16 with a window) and `control.methods` before quoting any id/count. A separate `cadcraft-cli --version` differing is CLI drift, not an app mismatch.
<!-- os:end -->
<!-- os:windows -->
1. Version first: `& $cli --version` must report `cadcraft-cli 0.22.1` (the build appends its commit hash), with `$cli` from `Getting the CLI`. For an installed app, `(Get-Item "$env:LOCALAPPDATA\Programs\ArtCraft\CADCraft\cadcraft.exe").VersionInfo.ProductVersion` must start with `0.22.1`. If either differs, the installed app wins: re-derive the catalog (`cadcraft-cli commands`), MCP tools (13 headless, 16 with a window) and `control.methods` before quoting any id/count. A separate `cadcraft-cli --version` differing is CLI drift, not an app mismatch.
<!-- os:end -->
<!-- os:linux -->
1. Version first: `cadcraft-cli --version` must report `cadcraft-cli 0.22.1` (the build appends its commit hash). With no `cadcraft-cli` on `PATH`, run `"$CLI" --version` or the Flatpak command from `Getting the CLI`. If it differs, the installed app wins: re-derive the catalog (`cadcraft-cli commands`), MCP tools (13 headless, 16 with a window) and `control.methods` before quoting any id/count. A separate `cadcraft-cli --version` differing is CLI drift, not an app mismatch.
<!-- os:end -->
2. Work throwaway-first: `cadcraft-cli sample bracket scratch/t.dxf` (or `run --metric`), draw, save to scratch, re-open, inspect, delete. Never test on the only copy of a real drawing.
<!-- os:macos -->
   Call the CLI from `PATH` or `/Applications/CADCraft.app/Contents/MacOS/cadcraft-cli`.
<!-- os:end -->
<!-- os:windows -->
   Call the CLI from `PATH`, or as `& $cli`.
<!-- os:end -->
<!-- os:linux -->
   Call the CLI from `PATH`, or as `"$CLI"`.
<!-- os:end -->
3. After every save, assert: `notSaved`/stderr warning must be absent. After reading, `drawing.inspect.skipped.count` must be 0 for DXF, `open` `warnings` empty for DWG/SVG, and `readNotes` must not name a proxy-conversion failure unless you accept that loss. A silent export is not verified. On a REFCLOSE save of an xref, check `notSaved` and `backup`.
4. Round-trip discipline: new → edit → save → close → reopen → compare counts/extents/layers; then export PNG/SVG/PDF and look. For a folder of real files, run `cadcraft-cli roundtrip FOLDER` and read the report before and after. When the user has AutoCAD or another viewer, open the file there too — a systematic AutoCAD check is outstanding (`docs/gaps.md`).
5. PDF import check: import a page, compare a known dimension or named room, read `warnings`, render to PNG; a scanned PDF has no vectors, so a "successful" import can still be nearly empty.
6. Web build: in the page console check `await window.cadcraft.commands()` returns the catalog, `await window.cadcraft.docInspect({})` returns the summary, `await window.cadcraft.screenshot({})` resolves with `pngBase64`; a rejected promise carries the control error. Keep session output under a new name; web has no DWG, autosave, xref REFEDIT or drawing locks; desktop has SAVETIME autosave, Drawing Recovery, AUDIT/RECOVER and a `.bak` per save. When connected to the open window over MCP, ask `agent_folders` first and keep every path inside its folders.
