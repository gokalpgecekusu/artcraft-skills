# filmcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

FilmCraft is alpha and estimates itself "~56% ready for real work". Assume a step can silently produce a
wrong-but-valid file.

1. **Installed version first.**
   <!-- os:macos -->
   `"/Applications/FilmCraft.app/Contents/MacOS/FilmCraft" --version` must
   print `filmcraft 0.21.1` (the executable name is `CFBundleExecutable`; on a normal install it is
   `FilmCraft`). The CLI is not in the bundle; find it with `command -v filmcraft-cli`.
   <!-- os:end -->
   <!-- os:windows -->
   `(Get-Item "<folder>\filmcraft.exe").VersionInfo.ProductVersion` must read `0.21.1`, and
   `filmcraft-cli --version` must print `filmcraft-cli 0.21.1`.
   <!-- os:end -->
   <!-- os:linux -->
   `filmcraft --version` must print `filmcraft 0.21.1`, and `filmcraft-cli --version` must print
   `filmcraft-cli 0.21.1`.
   <!-- os:end -->
   If it prints another version, the installed app wins: run `filmcraft-cli commands --json`
   and recount the control
   methods and MCP tools before trusting this skill's ids or numbers, then note the build you tested.
2. **Throwaway round trip.** New project → import one clip → place it → export → `ffprobe` the output →
   reopen the project in a second process and compare `inspect`. Headless: `filmcraft-cli --project
   scratch.fcproj --save import clip.mov`, an edit through `exec`/`run`, then `export out.mp4 --preset …`;
   the same steps in the GUI are GUI-only (File ▸ Import, drag to timeline, File ▸ Export ▸ Media…).
3. **Never trust a silent export.** Read the exit status, the result's `encoder` (`"NVENC"`,
   `"VideoToolbox"` or `"software"`), its `warnings`, the `offlineMedia` list and the paths it names; for
   stills read `path`, `lastPath` and `basePath`; for MP3 expect the encoder delay and no gapless tag. The
   CLI prints export warnings on stderr. Auto-save and the recovery journal are safety nets, not backups —
   `file.saveAs` / `file.saveCopy` before risky operations.
4. **Read the output as media, not as a file.** `ffprobe -show_streams -show_format out.mp4` (external
   oracle): check duration, frame count, frame rate, audio channels, a couple of decoded frames and the
   pix_fmt/profile actually written — a 10-bit H.264 delivery must not come back 8-bit.
5. **Test schema and relocation.** A project is schema **19**; a newer build's file is refused by an older
   one, and a pre-v19 build refuses Script items rather than opening them. Copy a saved `.fcproj` alone
   into an empty folder and `filmcraft-cli --project copy.fcproj inspect project`: a file saved by this
   build reports no missing media and resolves to the saved location, while a v0.21.0 file is offline by
   design and needs Link Media once. The saved-media-path field is optional and adds no schema version,
   so a v0.21.1 file still opens in v0.21.0 and loses only the fallback; update the app only between
   projects. `media.findMedia` decides which location wins when both exist.
6. **Check the display format before comparing timecodes.** Feet + Frames shows `F+FF` while commands take
   ticks, seconds, frames or timecode; read `sequence.inspect` first. When a parity doc or the README
   disagrees with the code (README "26" blend modes, roadmap "24" presets), the code wins.
