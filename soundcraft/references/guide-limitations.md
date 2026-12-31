# soundcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

Do not assign these; each is absent or partial:

- **MIDI hardware I/O is incomplete.** Input works (checked on Linux only); there is **no MIDI output**, no MIDI clock/MTC, no MIDI thru to gear, no loop/merge MIDI recording, and no MIDI input on FreeBSD or the web. macOS/Windows input is type-checked, not device-tested.
- **Session interchange is import-only and strict.** AAF import takes external mono/stereo PCM WAV with editable clips/handles; **no AAF/OMF export, no OMF import, no `.ptx`/`.ptf`**. The nearest full-session bridge is `file.import_session_data` between SoundCraft `.scraft` sessions.
- **Audio-interface depth.** Input and output are separate cpal streams; the mix runs in fixed 512-sample blocks; no duplex clock, no I/O matrix, no latency reporting, no record-offset compensation. Choosing a device, rate and buffer works in the desktop app (`ui.audio_device`, `setup.playback_engine`), but the routing/duplex path is the remaining alpha blocker. ASIO is opt-in and unverified in official builds.
- **All playback sources are decoded whole into RAM.** No disk streaming for playback; bounces themselves stream to disk, and takes stream to WAV while recording (continuing in numbered part files).
- **Plug-in limits.** AAX is not hosted. AU editors are not hosted and AUs have no discovery command; embedded CLAP editors open only on Windows and Linux/X11 (macOS missing); VST3 editors open on macOS/Windows/Linux-X11. No external sidechain, no ARA, no out-of-process sandboxing, no multiple editor pages. AudioSuite runs built-in plug-ins only, never hosted ones.
- **No compressed export** (MP3/AAC/M4A/Ogg/Opus) even though those decode on import.
- **Video is decode-only and limited.** No HEVC/AV1/DNxHD/DNxHR decode, no video export or bounce-with-video, no external timecode.
- **No immersive delivery.** No ADM BWF, Dolby Atmos renderer integration or binaural.
- **No control surfaces (HUI/MCU/EUCON) and no external sync (MTC/LTC/video reference).**
- **Localization is partial.** Five selectable languages, but French is ~62 % translated, only the Spanish terminology has had a native-speaker review (pt-BR, fr and zh-Hans have not), and there is no RTL layout or complex-script shaping (Arabic/Hindi/Japanese/Korean are not usable UI languages). zh-Hans engine diagnostics remain English.
- **Preferences is mostly a catalog.** The nine-page window (`crates/ui-egui/src/preferences.rs`) only wires UI Theme, Reduce Visual Effects, Levels of Undo and Sends Default; every other control is a disabled placeholder that says "This preference is not available yet." Language lives in the separate Appearance window.
- **Five menu leaves are deliberate placeholders**: `View > Transport > Ableton Link` (shown "Tempo Sync"), `Track > ARA Plugins > Melodyne` and `Clip > ARA Plugins > Melodyne` ("No ARA plug-ins"), `View > Mix Window Views > HEAT` ("Analog Saturation") and `Options > Activate HEAT` ("Activate Analog Saturation"). They are always disabled and say "Not available yet." (`crates/engine/src/catalog.rs::PLACEHOLDERS`).
- **Session management is thin.** No template browser, no batch rename; the Workspace window is a one-folder file list. Sessions over 256 MiB cannot be opened or saved.
- **Automation is only partly per-sample.** Track/master volume (with trim and VCA) and send pan/mute are per-sample; insert parameters and send levels are read once per block, so their interior breakpoints depend on block size (`docs/gaps.md` G-04).
- **No speech-to-text** (settings only, `setup.transcription_settings`) and **no fidelity harness** against Pro Tools.
- **`.scraftz` does not open on the desktop**; only the browser build opens it.
- **Shortcut collisions exist.** `Cmd+Alt+L` is declared by both `clip.loop` and `edit.move_selection_left`; `command_for` walks the specs in registration order and `edit::specs()` comes before `clip::specs()`, so the key runs Move Edit Left. Trigger Loop by command id. `Space` is handled before the registry, so it plays/stops. Audit any shortcut you rely on against the handler, not the spec table (`crates/engine/src/cmd/edit.rs`, `crates/engine/src/cmd/clip.rs`, `crates/ui-egui/src/shortcuts.rs`).
- **Parity is uneven by area.** The generated report counts 397/512 menu leaves implemented (Window 1/52, AudioSuite 0/28, View 92/112, File 22/30). AudioSuite catalog leaves all map to the single `audiosuite.process` command.
- **Docs lag the code in these places:** `docs/roadmap.md` calls the macOS VST3 entitlement missing although `packaging/macos/entitlements.plist` grants it; `docs/architecture.md` says device selection and a MIDI device layer are absent; `docs/localization-parity.md` says "2 languages shipped" while `Language::ALL` has 5; `docs/gaps.md` G-05's summary row says third-party VST3s are blocked. Trust the code paths cited here, then `soundcraft-cli describe`.
