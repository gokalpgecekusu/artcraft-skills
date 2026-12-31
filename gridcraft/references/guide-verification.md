# gridcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

1. **Print the installed version first.**
   <!-- os:macos -->
   `"/Applications/GridCraft.app/Contents/MacOS/GridCraft" --version`
   must print `GridCraft 0.20.0` (or read `CFBundleShortVersionString` from its `Info.plist`); if
   `gridcraft-cli` exists, `gridcraft-cli --version` must print `gridcraft-cli 0.20.0`. With no CLI installed,
   run the app-version check only and say so.
   <!-- os:end -->
   <!-- os:windows -->
   `(Get-Item "<folder>\gridcraft.exe").VersionInfo.ProductVersion` must read `0.20.0`, and
   `gridcraft-cli --version` must print `gridcraft-cli 0.20.0`.
   <!-- os:end -->
   <!-- os:linux -->
   `gridcraft --version` must print `GridCraft 0.20.0`, and `gridcraft-cli --version` must print
   `gridcraft-cli 0.20.0`. With only an AppImage, run the app check and say so.
   <!-- os:end -->
   A different version means the installed app wins: re-check `gridcraft-cli commands --json` ids and the
   tool/count claims before acting.
2. **Throwaway round-trip before real work**: new workbook → the exact edit → save `.xlsx` → reopen
   (`gridcraft-cli info`/`cat`) → `gridcraft-cli check file.xlsx`. Add the source file itself to
   `check` when testing formula fidelity, and include a legacy (pre-dynamic-array) formula file if
   the task involves one.
3. **Re-read every export.** CSV/HTML/PDF are one-shot exports with no diff UI: re-read the CSV with
   `gridcraft-cli cat`, inspect the HTML table, and for PDF check the `{pages, bytes}` from `file.exportPdf` plus a
   rendered page. Devanagari and Thai cannot export at all; Arabic needs the Noto Sans Arabic face.
4. **Count what you can re-derive**: `gridcraft-cli commands --json` (391 ids),
   `gridcraft-cli functions --json` (516 listed: 514 Excel names plus USDOLLAR and ECMA.CEILING,
   505 working), and MCP `tools/list` over `gridcraft-cli mcp` (22 tools). Never quote a count you did
   not read in this run.
5. **Back up and save incrementally.** Keep the previous copy of any workbook you edit; autosave
   covers only workbooks that already have a file. For agent runs, write with `--out` after each
   logical step rather than at the end.
6. **After a control/MCP timeout, re-read state** (`cell.get`, `sheet.read`, `document.inspect`)
   before retrying: a queued request is dropped, but one already taken may still finish.
7. **Trust deliberately.** Do not call `automate.trustScripts` on a workbook you did not create
   unless the user asked you to run its scripts.
