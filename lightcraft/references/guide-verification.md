# lightcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

LightCraft is alpha; its library is crash-safe but its output is not self-checking. For every non-trivial task:

1. **Check the installed version first.** Compare it with the pin at the top.
   <!-- os:macos -->
   Run `command -v lightcraft-cli && lightcraft-cli --version`. With no CLI on `PATH`, use `/Applications/LightCraft.app/Contents/MacOS/lightcraft-cli --version` (the bundle carries one) or `"/Applications/LightCraft.app/Contents/MacOS/LightCraft" --version` for the app itself.
   <!-- os:end -->
   <!-- os:windows -->
   Run `& "$env:LOCALAPPDATA\Programs\ArtCraft\LightCraft\lightcraft-cli.exe" --version` (all-users install: `$env:ProgramFiles\ArtCraft\LightCraft\`). The app and that CLI come from the same installer.
   <!-- os:end -->
   <!-- os:linux -->
   Run `command -v lightcraft-cli && lightcraft-cli --version`, and `lightcraft --version` for the app itself. For a Flatpak install, run `flatpak run --command=lightcraft-cli ai.storyteller.lightcraft --version`.
   <!-- os:end -->
   If they differ, the installed build wins: re-read ids and counts from `engine.commands` and `lightcraft-cli commands` before acting, and keep app and CLI on the same release.
2. **Throwaway round-trip first.** Make a scratch library (`--library` pointed at a fresh folder, or `lightcraft-cli run --demo`), import one file, change one slider, export, then reopen the export in LightCraft (GUI) or any other viewer and confirm dimensions and pixels. Only then run the real batch. Use `--memory` when you only want to experiment (`apps/lightcraft/src/main.rs`). Re-run this after an app update — rendering can change (21 process versions: V1–V8, V10, V13–V19, V22, V23, V24, V26, V28).
3. **Never trust a silent export.** `app.export` reports per-file `{path, width, height, bytes, sidecars}` and can report `gpuFallback`, `quality`, `locationRemoved`, `warning` (an empty `{album}`), `backups`/`backupFailed`, and failed photos as `files` entries `{photo, file, error}`; a size/resolution mismatch or a zero-byte file is the failure you would otherwise miss, so read the file back. `original` also writes an XMP sidecar; AVIF carries none (`crates/engine/src/export.rs`).
4. **Check the render, not just the command.** `ok: true` means the command ran (a result with `notSaved` means the edit is in memory but the catalog write failed and will be retried). Poll `ui.inspect` for `loupe.pending == false` (or `loupe.failed`), then capture with `ui.screenshot {"headless": true}` in a running app (GUI-only for a window) or `lightcraft-cli snapshot --demo --script tour.jsonl -o out.png` headless.
5. **Count the surface you rely on.** Expect **487** headless commands and **159** named controls.
   <!-- os:macos linux -->
   Run `lightcraft-cli commands --json | jq length` and `lightcraft-cli controls --json | jq length`.
   <!-- os:end -->
   <!-- os:windows -->
   Run `$c = lightcraft-cli commands --json | Out-String | ConvertFrom-Json; $c.Count`, then the same with `controls --json`.
   <!-- os:end -->
   Count the 10 indexed specs separately. A connected window reports **782** command rows (295 UI-only). With no CLI, the registries answer through `engine.commands` or MCP `command_list`.
6. **Back up, then mind the format direction.** Copy the whole library folder (including `prefs.json` if present) before bulk work — the catalog is an append-only log, so a copy is a complete restore point, and there is **no in-app backup command** (`file.backupLibrary` is wired only where the platform supplies a backup service). A library this build has opened is at catalog format 30 and older builds refuse it safely; on desktop the upgrade keeps `catalog.snap.v<old-format>-<seq>`/`catalog.log.v<old-format>-<seq>` copies as the way back; the browser keeps none (`docs/catalog-persistence.md`).
7. **Respect the single writer and the control port.** Any `--library` headless run fails while the desktop app holds that library; reserve it, or drive the open app with `--connect`. Expect a recheck to change appearance: a newer library rechecks preview-only raws and ORFs; a supported ORF now renders from sensor pixels (rebuilt smart previews may be needed), while preview-only raws still use the camera JPEG (`docs/orf-compression.md`). The control port has no authentication — enable it only on loopback, for the task at hand.
