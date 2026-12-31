# materialcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

<!-- os:macos -->
1. **Check the installed version first.**
   `"/Applications/MaterialCraft.app/Contents/MacOS/materialcraft-cli" --version` must print
   `materialcraft-cli 0.5.0 (...)`. If it differs, the installed app wins: re-run `commands` and
   `nodes` and re-read the ids, parameter names and counts in this skill before using them.
<!-- os:end -->
<!-- os:linux -->
1. **Check the installed version first.** `materialcraft-cli --version` must print
   `materialcraft-cli 0.5.0 (...)`. If it differs, the installed app wins: re-run `commands` and
   `nodes` and re-read the ids, parameter names and counts in this skill before using them.
<!-- os:end -->
<!-- os:windows -->
1. **Check the installed version first.** `& $cli --version` must print
   `materialcraft-cli 0.5.0 (...)`. If it differs, the installed app wins: re-run `commands` and
   `nodes` and re-read the ids, parameter names and counts in this skill before using them.
<!-- os:end -->
2. **Round-trip both containers**: `new` → edit → `cook` → `export` → `render` → save as `.sbs`,
   reopen in a fresh `info`, then save the same package as `.mcraft` and reopen that. Confirm graph,
   wire types, folders, resources and outputs survived, and re-cook to the same means. A `.mcraft`
   must contain `package.sbs` and `resources/` only.
3. **Round-trip a published material**: `publish` → `info` (version 3, expected outputs/inputs) →
   `cook --size` at two sizes → `export --profile materialx`; confirm `material.mtlx` and its texture
   files exist and the map list matches the graph's outputs. Rejecting a v1/v2 archive is expected,
   not corruption.
4. **Never trust a silent export**: check the output directory for expected usages and sizes, open
   one map, and confirm the chosen `colorSpaces` (sRGB data in a normal map is a silent bug). Export
   refuses colliding or existing names — fix the pattern or `outputs` list rather than deleting files
   blindly.
5. **Read warnings**: SBS import, linked packages and library entries report warnings/errors instead
   of silently repairing; treat a warning list as part of the result.
6. **Back up per session**: copy `.sbs`/`.mcraft` files before batch edits, keep the undo limit in
   mind (default 200 steps), and update the app only between projects.
<!-- os:macos -->
7. **Record the versions you use**: the app version (`MaterialCraft --version` prints
   `MaterialCraft <version> (<sha> <date>)`), the CLI version, and the `.mcmat`/SBS versions you
   shipped.
<!-- os:end -->
<!-- os:linux -->
7. **Record the versions you use**: the app version (`materialcraft --version` prints
   `MaterialCraft <version> (<sha> <date>)`), the CLI version, and the `.mcmat`/SBS versions you
   shipped.
<!-- os:end -->
<!-- os:windows -->
7. **Record the versions you use**: the app version
   (`& "$env:ProgramFiles\MaterialCraft\materialcraft.exe" --version | Out-String` prints
   `MaterialCraft <version> (<sha> <date>)`), the CLI version, and the `.mcmat`/SBS versions you
   shipped.
<!-- os:end -->
