# vectorcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

Alpha software: verify by round-trip, never by assumption.

1. **Print the installed version and compare it with the pin.**
   <!-- os:macos -->
   macOS: `/Applications/VectorCraft.app/Contents/MacOS/vectorcraft-cli --version` must print
   `vectorcraft-cli 0.27.0`, and the bundle's `CFBundleShortVersionString` (`PlistBuddy`; no GUI
   launch) must agree.
   <!-- os:end -->
   <!-- os:windows -->
   Windows: `& "$env:LOCALAPPDATA\Programs\ArtCraft\VectorCraft\vectorcraft-cli.exe" --version`
   (or `$env:ProgramFiles\ArtCraft\VectorCraft\` for an all-users install) must print
   `vectorcraft-cli 0.27.0`.
   <!-- os:end -->
   <!-- os:linux -->
   Linux: `vectorcraft-cli --version` must print `vectorcraft-cli 0.27.0`. For a Flatpak install, run
   `flatpak run --command=vectorcraft-cli ai.storyteller.vectorcraft --version`.
   <!-- os:end -->
   Read any `vectorcraft-cli: warning:` line about the font folder. If a version differs, the installed build wins: re-read `vectorcraft-cli
   commands` and `run --cmd document.formats` before trusting any id or count in this file, then
   re-run the checks below instead of assuming 0.27.0 behaviour.
2. **Throwaway round-trip test** before any real job: new document → one edit per feature you plan to
   use (including ruby, colour-font type, auto lists, conic/perceptual/contour gradients, a 3D
   material, mapped graphics/Map Art, an SVG filter, a Pathfinder Trap, a CDR/CMX import, a DWG/DXF
   round-trip, a Smart Connector/Repeater, a font export or layered TIFF if relevant) → save
   `.vectorcraft` → export → reopen in VectorCraft (File › Open is GUI-only; `vectorcraft-cli info
   OUT` does it headlessly) and in the consuming app (browser, PDF/CAD/font reader, cutter software) → compare. That `info` call, and `convert`, print the import and export warnings;
   `document.compare` returns `rmse` and a diff PNG. Set
   `SOURCE_DATE_EPOCH` when diffing exported bytes — without it PNG/PDF/EPS/`.ai`/zips/native saves
   record the wall clock.
3. **Master in native, deliver in exchange formats.** Keep `.vectorcraft` as the working file;
   SVG/PDF/EPS/`.ai`/CMX/DWG lose data (PDF-compatible `.ai` keeps the native document and a reduced
   editing copy for other apps; legacy v7 loses transparency/effects/names; EPS flattens opacity;
   CMX keeps fills/strokes/colours per artboard; DWG keeps CAD geometry, not live effects/graphics;
   3D meshes and fonts are separate exports). A TIFF's recovered alpha is one layer's, not a layer stack. Saves are atomic and a failed
   save keeps the old file, but conversion rewrites your project — keep a dated copy, and expect
   `convert` to refuse overwriting its input after a lossy read unless `--replace-lossy` is given.
4. **Guard automation before trusting it:** run agent sessions with
   `--automation-read-root`/`--automation-write-root` or the agent folders, `VECTORCRAFT_CONFIG_DIR`
   for an isolated profile, and a control token on both sides with a private token file; never
   expose the port beyond loopback. Only the person can enable **Let AI agents use this window** /
   **Allow Agent Control** or change `prefs.agents`; when agents may not use the window, plain `mcp`
   runs headless with only the roots you pass. Start with `--safe-mode` when plug-ins are untrusted;
   `--allow-plugin-grants` gives permissions without a person (trusted sessions only). After
   `script.run`, read `changed`, `written`, `fuelUsed` and the console — a failed run rolls documents
   back but leaves written files, named in the report; run `script.check` before unfamiliar `.jsx`;
   grants (`script.grants`) survive sessions, so review and `script.grants.revoke` when done.
   <!-- os:macos linux -->
   Make the token file private with `chmod 600`.
   <!-- os:end -->
   <!-- os:windows -->
   Keep the token file in your user profile, where other users cannot read it.
   <!-- os:end -->
5. **Dry-run cutting before exporting:** `cut.dryRun` writes nothing and returns the program; check
   media size, origin, scale, registration marks (`cut.marks`) and warnings, then `cut.export` and
   inspect the file in the cutter's own software. Nothing proves a physical machine will cut
   correctly: the 69-machine table is unverified, and the Cut dialog's Send is experimental,
   desktop-only and person-started; automation and `cut.*` never send.
6. **Measure counts live, don't trust this file's:** `vectorcraft-cli commands` (parse the JSON),
   MCP `tools/list`, control `engine.commands`, and
   `run --cmd document.formats` / `run --cmd effect.list` / `run --cmd cut.machines` give the live
   registry; compare them with the table before quoting a number.
   <!-- os:macos linux -->
   `vectorcraft-cli commands | jq length` counts the entries when jq is installed.
   <!-- os:end -->
   <!-- os:windows -->
   In PowerShell, `$c = & $cli commands | Out-String | ConvertFrom-Json; $c.Count` counts the entries.
   <!-- os:end -->
