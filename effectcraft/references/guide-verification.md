# effectcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

Alpha software: verify artifacts, not claims. Run this for every delegated task.

1. **Installed version first.** `effectcraft-cli --version` must print `effectcraft-cli 0.27.0`.
   `effectcraft-cli info` repeats it beside the mode and counts.
   <!-- os:macos -->
   No `effectcraft-cli` on `PATH` or in the app means it is not installed: install the matching release
   zip. The app's own version is in `Info.plist` (`CFBundleShortVersionString`).
   <!-- os:end -->
   <!-- os:windows -->
   On Windows run `& "<folder>\effectcraft-cli.exe" --version`. No `effectcraft-cli` on `PATH` or in the app
   folder means it is not installed: install the matching release zip. The app's own version is
   `(Get-Item "<folder>\effectcraft.exe").VersionInfo.ProductVersion`.
   <!-- os:end -->
   <!-- os:linux -->
   No `effectcraft-cli` on `PATH`, in the Flatpak or in an unpacked tarball means it is not installed: unpack
   the matching release tarball. The app's own version is `effectcraft --version`.
   <!-- os:end -->
   Reading the app version does not open the window. Never substitute another build. If the CLI prints a different version, the installed app wins: run
   `effectcraft-cli commands --json` and re-check every id, tool and method against the tables above before
   acting, because this file's counts belong to the pinned build.
2. **Copy, then round-trip in a fresh process.** Work on a scratch `.ecproj` (`--save-as` or Save a
   Copy), never the only copy; new → comp/layers/keyframes/effects → save → reopen via
   `info --project` → render a `render-frame` PNG and a short movie.
3. **Check both artifacts.** The still at a known time and the final MP4/MOV/sequence: confirm
   dimensions, duration, audio and alpha; `render` exits 1 if any queued item failed, and `--json`
   carries `timing`/`timingSummary`.
4. **Check the span and format constraints.** Queued items default to **Work Area**, CLI `render` to
   the whole comp unless `--work-area`; H.264/HEVC even dimensions; ProRes 4444 for alpha; WebM VP9
   for VP9 alpha; WAV/AIFF 16-bit PCM; EXR defaults to ZIP at 32-bit float, and a lossy method must
   be named deliberately.
5. **After Effects interchange.** `file.importAep` with `dryRun: true` first, then a real import,
   render one frame of each imported comp, and finally `file.exportAep {dryRun: true}` to see what
   the writer would drop. A clean report is not a render match.
6. **PhotoCraft.** Import the same `.pcraft` as Footage and as Composition, render one frame of each
   and compare — differences are expected where effects, masks or profiles were reported. Confirm
   the `.pcraft` is still reachable if the composition imported.
7. **Interchange and Lottie.** Inspect warnings/missing/prerendered, then re-import the result.
8. **Keep the repro and report.** If a step fails, export `journal.export` (or the crash file) and
   replay it before changing anything; report the exact command, version, file and observed result.
   Fidelity differences against After Effects are expected and are the most useful report.
