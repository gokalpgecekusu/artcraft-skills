# figcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

FigCraft is alpha; treat every automated run as untrusted until checked.

<!-- os:macos -->
1. **Match the build to this skill.** Run
   `"/Applications/FigCraft.app/Contents/MacOS/figcraft-cli" --version`; it must print
   `figcraft-cli 0.21.0` (the app binary's `--version` adds its commit id). A `PATH` install may
   differ (`command -v figcraft-cli`). On a mismatch the installed build wins: re-read the live
   catalog (`figcraft-cli commands --json | jq length`), the `figcraft-cli mcp` tool list and the
   control-method set before trusting the counts here (809 commands, 27 tools, 19 methods), and take
   ids from the catalog instead of this page.
<!-- os:end -->
<!-- os:linux -->
1. **Match the build to this skill.** Run
   `figcraft-cli --version`; it must print `figcraft-cli 0.21.0` (the app binary's `--version` adds
   its commit id). A `PATH` install may differ (`command -v figcraft-cli`). On a mismatch the installed
   build wins: re-read the live catalog (`figcraft-cli commands --json | jq length`), the
   `figcraft-cli mcp` tool list and the control-method set before trusting the counts here (809
   commands, 27 tools, 19 methods), and take ids from the catalog instead of this page.
<!-- os:end -->
<!-- os:windows -->
1. **Match the build to this skill.** Run
   `& "$env:LOCALAPPDATA\Programs\ArtCraft\FigCraft\figcraft-cli.exe" --version` (or the path from
   Getting the CLI); it must print `figcraft-cli 0.21.0` (the app binary's `--version` adds its commit
   id). A `PATH` install may differ (`Get-Command figcraft-cli`). On a mismatch the installed build
   wins: re-read the live catalog (`(figcraft-cli commands --json | ConvertFrom-Json).Count`), the
   `figcraft-cli mcp` tool list and the control-method set before trusting the counts here (809
   commands, 27 tools, 19 methods), and take ids from the catalog instead of this page.
<!-- os:end -->
2. **Throwaway round trip per session.** From a template or a copy: create → edit → `save_file`/
   `--out` to `.figcraft` → reopen → export PNG/PDF. Run `figcraft-cli diff before.figcraft
   after.figcraft`; equal counts do not prove identical content, but a changed count names what a
   save or convert dropped.
3. **Never trust a silent export.** Watch stderr: exports and imports print `note:` lines for what
   was dropped, `.fig`/REST/SVG/Sketch/Penpot/XD imports return `warnings`, and a failed SVG/PDF
   depth check leaves the destination intact. Use `--strict` on `.fig`, `.jam`, `.penpot`, XML, MP4
   and WebM when an omission is unacceptable; check the exit code.
4. **Run the design gate.** `design.audit` (and `design.fix`) before calling a screen done, then
   `design.assert` with `failOn`/`minScore` if the job is a CI check; confirm the audit was not
   `truncated` and read `unchecked`. `design.rules` lists the 26 rules and 3 presets.
   `variable.suggest` flags hard-coded values before handoff.
5. **Check format and media versions.** A newer `.figcraft` format version is refused by an older
   app; verify a board's `kind` after a downgrade. Media is stored, not linked (camera raw
   developed once, HEIC/AVIF/video/audio as given) — keep originals and back them up; open
   experimental `.fig`/`.jam` exports in the target app before relying on them.
6. **Back up and scope access.** Copy the document before batch edits; history/branches/auto-save/
   recovery copies are nets, not backups. Live servers are previews (code/link access, no accounts);
   join-code shares stay plain `ws://`. Never print keys or chat history.
