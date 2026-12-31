# soundcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Keyboard shortcuts

Space play/stop; Shift+Space half-speed; Cmd+Space or F12 record; F1–F4 edit modes; F5–F10 tools (F6+F7 or F7+F8 = Smart Tool, Cmd/Ctrl+7 = Smart Tool, Cmd/Ctrl+6 = Pencil); Enter new memory location; Cmd+= Mix/Edit; Tab to transient; Cmd+Shift+N new tracks; Cmd+S/O/N save/open/new; Cmd+E separate; Cmd+D duplicate; Cmd+U strip silence; Cmd+Z undo; Cmd+Shift+K export clips; Cmd+Alt+B bounce mix; Cmd+P print score; Cmd+1 Transport, Cmd+3 Big Counter, Cmd+4 Automation, Cmd+5 Memory Locations, Cmd+9 Video; Alt+Shift+C track commit; Shift+A bypass a track's inserts; Cmd+Alt+[ / ] waveform zoom (held keys repeat); Cmd+Ctrl+1–5 zoom presets; Cmd+Alt+0–5 clip rating; Cmd+W close window; plain Left/Right centre the Edit window on the edit selection; Delete/Backspace clears the selection when no text field has focus. In Commands Keyboard Focus, single keys edit: N toggles Insertion Follows Playback, B separates, X/C/V cut/copy/paste, Z undo, O/E-adjacent keys move the timeline selection (`crates/ui-egui/src/shortcuts.rs`). Cmd+Alt+L is declared by both `clip.loop` and `edit.move_selection_left`; the keyboard handler resolves the earlier-registered `edit.move_selection_left`, so trigger Clip Loop by id. The in-app **Setup › Keyboard Shortcuts** window (`window.shortcuts`) is the live list.
<!-- os:windows linux -->

Read `Cmd` in this skill as `Ctrl` on this system (`crates/ui-egui/src/shortcuts.rs` `shortcut_label`). Two chord families have no key here: the `Cmd+Ctrl+1` to `Cmd+Ctrl+5` zoom presets (call `view.zoom_preset {"preset": 1}`) and `Cmd+Ctrl+S` search (use the Window menu). `Ctrl+Tab` tabs back, because the desktop takes `Alt+Tab`.
<!-- os:end -->

### Recipes

<!-- os:macos linux -->
```sh
# Headless: demo session → set a level → insert an EQ → bounce → print the session JSON.
soundcraft-cli run --demo \
  --cmd 'mix.volume={"track":"Kick","db":-6}' \
  --cmd 'mix.insert={"track":"Bass","plugin":"eq_7band"}' \
  --bounce mix.wav --inspect

# Discover a build: ids + labels as text, then every detail as JSON.
soundcraft-cli commands bounce
soundcraft-cli commands --json --compact

# Convert to a fresh file; aifc is a write alias, and a BWF source keeps its bext on WAV.
soundcraft-cli convert in.wav out.aifc --bit-depth 24 --rate 48000

# MIDI input: narrow a track to channel 1 of one device, then inspect what arrived.
soundcraft-cli run --demo --cmd 'track.input={"track":"Keys","input":"MIDI:1:Launchkey MK3 MIDI 1"}'
```
<!-- os:end -->

<!-- os:macos -->
```sh
# Live app (where a GUI is allowed): fixed control port, no output device, then drive it.
open -a SoundCraft --args --demo --no-audio --control 7801
```
<!-- os:end -->
<!-- os:linux -->
```sh
# Live app (where a GUI is allowed): fixed control port, no output device, then drive it.
# With the tarball, start "$(dirname "$CLI")/soundcraft" instead.
soundcraft --demo --no-audio --control 7801 &
```
<!-- os:end -->

<!-- os:macos linux -->
```sh
soundcraft-cli app --port 7801 mix.new_bus '{"name":"Verb"}'
soundcraft-cli app --port 7801 mix.send '{"track":"Bass","bus":"Verb","level_db":-12}'
soundcraft-cli app --port 7801 automation.write_range '{"track":"Bass","param":"send_a_pan","start":0,"end":96000,"value":-0.5}'
soundcraft-cli app --port 7801 audio.health '{}'
soundcraft-cli app --port 7801 ui.screenshot '{"path":"shot.png"}'

# Translate the interface while it runs, then bounce a bus.
soundcraft-cli app --port 7801 ui.language '{"language":"es"}'
soundcraft-cli app --port 7801 file.bounce_mix '{"path":"mix.wav","source":"Verb"}'

# Grid that follows the main counter, then a Clips/Markers grid, then back to a note value.
soundcraft-cli run --in song.scraft --cmd 'view.grid={"format":"timecode","follow_main":true}' --save song.scraft
soundcraft-cli run --in song.scraft --cmd 'view.grid={"format":"clips_markers"}'
soundcraft-cli run --in song.scraft --cmd 'view.grid={"value":"1/16"}'

# Named clips from Strip Silence, then preview the ranges without touching the session.
soundcraft-cli run --in song.scraft --cmd 'edit.strip_silence_preview={"tracks":["Vox"]}'
soundcraft-cli run --in song.scraft \
  --cmd 'edit.strip_silence={"tracks":["Vox"],"mode":"strip","name":"VOX","number":1,"zeros":2}' \
  --save song.scraft --inspect

# Give an MCP client a headless DAW confined to two read folders and one output folder.
claude mcp add soundcraft -- soundcraft-cli mcp --demo \
  --automation-read-root ./project --automation-read-root ./samples \
  --automation-write-root ./out
claude mcp remove soundcraft      # undo when the session ends; the session file stays
```
<!-- os:end -->


<!-- os:windows -->
```powershell
# Headless: demo session → set a level → insert an EQ → bounce → print the session JSON.
soundcraft-cli run --demo `
  --cmd 'mix.volume={\"track\":\"Kick\",\"db\":-6}' `
  --cmd 'mix.insert={\"track\":\"Bass\",\"plugin\":\"eq_7band\"}' `
  --bounce mix.wav --inspect

# Discover a build: ids + labels as text, then every detail as JSON.
soundcraft-cli commands bounce
soundcraft-cli commands --json --compact

# Convert to a fresh file; aifc is a write alias, and a BWF source keeps its bext on WAV.
soundcraft-cli convert in.wav out.aifc --bit-depth 24 --rate 48000

# MIDI input: narrow a track to channel 1 of one device, then inspect what arrived.
soundcraft-cli run --demo --cmd 'track.input={\"track\": \"Keys\",\"input\":\"MIDI:1:Launchkey MK3 MIDI 1\"}'

# Live app (where a GUI is allowed): fixed control port, no output device, then drive it.
$gui = Join-Path (Split-Path $cli) 'soundcraft.exe'
Start-Process $gui -ArgumentList '--demo','--no-audio','--control','7801'
soundcraft-cli app --port 7801 mix.new_bus '{\"name\":\"Verb\"}'
soundcraft-cli app --port 7801 mix.send '{\"track\":\"Bass\",\"bus\":\"Verb\",\"level_db\":-12}'
soundcraft-cli app --port 7801 automation.write_range '{\"track\":\"Bass\",\"param\":\"send_a_pan\",\"start\":0,\"end\":96000,\"value\":-0.5}'
soundcraft-cli app --port 7801 audio.health '{}'
soundcraft-cli app --port 7801 ui.screenshot '{\"path\":\"shot.png\"}'

# Translate the interface while it runs, then bounce a bus.
soundcraft-cli app --port 7801 ui.language '{\"language\":\"es\"}'
soundcraft-cli app --port 7801 file.bounce_mix '{\"path\":\"mix.wav\",\"source\":\"Verb\"}'

# Grid that follows the main counter, then a Clips/Markers grid, then back to a note value.
soundcraft-cli run --in song.scraft --cmd 'view.grid={\"format\":\"timecode\",\"follow_main\":true}' --save song.scraft
soundcraft-cli run --in song.scraft --cmd 'view.grid={\"format\":\"clips_markers\"}'
soundcraft-cli run --in song.scraft --cmd 'view.grid={\"value\":\"1/16\"}'

# Named clips from Strip Silence, then preview the ranges without touching the session.
soundcraft-cli run --in song.scraft --cmd 'edit.strip_silence_preview={\"tracks\":[\"Vox\"]}'
soundcraft-cli run --in song.scraft `
  --cmd 'edit.strip_silence={\"tracks\":[\"Vox\"],\"mode\":\"strip\",\"name\":\"VOX\",\"number\":1,\"zeros\":2}' `
  --save song.scraft --inspect

# Give an MCP client a headless DAW confined to two read folders and one output folder.
# The roots must exist. Quote '--' so PowerShell passes it on.
New-Item -ItemType Directory -Force project, samples, out | Out-Null
claude mcp add soundcraft '--' $cli mcp --demo `
  --automation-read-root ./project --automation-read-root ./samples `
  --automation-write-root ./out
claude mcp remove soundcraft      # undo when the session ends; the session file stays
```

Windows PowerShell 5.1 strips plain double quotes from arguments to an `.exe`, so write each one as `\"`. When a JSON value holds a space, also put a space after a colon outside the quotes, as in the MIDI line, or the argument splits. A `soundcraft-cli script` file with one `ID JSON` per line avoids both rules; save it with `Set-Content -Encoding UTF8` (the reader accepts the BOM).
<!-- os:end -->


`mix.insert` takes a built-in id from `engine.plugins` (or a `clap:`/`vst3:`/`au:` id); `mix.send` needs the bus to exist. All positions in these examples are samples.

### Discover the build you are talking to

`soundcraft-cli commands <filter>` lists ids/labels/menu paths; `soundcraft-cli commands --json` or `soundcraft-cli describe ID` prints the authoritative parameter doc; over the control channel use `engine.commands {filter}` and `session.inspect`; over MCP use `list_commands` and `inspect_session`. Labels, menu paths and shortcuts can change between releases — bind to **ids**. Several labels are deliberately different from the ids' historical names (Beat Analysis, Punch Recording, MusicXML, Bit Crusher, Tempo Sync).
