# photocraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

PhotoCraft is alpha: verify every artefact, never trust a silent export.

1. **Installed version first.** `--version` must start with `photocraft-cli 0.24.6` followed by build metadata. On any other build the installed app wins: recount the lines of `photocraft-cli commands` (1040 here) and re-check the ids, tool counts and format behaviour you are about to rely on before asserting them.
   <!-- os:macos -->
   Run `"/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli" --version`, then `photocraft-cli commands | wc -l`.
   <!-- os:end -->
   <!-- os:windows -->
   Run `& "$env:LOCALAPPDATA\Programs\ArtCraft\PhotoCraft\photocraft-cli.exe" --version`, then `(photocraft-cli commands).Count`.
   <!-- os:end -->
   <!-- os:linux -->
   Run `photocraft-cli --version`, then `photocraft-cli commands | wc -l`. For a Flatpak install, run `flatpak run --command=photocraft-cli ai.storyteller.photocraft --version`.
   <!-- os:end -->
2. **Round-trip smoke test** in a scratch directory. Create the file:
   <!-- os:macos linux -->
   `photocraft-cli run --new '{"width":64,"height":64,"background":"white"}' --cmd layer.new.layer --out t.pcraft`
   <!-- os:end -->
   <!-- os:windows -->
   `photocraft-cli run --new '{\"width\":64,\"height\":64,\"background\":\"white\"}' --cmd layer.new.layer --out t.pcraft`
   <!-- os:end -->
   Then `photocraft-cli info t.pcraft`, then `photocraft-cli convert t.pcraft t.png` and open the PNG in another viewer. Read each command's JSON line and the stderr; converting a layered `.pcraft` to PNG prints `warning: N layer(s) flattened`.
3. **PDF checks.** `photocraft-cli convert doc.pdf out.pcraft --pdf-dpi 150 --pdf-pages 2-4`, then `photocraft-cli info out.pcraft`: each page is one raster artboard (`rect` on the artboard node plus a `Page N` pixel layer), and a page limit or DPI cap warns. On write, `photocraft-cli convert t.png t.pdf` warns `PDF was saved flattened…` — one page, no layers. An editable import that falls back warns per page; never assume the text is text.
4. **Format expectations.** `.jls` writes (JPEG-LS); `.jp2` writes are refused as `unknown file format: jp2` (read-only), as are `.sgi`, `.ras` and AVIF in official builds. `.jxl` writes, but `photocraft-cli info` on it reports `JPEG XL support isn't included in this build`. An unknown-file-format error means the codec is not compiled in, not that the file is broken.
5. **Counts and surfaces.** `photocraft-cli commands` prints 1040 lines; `photocraft-cli --help` lists the eight subcommands plus `help`; a JSON-RPC `initialize` + `tools/list` piped into `photocraft-cli mcp --headless` (both automation roots set) returns 20 tools, and `resources/list` returns `photocraft://document` and `photocraft://commands`; `photocraft-cli serve` answers `{"id":1,"method":"methods","params":{}}` with the 19 method names.
6. **Read the warnings.** Depth reduction, CMYK→RGB, dropped layers, dropped XMP/DPI and missing fonts print to stderr on `convert`/`run`/`batch` and appear in `info`/`app.save` `warnings`. An export with no warning is the only export you should believe.
7. **Version projects; stay reversible.** Keep the `.pcraft` for lossless re-edits and hand Photoshop the PSD/PSB; keep the original source. Work on copies (`image.duplicate`, or `history.newDocument`), and remember automation saves never fire script events.
