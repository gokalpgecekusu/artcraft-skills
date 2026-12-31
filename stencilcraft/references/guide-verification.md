# stencilcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

1. **Check versions and counts**: `stencilcraft-cli --version` → `stencilcraft-cli 0.1.1`; desktop `--version` → `StencilCraft 0.1.1`. If either differs, the installed
   build wins: use its help, MCP `tools/list` and `command_execute` errors (docs can lag). At this pin the engine holds 195 command ids and MCP lists 134 tools.
2. **Throwaway round trip**: in a scratch directory, create a small `.stencilcraft` (or `make-starter --out t.stencilcraft`), run `stencilcraft-cli run --in t.stencilcraft --export t.svg`, then reopen `t.svg` in a viewer or `import --in t.svg --out back.stencilcraft` and compare dimensions/shape count; repeat for `.dxf`,
   `.pdf`, `.png` and `.gcode`, inspecting each independently. Delete the scratch directory afterwards; never test in the user's real project folder.
3. **Exercise risky paths explicitly**: set a kerf (`--apply-kerf 0.2`, then another size) and confirm the outline moves and thin features close rather than invert; tile
   an oversized shape (`--tile-sheet`) and check warning, sheet count and `tile-preview`; run `cut` without `--device` and confirm it only prints a transcript; send a bad
   id/out-of-range value and confirm a calm error with no document change; test `--command` JSON before relying on a batch.
4. **Save/backup discipline**: native files are `.stencilcraft` JSON v2 only — keep a copy before a tool rewrites them, save between phases, never edit an unsaved
   document's only copy in place. Prefer new output paths for every export and compare checksums/mtime if a pipeline overwrites an existing file.
5. **Update only between projects**: the apps are alpha and move fast; upgrade CLI and desktop between jobs, not mid-cut. Re-run steps 1–3 after any version change, and
   never trust a silent export, a dry-run transcript as a real cut, or an unconfirmed profile/setting.
