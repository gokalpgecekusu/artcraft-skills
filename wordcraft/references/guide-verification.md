# wordcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

Alpha software, unproven on files it did not make: trust nothing you did not re-open. Engine command ids such as `file.strictReport` are documented in Capabilities.

<!-- os:macos -->
1. **Check the installed version first**: `wordcraft-cli --version` prints `wordcraft-cli 0.22.0` on the build this skill matches. Use `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli` on macOS. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If another copy is on `PATH`, use the path inside the app install so CLI and app cannot drift.
<!-- os:end -->
<!-- os:linux -->
1. **Check the installed version first**: `wordcraft-cli --version` prints `wordcraft-cli 0.22.0` on the build this skill matches. On Linux, use `/usr/bin/wordcraft-cli` from the package, or the path under Getting the CLI. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If another copy is on `PATH`, use the path inside the app install so CLI and app cannot drift.
<!-- os:end -->
<!-- os:windows -->
1. **Check the installed version first**: `wordcraft-cli --version` prints `wordcraft-cli 0.22.0` on the build this skill matches. On Windows, use the `wordcraft-cli.exe` path under Getting the CLI. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If another copy is on `PATH`, use the path inside the app install so CLI and app cannot drift.
<!-- os:end -->
<!-- os:macos linux -->
2. **Throwaway round-trip first**: new → type/format → save `.docx` → reopen → export `.pdf`, all in a scratch directory (`wordcraft-cli run --template blank --cmd 'text.insert={"text":"Verification round"}' --save t.docx`, then `wordcraft-cli info t.docx`, `wordcraft-cli inspect t.docx`, `wordcraft-cli convert t.docx t.pdf`). Repeat the round trip in `.odt` when ODT is the deliverable — its fidelity is self-estimated, not measured.
<!-- os:end -->
<!-- os:windows -->
2. **Throwaway round-trip first**: new → type/format → save `.docx` → reopen → export `.pdf`, all in a scratch directory. Repeat the round trip in `.odt` when ODT is the deliverable, because its fidelity is self-estimated.
```powershell
$job = '{"template":"blank","commands":[{"command":"text.insert","params":{"text":"Verification round"}}],"save":["t.docx"]}'
[IO.File]::WriteAllText("$PWD\t.json", $job)
& $cli run --script t.json
& $cli info t.docx
& $cli inspect t.docx
& $cli convert t.docx t.pdf
```
<!-- os:end -->
3. **Never trust a silent export**: the CLI prints `wrote <path>` on stdout only after the command returned Ok, and a failing command writes nothing; still check that the file exists, is non-zero and re-reads. For PDF/PNG deliverables run `--strict` (exit 1) or `file.strictReport` and act on the report; a pass covers glyphs and pictures, not layout. A PDF conversion may also print a metric-font note on stderr when a font is drawn in a differently measuring face.
4. **Validate the package**: `wordcraft-cli validate out.docx` before shipping a `.docx` to Word, LibreOffice or an ATS. Exit 0 is a structural pass. Exit 1 is FAIL, INCOMPLETE or an unreadable file: read the verdict before acting. Exit 2 is a usage error.
5. **Compare structure, not just text**: `inspect`/`document.inspect` shows styles, tables and sections — use it to catch silent loss (content dropped without a warning is the known failure mode; gap #1).
6. **Keep the user's original and a backup**: work on a copy; WordCraft's save replaces the file in place (atomically, but in place). Recovery copies exist for the desktop app only, are unencrypted, and the newest edits before a crash can be lost. Update the app only between projects and re-check the command set you script against with `wordcraft-cli commands --json`.
