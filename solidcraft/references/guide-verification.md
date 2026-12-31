# solidcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

1. **Print the installed version first**: `solidcraft-cli --version` must print `solidcraft-cli 0.76.0`. If it differs, the installed build wins: run `solidcraft-cli commands` and `commands --schemas` and re-check every count and id below before acting.
   <!-- os:macos -->
   With no `solidcraft-cli` on `PATH`, use the bundle copy: `/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli --version`.
   <!-- os:end -->
   <!-- os:windows -->
   With the MSI install, `solidcraft-cli.exe --version` works; with the downloaded CLI zip, run `& $cli --version`.
   <!-- os:end -->
   <!-- os:linux -->
   With no `solidcraft-cli` on `PATH`, run `"$CLI" --version` or the Flatpak command from `Getting the CLI`.
   <!-- os:end -->
2. **Count the contract**: the registry holds 1,268 commands, and 1,207 of them have both an input and an output schema. `solidcraft-cli commands --id <id>` is the contract for one command; `docs/features.md` is not (it lists 1,004 of 1,268).
   <!-- os:macos linux -->
   `solidcraft-cli commands | jq length` prints `1268`. `solidcraft-cli commands --schemas | jq '[.[] | select(.input != null and .output != null)] | length'` prints `1207`.
   <!-- os:end -->
   <!-- os:windows -->
   `$c = solidcraft-cli.exe commands | Out-String | ConvertFrom-Json; $c.Count` prints `1268`. For the schema count in Windows PowerShell 5.1, use the .NET reader, which keeps keys that differ only in case. It prints `1207`:

   ```powershell
   Add-Type -AssemblyName System.Web.Extensions
   $js = New-Object System.Web.Script.Serialization.JavaScriptSerializer; $js.MaxJsonLength = [int]::MaxValue
   $all = $js.DeserializeObject((solidcraft-cli.exe commands --schemas | Out-String))
   @($all | Where-Object { $null -ne $_['input'] -and $null -ne $_['output'] }).Count
   ```
   <!-- os:end -->
3. **Round-trip a part before trusting the chain**: build a box, `solidcraft-cli eval part.sc`, export it, then `solidcraft-cli eval part.step` (commands below); exact SMLib volume, area and bbox must agree (the box reads 24,000 mm³, 5,200 mm², 6 faces). Save between phases and keep scripts in git; `script part.sc --out rebuild.json` recovers a history you did not keep.
   <!-- os:macos linux -->
   Build: `solidcraft-cli exec solid.box '{"length":40,"width":30,"height":20}' --save part.sc`. Export: `solidcraft-cli exec --in part.sc file.export '{"path":"part.step"}'`.
   <!-- os:end -->
   <!-- os:windows -->
   Build: `solidcraft-cli exec solid.box '{\"length\":40,\"width\":30,\"height\":20}' --save part.sc`. Export: `solidcraft-cli exec --in part.sc file.export '{\"path\":\"part.step\"}'`.
   <!-- os:end -->
4. **Use the shipped rigs**: `solidcraft-cli oracle tests/oracle/01-box` prints `PASS 01-box`; `kernel-cases` runs the kernel regression rig (`--certify=off` to compare unchecked builds). Replay the oracle rather than trusting `docs/oracle.md`: a source checkout holds all 91 case directories.
   <!-- os:macos linux -->
   From the checkout, `solidcraft-cli oracle tests/oracle/*/` runs them all.
   <!-- os:end -->
   <!-- os:windows -->
   From the checkout, `solidcraft-cli oracle (Get-ChildItem tests\oracle -Directory).FullName` runs them all.
   <!-- os:end -->
5. **Never trust a silent export or a silent cut**: `file.export` reports the bytes it wrote — re-open and re-measure. After a Fillet, Chamfer, Shell, Thicken or join, compare the volume with your own number. A cut or hole that leaves the volume unchanged has missed even when it reports success (`skills/solidcraft-modeling/SKILL.md`); a fillet/chamfer failure names its reason, and a weld that built short of what you asked says so — `weld.status`'s `notes` carries `stops_at_gap` (the bead stops at a gap in the joint and is built in `stretches` stretches), `hole_under_toe` and other codes, so a bead in more than one piece is reported, not silently split. `solidcraft-cli check part.sc` runs `drawing.check` on every drawing's sheets (or the one `--drawing ID|NAME` names, and with `--sheet` that sheet only) and exits 1 on findings.
6. **Verify provenance, the export stamp and the format**: `file.verify` (or `doc.open {verify: true}`) reports `unsigned|valid|not_covered|invalid|unsupported` plus `truncated` — treat `not_covered` and `truncated` as "what I measured is not what was signed", and never sign on the user's behalf. After exporting, `file.verify_export {path}` reports `match|changed|not_stamped`; a `changed` file is stale even if it opens. Saves write design format 105 and drawing format 37 (`textconv` shows both); a file from a newer build opens with a warning and keeps what this build cannot read (an older build cannot evaluate namespaced parameter names).
