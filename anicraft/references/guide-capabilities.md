# anicraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Capabilities

**Command engine and automation surface**

* **406 engine commands in 42 namespaces**, each with id, label, menu path, optional shortcut, parameter documentation and a `mutates` flag (`crates/engine/src/lib.rs` `commands()`). 65 carry default shortcuts; 270 mutate the document. Menus and the command palette are generated from the registry; the shortcut editor adds the tool and view key tables (`src/keymap.rs`, `src/app.rs`).
* **Undo/redo** with structural sharing (`crates/engine/src/history.rs`); **tiered confirmations** enforced in the engine, so agents and scripts hit the same guard: irreversible actions refuse until params carry `"confirm": true` (`crates/engine/src/confirm.rs`, `docs/adr/0004-destructive-actions.md`).
* **`anicraft-cli`** — 17 headless subcommands: `info`, `fla-dump`, `render`, `render-seq`, `gif`, `apng`, `webp`, `export`, `formats`, `commands`, `run`, `exec`, `new`, `guide`, `bench`, `serve`, `mcp`, plus `help`/`--version` (`crates/cli/src/args.rs` `Command`). `export` also drives exporter plug-ins by id; `formats` lists every one.
* **MCP server** (`anicraft-cli mcp`) — stdio JSON-RPC with **5 tools** (`anicraft_commands`, `anicraft_run`, `anicraft_run_script`, `anicraft_document`, `anicraft_render`) over protocol revisions **2025-06-18, 2025-03-26 and 2024-11-05** (`crates/cli/src/mcp.rs`). `anicraft_render` returns an actual PNG image, not a path. On the installed build `mcp` refuses to start without `--automation-read-root` and `--automation-write-root`; `--bridge <port>` drives a window started with `anicraft --control <port>`.
* **JSON-lines channel** (`anicraft-cli serve`) — `{"id","cmd","params"}` in, `{"id","ok","result","revision","frame"}` out; `{"cmd":"quit"}` ends it (`crates/cli/src/lib.rs` `handle_request`, `serve`).
* **WebAssembly plug-ins** — sandboxed `wasmi` host, ABI v1, one atomic undo step per run, `plugin.install/list/run/remove/reload` (`crates/plugins/`, `crates/engine/src/cmds_plugin.rs`, `docs/plugins.md`; ADR 0017).

**Stage, drawing and timeline**

* Stage with scenes, layers, layer folders, guide/motion-guide/mask layers, keyframes, classic tweens, shape tweens, motion tweens with a Motion Editor, 8 easing presets, the Classic slider and arbitrary cubic-Bézier ease, motion paths and shape hints (`crates/doc/src/lib.rs`, `eval.rs`, `motion.rs`, `easing.rs`, `hints.rs`; `crates/engine/src/cmds_timeline.rs`, `cmds_frames.rs`, `cmds_motion.rs`, `cmds_hints.rs`).
* Onion skinning, Edit Multiple Frames, multi-frame selection/cut/copy/paste across layers (`src/onion.rs`, `crates/engine/src/multi.rs`, `cmds_timeline.rs`; ADRs 0047, 0051).
* Pen, Subselection, Pencil, rectangle/oval/polystar/line, Object Drawing, merge drawing, Paint Bucket, Ink Bottle, Brush, Eraser, Eyedropper, variable-width strokes, and static/dynamic/input text fields with per-character styles and text on a path (`crates/engine/src/cmds_draw.rs`, `cmds_path.rs`, `cmds_raw*.rs`, `cmds_brush.rs`, `cmds_erase.rs`, `cmds_paint.rs`, `cmds_width.rs`, `cmds_text.rs`; `crates/geom/src/`).
* Symbols and instances — graphic, movie clip and button; nested timelines; 9-slice scaling; filters; blend modes; colour effects; library folders, rename, duplicate, swap, use counts, unused-item cleanup, preview and search (`crates/doc/src/nine_slice.rs`, `filter.rs`, `color_effect.rs`, `library.rs`; `crates/engine/src/cmds_library.rs`; `src/library.rs`).
* Bones with inverse kinematics, shape armatures with point binding and painted weights, and a camera layer with per-layer depth plus pan/zoom/rotate/tint (`crates/doc/src/armature.rs`, `camera.rs`; `crates/engine/src/cmds_bone.rs`, `cmds_camera.rs`, `layer.set_depth`).
* Sound — WAV (own reader), Ogg Vorbis and MP3 import, waveforms, per-frame envelopes, layer volume/mute, sounds inside symbols, button-state sounds, WAV export (`crates/audio/`, `crates/doc/src/sound.rs`, `crates/engine/src/cmds_sound.rs`).
* Interactivity — timeline actions, kept frame scripts, a bounded ActionScript 3 subset that runs, a pure player, Test Movie and HTML canvas export (`crates/actions/`, `crates/doc/src/player.rs`, `crates/engine/src/cmds_actions.rs`, `cmds_script.rs`, `src/test_movie.rs`; ADRs 0024, 0028, 0052).

**Files and interchange**

* **Native `.anicraft`**: JSON envelope, current max format **v4** — a fresh document saves as version 3, v1–v4 open, and newer files are refused (`file version 5 is newer than this AniCraft (supports 4)`; the envelope is shared with craft-libs — `craft_anicraft_format`, `crates/engine/src/format.rs`).
* **Opens Animate documents**: `.fla` archives and `.xfl` folders, including ZIP64 `.fla` layouts and a hardened zip reader (`crates/xfl/`, `crates/engine/src/cmds_file.rs` `is_animate`/`open`; ADRs 0009, 0054). Imported documents are **untitled**, so Save cannot overwrite the Animate file.
* **Imports to the stage**: SVG drawings, PNG/JPEG images, and WAV/Ogg/MP3 sounds (`file.import`; `crates/svg/`, `crates/engine/src/cmds_file.rs`, `cmds_sound.rs`, `cmds_drop.rs` for drops).
* **Exports**: PNG frame, PNG sequence, SVG frame, animated GIF, **animated PNG and animated WebP**, sprite sheet PNG + JSON frame map, Lottie JSON (with keyframes and Bézier eases), self-contained HTML canvas page (with Subtract/Invert filter support), MP4/WebM through the user's ffmpeg, and WAV audio (`crates/engine/src/cmds_file.rs` `file.export_*`).
* **Publish**: **11 formats** (HTML, GIF, APNG, WebP, video, Lottie, sprite sheet, PNG sequence, PNG, SVG, audio) driven by settings stored in the document — in the app a background run with progress and cancel, headless one report (`crates/doc/src/publish.rs` `PublishFormat::ALL`, `crates/engine/src/publish.rs`, `src/publish_panel.rs`; ADR 0060).
* **Find and Replace** over text, fonts, colours, symbols, sounds and bitmaps, plus the **Movie Explorer** (`crates/engine/src/find.rs`, `explorer.rs`; `find.search/replace/goto`, `explorer.tree`).
* **Crash-recovery autosave** and recovery restore/discard (`crates/engine/src/recovery.rs`, `src/autosave.rs`; ADR 0015), built-in and user templates (`file.templates`, `file.new_from_template`), desktop drops, Open Recent and a start screen (`src/drop.rs`, `src/recent.rs`, `src/start.rs`; ADR 0059).

**Platform notes**

* GPU stage is the **default** stage renderer in default builds with an automatic CPU fallback; exports always use the CPU oracle (`Cargo.toml` default features `gpu-stage`, `sound-output`; ADRs 0019, 0032).
* macOS shows ⌘ for the registry's `Ctrl+…` shortcuts and has an app menu with a unified title bar; Windows/Linux use Ctrl (`src/platform.rs`, ADR 0006).
* Browser build: the same program for `wasm32-unknown-unknown`, WebGL2, CPU stage, downloads for save/export (`scripts/build-web.sh`, `src/web.rs`, `docs/web.md`; ADR 0036).
