# deckcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

Alpha software with active auto-updates: the installed build is the truth, and a zero exit code is not proof of a good export.

<!-- os:macos -->
1. **Print the versions and compare with the pin (0.21.0).** `/Applications/DeckCraft.app/Contents/MacOS/DeckCraft --version` must print `deckcraft 0.21.0`, and `/Applications/DeckCraft.app/Contents/MacOS/deckcraft-cli --version` must print `deckcraft-cli 0.21.0`. If the app bundle differs, it wins: re-read ids and counts with the CLI that ships in it. If a `deckcraft-cli` on `PATH` differs, it is CLI drift — use the bundle copy (or install the 0.21.0 CLI) before using `deckcraft-cli commands`/`describe` — and say which version you actually drove.
<!-- os:end -->
<!-- os:linux -->
1. **Print the versions and compare with the pin (0.21.0).** `deckcraft --version` must print `deckcraft 0.21.0`; `command -v deckcraft-cli && deckcraft-cli --version` must print `deckcraft-cli 0.21.0`. If the installed app differs, it wins: re-read ids and counts with a CLI that ships with that app. If only a separate CLI copy differs, it is CLI drift: install the 0.21.0 CLI before using `deckcraft-cli commands`/`describe`, and say which version you actually drove.
<!-- os:end -->
<!-- os:windows -->
1. **Print the versions and compare with the pin (0.21.0).** `& $cli --version`, with `$cli` set as under Getting the CLI, must print `deckcraft-cli 0.21.0`; the CLI installed beside `deckcraft.exe` has the app's version. If the installed app differs, it wins: re-read ids and counts with a CLI that ships with that app. If only a separate CLI copy differs, it is CLI drift: install the 0.21.0 CLI before using `deckcraft-cli commands`/`describe`, and say which version you actually drove.
<!-- os:end -->
<!-- os:macos -->
2. **Round-trip a throwaway deck.** In a temp dir: `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`; `deckcraft-cli info probe.deckcraft`; `deckcraft-cli convert probe.deckcraft probe.pptx`; `deckcraft-cli info probe.pptx` and compare slide count, titles and layouts. Never run destructive tests on the only copy of a deck.
<!-- os:end -->
<!-- os:linux -->
2. **Round-trip a throwaway deck.** In a temp dir: `deckcraft-cli run --cmd 'file.new={}' --cmd 'slide.new={"title":"Probe"}' --save probe.deckcraft`; `deckcraft-cli info probe.deckcraft`; `deckcraft-cli convert probe.deckcraft probe.pptx`; `deckcraft-cli info probe.pptx` and compare slide count, titles and layouts. Never run destructive tests on the only copy of a deck.
<!-- os:end -->
<!-- os:windows -->
2. **Round-trip a throwaway deck.** In a temp dir: `& $cli run --cmd 'file.new={}' --cmd 'slide.new={\"title\":\"Probe\"}' --save probe.deckcraft`; `& $cli info probe.deckcraft`; `& $cli convert probe.deckcraft probe.pptx`; `& $cli info probe.pptx` and compare slide count, titles and layouts. Never run destructive tests on the only copy of a deck.
<!-- os:end -->
3. **Spot-check the surface you will drive.** `deckcraft-cli commands FILTER` and `deckcraft-cli describe ID` show the ids and parameter names the installed CLI really accepts; compare them with the tables here before scripting. UI-only commands and pointer/window control need the running desktop app — begin with `ui.inspect` and never click blind; headless MCP accepts only its documented method subset (`references/commands-and-formats.md`).
4. **Save before every export, then check the artefact.** `file.save` is atomic via a hidden `.saving` sibling; exports are ordinary writes. Check existence and non-zero size, PNG dimensions (and alpha when `transparentBackground` was used), PDF page count and selectable text, `.pptx` reopen plus render, GIF `GIF89a` header/dimensions/frame count, RTF re-open as an outline. Record the command lines and options so a failure is reproducible.
5. **Look at the pixels.** `deckcraft-cli render probe.deckcraft --all out/` (or MCP `render_slide`) and inspect the PNGs. Text overflow, missing fonts, blank SVG/EMF pictures and chart scaling are failures the exit code cannot see.
6. **Open the result in the target app.** If PowerPoint or Keynote is available, open the exported `.pptx` and check for a repair prompt, animations, media and theme fonts; if it is not, state that fidelity is unverified instead of claiming parity. Keep the `.deckcraft` master: it preserves chart payloads and other DeckCraft-only constructs and is the safest thing to reopen after a failure.
