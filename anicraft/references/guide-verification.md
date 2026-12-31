# anicraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

<!-- os:macos -->
1. **Check the installed version first.** Run `"/Applications/AniCraft.app/Contents/MacOS/anicraft-cli" --version` (expect `anicraft-cli 0.4.0`) and `/usr/libexec/PlistBuddy -c 'Print :CFBundleShortVersionString' /Applications/AniCraft.app/Contents/Info.plist` (expect `0.4.0`). If they differ, the installed app wins: re-run `anicraft-cli commands` and re-check ids and counts before acting.
<!-- os:end -->
<!-- os:windows -->
1. **Check the installed version first.** Run `& $cli --version` with `$cli` from `Getting the CLI` (expect `anicraft-cli 0.4.0`) and `(Get-Item "$(Split-Path $cli)\anicraft.exe").VersionInfo.ProductVersion` (expect `0.4.0`). If they differ, the installed app wins: re-run `anicraft-cli commands` and re-check ids and counts before acting.
<!-- os:end -->
<!-- os:linux -->
1. **Check the installed version first.** Run `anicraft-cli --version` (expect `anicraft-cli 0.4.0`); with no `anicraft-cli` on `PATH`, run `"$CLI" --version` or the Flatpak command from `Getting the CLI`. If it differs, the installed build wins: re-run `anicraft-cli commands` and re-check ids and counts before acting.
<!-- os:end -->
<!-- os:macos linux -->
2. **Do a throwaway round trip** before touching real work: `anicraft-cli new --out test.anicraft` → `anicraft-cli exec test.anicraft draw.rect '{"x":10,"y":10,"w":50,"h":50}' --save test.anicraft --in-place` → `anicraft-cli info test.anicraft` → `anicraft-cli render test.anicraft --frame 1 --out check.png` → `anicraft-cli gif test.anicraft --out check.gif` → `anicraft-cli webp test.anicraft --out check.webp` → `anicraft-cli export test.anicraft --format lottie --out scene.json`. This catches silent no-ops and wrong frame bases.
<!-- os:end -->
<!-- os:windows -->
2. **Do a throwaway round trip** before touching real work: `anicraft-cli new --out test.anicraft` → `anicraft-cli exec test.anicraft draw.rect '{\"x\":10,\"y\":10,\"w\":50,\"h\":50}' --save test.anicraft --in-place` → `anicraft-cli info test.anicraft` → `anicraft-cli render test.anicraft --frame 1 --out check.png` → `anicraft-cli gif test.anicraft --out check.gif` → `anicraft-cli webp test.anicraft --out check.webp` → `anicraft-cli export test.anicraft --format lottie --out scene.json`. This catches silent no-ops and wrong frame bases.
<!-- os:end -->
3. **Check both frame bases explicitly.** Pass `--frame 1` to the CLI for the first frame; pass `"frame": 0` to commands/MCP for the same frame. The CLI's render result echoes `"frame":0` for `--frame 1`; an off-by-one is the most common automation bug here.
<!-- os:macos -->
4. **Never trust a silent export.** Read the JSON the command returns, then check the artefact: `sips -g pixelWidth -g pixelHeight check.png` for dimensions, `file check.gif`/`file check.webp` for the container, and `python3 -c 'import json;json.load(open("scene.json"))'` for Lottie. Treat a zero exit status as insufficient.
<!-- os:end -->
<!-- os:windows -->
4. **Never trust a silent export.** Read the JSON the command returns, then check the artefact in PowerShell. Treat a zero exit status as insufficient.
   - PNG dimensions: `Add-Type -AssemblyName System.Drawing; $i = [System.Drawing.Image]::FromFile("$PWD\check.png"); "$($i.Width) x $($i.Height)"; $i.Dispose()`
   - GIF container (expect `GIF89a`): `[Text.Encoding]::ASCII.GetString([byte[]](Get-Content check.gif -Encoding Byte -TotalCount 6))`
   - WebP container (expect `RIFF`, four size bytes, then `WEBP`): `[Text.Encoding]::ASCII.GetString([byte[]](Get-Content check.webp -Encoding Byte -TotalCount 12))`
   - Lottie parses as JSON: `Get-Content scene.json -Raw -Encoding UTF8 | ConvertFrom-Json | Out-Null` prints nothing on success.
<!-- os:end -->
<!-- os:linux -->
4. **Never trust a silent export.** Read the JSON the command returns, then check the artefact: `file check.png` for dimensions, `file check.gif`/`file check.webp` for the container, and `python3 -c 'import json;json.load(open("scene.json"))'` for Lottie. Treat a zero exit status as insufficient.
<!-- os:end -->
5. **Read the import report.** Opening `.fla`/`.xfl` returns `report`, `skipped`, `kept`, `runs` and `missing_fonts`. Treat reported items as absent; do not assume they survived (`crates/engine/src/cmds_file.rs` `open`).
6. **Keep the native file and its version.** Save `.anicraft` before and after risky exports; exports are derived artefacts. A new document writes envelope version 3, this build opens v1–v4, and a v5 file is refused with `supports 4` (`crates/engine/src/format.rs`). Archive the `.anicraft` with the exported media and the app version that produced it; recovery autosave is a crash aid, not a backup, and it does not keep undo history (`docs/roadmap.md`; ADR 0015).
7. **Update between projects.** The app is early alpha and each release moves commands and formats; finish and archive a project, then update, then re-run step 2 on a copy. When an older install refuses a newer `.anicraft`, open it with the newer app instead of editing the version by hand.
