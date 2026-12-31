# anicraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

* **Early alpha.** `README.md` says it is "not yet for production animation work"; the roadmap's milestones M2–M8 are still in progress (`docs/roadmap.md`). Do not treat it as a finished Animate replacement.
* **One document per window.** No tabs and no multi-document open; opening another file replaces the current one after the unsaved-changes guard (`docs/roadmap.md`; `docs/adr/0059-files-from-the-desktop-recent-files-and-start-screen.md`).
* **No SWF.** There is no SWF import or export and SWF bytecode is not planned (`docs/roadmap.md` M6 row); `docs/requirements.md` mentions SWF only as an optional idea. Use PNG/SVG/GIF/Lottie/HTML/video instead.
* **ActionScript is a subset.** Variables, expressions, `if`, `for`/`while`/`do`, functions and property reads run; arrays, objects, `switch`, `for in`/`for each`, `new`, closures and `try`/`throw` are refused with a located message (`crates/actions/src/as3/lower.rs`; ADR 0052). The full language, the `flash.*` API and SWF bytecode are not planned.
* **XFL/FLA import is not full fidelity.** XFL sound/video items, self-extracting and top-folder `.fla` archives are supported; motion-tween import (`motionObjectXML`), armatures, camera, per-character text styles, and sounds stored only in Animate's private format are still refused or reported (`docs/roadmap.md` M4 row; ADR 0016 and 0054 "Not yet").
* **Motion tweens are still a slice.** Ease presets, custom multi-segment eases, saved eases, Motion-Editor retiming and Split/Join Motion are supported; dragging keys in time, 3D transform, Lottie property curves and XFL motion-tween import are still missing (`docs/adr/0016-motion-tweens.md`).
* **Video needs ffmpeg.** MP4/WebM export streams frames to a user-supplied `ffmpeg` (parameter, `ANICRAFT_FFMPEG`, or `PATH`); no encoder is bundled (`file.export_video` params; `docs/legal/compliance.md`).
* **Export gaps.** Lottie drops bitmap fills, keeps only the innermost nested mask, flattens group fades and reports stretched radial gradients; HTML canvas scales 9-sliced symbols as a whole instead of slicing them (`docs/roadmap.md` Files and Library rows; ADR 0055 "Not yet").
* **Exports are CPU-rendered.** The GPU stage accelerates the editor only; do not promise GPU-speed batch renders (`Cargo.toml` feature comments; ADR 0019).
* **Browser build is partial.** No editor sound, no GPU stage/WebGPU, no video export, no plug-in installs, no zipped PNG sequence, no IndexedDB/threads, and it is not hosted or browser-tested (`docs/web.md`; `docs/roadmap.md` Platforms row).
* **No shipped translations.** The shell is fully keyed for translation and has a pseudo-locale, and 35 locale codes are marked ready, but craft-i18n has no AniCraft catalog yet, so the UI is English (`src/i18n/mod.rs`, `build.rs`, `docs/localisation.md`).
* **Accessibility is a first pass.** AccessKit names and roles, panel focus keys, high-contrast theme and 75–200 % scaling exist; stage elements/frames are not exposed individually, there is no keyboard menu bar, and no OS contrast following (`src/a11y.rs`, `docs/accessibility.md`; ADR 0022).
* **Smaller gaps** (each in `docs/roadmap.md`): no shared libraries or cross-document library import; no exact desktop drop position (winit limitation); no Import of `PublishSettings.xml`; no publishing outside the document's folder; no PDF export; no persistence of undo history in recovery; runtime armatures and XFL camera import are missing.
* **Packaging caveat.** The macOS bundle exists, but `README.md` still says the app was "verified on Windows so far" and `docs/roadmap.md` lists macOS/Linux CI runners as missing. Test your platform rather than assuming parity.
