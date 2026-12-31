# notecraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

* **Alpha with an unstable folder format**: version 0 can still change, so keep a backup of any
  notebook you care about (`README.md` "Status"; `docs/folder-format.md` §1).
* **Prose lags code in places**: the README's Status block names a version older than
  `Cargo.toml`, and its paragraphs can trail the code; trust `Cargo.toml`, `rust-toolchain.toml`,
  the packaging scripts and the code paths named here.
* **No full OneNote parity**: no `.one` writer, no OneNote export, no live Office objects
  ("Skip"), no add-ins/AI integrations, no live co-authoring (`docs/feature-parity.md`).
* **Import gaps**: password-protected OneNote sections are not imported; page dates are not
  carried; tags are lost for sections that also contain pictures, files or ink; ink comes over as
  strokes, but its boxes line up only when OneNote's boxes hold all of the page's blocks, and a
  very full page loses strokes from the end. For Obsidian, note properties (front matter,
  including tags and aliases), links to a heading or block inside a page (they go to the page),
  note embeds (they become links), canvases and the vault's attachment-folder setting are not
  carried (`docs/gaps.md` "Import is not finished").
* **Editing edges**: a page whose markup the writer cannot reproduce opens **read-only**; a
  horizontal rule is only moved or deleted with the blocks around it; some
  selections that cross lines or markup are refused rather than changed. Tab does not indent a
  plain paragraph; only list items indent (`docs/gaps.md`).
* **Inline calculator is partial**: ordinary paragraphs only; no units, percent of a number, or
  hours; the answer is plain text and does not follow later edits to its sum, and there is no
  engine command for it (`docs/feature-parity.md`; `crates/math/src/calc.rs`).
* **Typography**: egui bundles no bold or italic face (colour/slant stands in); installed-font
  family selection is in progress, bold/italic faces are not loaded, and Add Font does not
  register fonts with Windows (`docs/gaps.md`).
* **Bold/italic/underline/subscript states are partial**: some selections across lines or markup
  are refused and reported instead of changed (`docs/gaps.md`).
* **Maths and diagrams are young**: TeX is a KaTeX-compatible subset (no packages, `\ce`, TikZ or
  visual formula editor); formulas past 4000 characters or nested deeper than 40 braces/environments,
  or defining macros, go to the fallback subset engine, which past 4000 characters or 48 levels
  cuts the drawing with a trailing ellipsis while keeping the stored source (`crates/math/src/tex.rs`,
  `parse.rs`); Mermaid is a pinned young renderer, refuses graphs over 150 lines, and offers no
  zoom, pan or "save diagram as picture" (`docs/gaps.md`).
* **RTL is partial**: Arabic/Hebrew/Persian/Urdu render and a mixed line follows the Unicode
  algorithm, but the window is not mirrored, the direction isolates the Run buttons write are
  kept in the page and not yet honoured when it is drawn, a right-to-left title shows its words
  backwards while it is being typed in, and sorting by Arabic collation is not built
  (`docs/gaps.md` "Right-to-left text works").
* **Spelling/thesaurus**: the Windows checker on Windows, Hunspell dictionaries elsewhere (the
  system's folders, LibreOffice's on Windows, and the person's own `dictionaries` folder), plus
  one dictionary built in — Brazilian Portuguese, used when no other pt-BR checker is found. No
  grammar, no macOS/Android system checker, no thesaurus from the operating system
  (`docs/gaps.md`; `crates/proofing/src/lib.rs`, `assets/dictionaries/pt_BR.aff`).
* **Voice/captions are unproven on hardware**: dictation needs the voice feature — the desktop
  packages carry it, a plain `cargo build` does not — plus a local whisper model; live captions
  are microphone-only (no system audio); device acceptance is unverified (`docs/gaps.md`,
  `docs/how-to/dictate.md`).
* **Android is emulator-tested only**: no physical phone/pen signoff; its own folder browser
  replaces Android pickers; save dialogs are missing; the APK is signed with the release key when
  the build has the keystore secrets, otherwise with a per-build key that cannot update another
  nightly in place (`docs/gaps.md` "Android"; `.github/workflows/packaging.yml`).
* **Browser demo storage is session-only**; reloading or closing the tab discards files
  (`docs/gaps.md` "Browser demo storage").
* **Control on an undrawn window is partial**: a minimized or undrawn window answers
  `engine.commands`, `engine.execute`, `ui.inspect`, `ui.open` and `ui.dialog.close`; clicks, keys,
  screenshots, `app.quit` and the two commands that open a window wait until it is shown (checked
  on KWin 5.27 Wayland; X11, Windows and macOS not tested; `docs/gaps.md`).
* **No online accounts**: File > Account keeps only a local author name for change attribution;
  no sync service, share sheet or automatic mail attachment (`docs/gaps.md`, `README.md`).
* **Section passwords**: locking covers the native app; the browser build and old disk blocks are
  not covered (`docs/feature-parity.md`).
<!-- os:macos -->
* **Signing**: Windows and Linux files are **not signed**, so SmartScreen may warn. macOS DMGs
  and CLI zips carry a Developer ID signature only when the build has the project's Apple secrets,
  and then the DMG is also sent for notarization. Otherwise they are signed ad hoc. If macOS
  refuses the first open, use System Settings > Privacy & Security > Open Anyway
  (`.github/workflows/nightly-release.yml`, `packaging/OSX/package.sh` `sign`).
<!-- os:end -->
<!-- os:linux -->
* **Signing**: the Linux files are **not code-signed** (`.github/workflows/nightly-release.yml`). Check
  every download against `SHA256SUMS.txt`. The release also ships a GPG signature for that list,
  `SHA256SUMS.txt.asc`, and its key, `notecraft-linux-signing.public.asc`.
<!-- os:end -->
<!-- os:windows -->
* **Signing**: the Windows files are **not signed**, so SmartScreen may warn
  (`.github/workflows/nightly-release.yml`). Tell the user about the warning; do not work around it.
<!-- os:end -->
