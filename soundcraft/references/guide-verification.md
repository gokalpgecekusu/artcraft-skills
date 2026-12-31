# soundcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

SoundCraft is pre-alpha and its docs lag the code in a few places. Run these in order:

<!-- os:macos -->
1. **Version first.** `soundcraft-cli --version` must print `soundcraft-cli 0.21.0`; with no CLI, `"/Applications/SoundCraft.app/Contents/MacOS/SoundCraft" --version` prints `soundcraft 0.21.0 (macos aarch64)` and `CFBundleShortVersionString` matches. A different version wins over this skill: re-run `soundcraft-cli commands --json` and `describe ID` before trusting any id, count or parameter below, and check that `.scraft` reads `format_version: 1`.
<!-- os:end -->
<!-- os:windows -->
1. **Version first.** `soundcraft-cli --version` must print `soundcraft-cli 0.21.0 (windows x86_64)`. With no CLI on `PATH`, run `& $cli --version` with `$cli` from `Getting the CLI`. A different version wins over this skill: re-run `soundcraft-cli commands --json` and `describe ID` before trusting any id, count or parameter below, and check that `.scraft` reads `format_version: 1`.
<!-- os:end -->
<!-- os:linux -->
1. **Version first.** `soundcraft-cli --version` must print `soundcraft-cli 0.21.0 (linux x86_64)` on x86_64 (the suffix names your platform). With no CLI on `PATH`, run `"$CLI" --version` or the Flatpak command from `Getting the CLI`. A different version wins over this skill: re-run `soundcraft-cli commands --json` and `describe ID` before trusting any id, count or parameter below, and check that `.scraft` reads `format_version: 1`.
<!-- os:end -->
2. **Discover the build before acting.** `soundcraft-cli commands --json --compact` carries the engine ids (485 in this build), `plugins` lists 31, and a running app reports 558 through `engine.commands`; a mismatch means the installed build has drifted from this skill. Bind to ids, not labels.
3. **Round-trip and prove the audio.** `session.new` → one edit → `session.save` in a scratch folder → `session.open` it back → `file.bounce_mix`; confirm the returned `bytes`/`seconds` are plausible, `peak_db`/`lufs`/`true_peak_db` are not silent, and `soundcraft-cli info` re-reads the file (a WAV bounce also shows its `bwf.time_reference`, which must be the timecode position you expect). Export to a fresh path; a hard-link refusal means choose another name, not delete files.
4. **Back up, isolate, and mind the caps.** Copy the whole session folder (`.scraft` + `Audio Files/`), not just the JSON; `Backups/` keeps the newest ten numbered copies. Run agents with `SOUNDCRAFT_CONFIG_DIR` pointing at a fresh folder; recovered autosaves come back with record-arm and input-monitor off, so re-arm explicitly. Keep sessions under 256 MiB — a larger save is refused before any audio is written.
5. **Exercise the lock rules.** If an edit must move every clip, check for locked clips first: Separate/Trim leave them in place, Event Time operations split them.
6. **Prove the audio path and the MIDI claim separately.** Use `audio.health` after playback starts — `late_callbacks` and `xruns` can rise while every command returns success. `ui.inspect` shows `midi_inputs`/`midi_events`, and a take with dropped events is marked incomplete.
<!-- os:macos -->
   Do not claim macOS/Windows MIDI recording from a macOS run.
<!-- os:end -->
<!-- os:windows -->
   MIDI input is untested with a device on Windows: do not claim it works without playing and recording one.
<!-- os:end -->
<!-- os:linux -->
   A Linux run proves nothing about macOS or Windows MIDI recording.
<!-- os:end -->
7. **Inspect, don't guess.** `soundcraft-cli describe ID`, `commands --json` and `engine.commands` give the authoritative schema; `session.audio_health` checks loaded media without touching files.
