# filmcraft — Working with an AI agent

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Working with an AI agent

Legitimate and effective:

- **Headless round trips** with `filmcraft-cli` (no window, no GUI state): import → edit via `exec`/`run` → `export` → verify. `run script.jsonl` takes one `{"id","params"}` per line and stops at the first failure unless `--keep-going`.
- **Drive the live app** through a tokened `--control <port>` or `filmcraft-cli mcp --bridge`: run commands, inspect `ui.elements` for automation ids, click/drag/type, screenshot, then `edit.undo` if wrong. Pass the token through the environment of both processes.
- **Enumerate before you guess**: never invent command ids, parameter names or shortcuts. `commands`, `describe <id>` and `command_list` are authoritative. A parameter doc that shows `"clips":[id]`/`"clip":id` means you may name targets instead of selecting them.
- **Build a lined script from a screenplay**: `script.importText` (content, not a path) → `script.addTake` per setup → `script.addMark` per shot → `script.setLabel` for scene/page. Inspect with `script.inspect`; the whole item round-trips through `.fcproj` (schema 19).
- **Preview a slip without editing**: `timeline.slipPreview {clip, deltaFrames}` gives the four frames and the clamped offset; apply with `timeline.slip`.
- **Check how an export ran**: read `encoder` and `warnings`, not just `path`. Hardware encoding is requested with `hardwareEncoding: "auto"` but never promised.
- **Use the current labels, expect the old ones**: Color Grading, Video Scopes, Lined Script are displayed; `lumetri.*`, `lumetri`, `PanelKind::LumetriColor`, `Lumetri Presets` and the `Script` panel (variant `PanelKind::Script`) are unchanged ids.
- **Bake a grade for another app**: `lumetri.exportCube {clip?, path, size=33}` returns the `.cube` path and a `leftOut` list.
- **Prepare and convert inputs**: generate test media with ffmpeg (allowed as an external oracle); convert unsupported sources into what FilmCraft reads; hand over Premiere effect presets as `.prfpset`. PSD is usable as a still (flattened composite).
- **Interpret and repair project files**: `.fcproj` is documented JSON with a migration chain and atomic writes. Repair by relinking media through commands, not by editing paths while the app has the project open. If a relink touches an item with Script marks, review and pass `confirmScriptSameFootage: true` (or rebind the take).
- **Expect a relocated project to find its own media**: a project records the saved location beside every relative media/proxy path. You may read `project.saved_media_paths` to see why a file resolved where it did, but do not hand-edit it — stale entries can point at the old file. Repair with `media.relink`/`media.linkMedia`; choose which location wins with `prefs.set {"key":"media.findMedia","value":"relativeFirst"|"savedLocationFirst"}`.
- **Verify exports outside the app**: `ffprobe`/`ffmpeg -i` for streams, duration, frame count, A/V sync; check exit status, `encoder`, `warnings`, `offlineMedia`, and the returned paths. For stills read `path` **and** `lastPath`/`basePath`. For MP3 expect the decoder delay and no gapless metadata.
- **Follow background exports correctly**: local `file.exportMedia` blocks unless `wait:false`; with the bridge, without `wait`, use the returned `poll: "jobs.list"` / `cancel: "jobs.cancel"` hints. Do not pass `wait:false` to a one-shot local CLI process unless you keep it alive.
- **Batch production**: `export.queue.add … start=true wait=true`; `jobs.list` for progress/ETA; `jobs.cancel` to stop. A cancellation removes only this export's files, including numbered stills up to its `lastPath`.
- **Find repeated frames before trimming**: `sequence.duplicateFrames` skips stills, generators, nests, graphics, adjustment layers, frame holds and keyframed Time Remapping, so an empty result is not proof.

Must not attempt:

- Do not assume `.prproj`, Premiere projects, plug-ins, upload destinations, Whisper transcription, MP3 VBR/gapless or DNG raw controls exist. `.prfpset` presets are the only Premiere document FilmCraft reads.
- Do not start the control server without a token, or reuse one token across machines/sessions in a shared file; the listener refuses to start otherwise.
- Do not drive the GUI blind: read `ui.elements`/`ui.inspect` before clicking by id, and screenshot to confirm. A synthetic key chord must carry exactly the modifiers the chord names.
- Do not hand-edit a `.fcproj` to look like a newer schema or copy a `schema_version` forward, and do not expect `videoDisplay` to change stored times.
- Do not start `filmcraft-cli` with the desktop Launcher's `--launch-profile`/`--profile-root`; it exits 2.
- Do not expect the headless MCP server to be sandboxed: there are no confinement flags.
- Do not use Adobe artwork or commit screenshots of other applications when producing documentation assets (repo rule `AGENTS.md` §1).
