# solidcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
- Launch the GUI: `open -a SolidCraft`.
<!-- os:end -->
<!-- os:windows -->
- Launch the GUI: the Start menu shortcut, or `solidcraft.exe`.
<!-- os:end -->
<!-- os:linux -->
- Launch the GUI: the desktop menu entry or `solidcraft` (deb, rpm), the AppImage file, or `flatpak run io.tangencylabs.solidcraft`.
<!-- os:end -->
- GUI flags: `solidcraft --sample` opens a sample part. App flags (`solidcraft --help`): `--control PORT`, `--theme-file FILE`, `--max-file-size SIZE`, `--safe-mode`, `--read-only`, `--new-instance`, `--view model|sketch|sheet|render|animation`, `--crash-log`, `--open-url`, `--version`, `--help`, plus a positional `design.sc`/`part.step` (`apps/solidcraft/src/lib.rs`).
- First run of the control channel: Preferences ▸ Assistant ▸ Agents through MCP ▸ **Let AI agents connect** (default off). It takes effect immediately, closes/opens the port and rewrites the token file (`crates/ui-egui/src/control_switch.rs`). `--control PORT` and `SOLIDCRAFT_CONTROL_PORT` work regardless of the setting.
- Headless loop:
  ```sh
  solidcraft-cli skill                                    # the built-in agent guides shipped in this build
  solidcraft-cli commands                                 # the registry as JSON (1268 ids)
  solidcraft-cli commands --schemas                       # + each command's input/output schemas
  solidcraft-cli commands --id gear.insert                 # one command's docs and schemas
  solidcraft-cli run examples/bracket.json --out bracket.step
  solidcraft-cli run build.json --save part.sc            # .sc container, format 105
  solidcraft-cli run build.json --save part.scprt         # same content, part-file label
  solidcraft-cli run build.json --save design.json        # plain JSON of the same design
  solidcraft-cli run build.json --param width="3 cm" --out wide.step
  solidcraft-cli run --in part.sc --out part.usdz --purpose distribution   # AR viewer: meshes only, Y up
  solidcraft-cli eval part.sc                             # measurements as JSON (measured_by: smlib)
  solidcraft-cli script part.sc --out rebuild.json        # history as a script
  solidcraft-cli textconv part.sc                         # a container as text, for git diff
  solidcraft-cli export-snapshot part.sc --out snapshot.json
  solidcraft-cli snapshot part.sc --out shot.png --view iso
  solidcraft-cli thumbnail part.sc --out thumb.png        # the preview picture saved in the design
  solidcraft-cli render part.sc --out render.png --samples 64
  solidcraft-cli check part.sc                            # drawing.check per sheet; exit 1 on findings
  solidcraft-cli oracle tests/oracle/01-box               # needs case directories
  solidcraft-cli kernel-cases tests/kernel-cases/continuity/g0-box-edge-crease --certify=off
  solidcraft-cli mcp --headless --in part.sc
  solidcraft-cli mcp --headless --all-tools               # list all 42 tools, not the 11 core ones
  solidcraft-cli mcp --headless --step-mode               # every execute/call/batch adds `delta`
  solidcraft-cli mcp --headless --conjure                 # visual + numeric loop with rollback
  solidcraft-cli mcp --http 127.0.0.1:0 --http-info-file mcp.json
  solidcraft-cli mcp setup                                # register with your client
  ```
  <!-- os:macos linux -->
  One command with inline JSON params: `solidcraft-cli exec solid.box '{"length":40,"width":30,"height":20}' --save box.sc`.
  <!-- os:end -->
  <!-- os:windows -->
  One command with inline JSON params: `solidcraft-cli exec solid.box '{\"length\":40,\"width\":30,\"height\":20}' --save box.sc`. Windows PowerShell 5.1 strips plain double quotes from arguments to an `.exe`, so write each one as `\"`, or put the steps in a `.json` script and use `run`. Save the script as UTF-8 without a BOM, because the reader rejects a BOM: `[IO.File]::WriteAllText("$PWD\build.json", $json)`.
  <!-- os:end -->
  `--out` runs `file.export` (STEP/STL/3MF/OBJ/OSD/USD/3DM/IGES/URDF/JSON by extension); `--save` runs `file.save_as` (container unless the path ends `.json`). `run --purpose interchange|distribution` applies only to an OpenUSD `--out` and is refused with other or no OpenUSD output. `snapshot` takes `--out` (no `-o`, and only a `.png` name) and `--supersample 1|2`. `oracle`/`kernel-cases` refuse with no case directory. `run` accepts a design, STEP (also `.stpZ`/`.step.gz`) or 3MF mesh as `--in` and writes `--out`/`--save`; a failed feature fails the run unless `--allow-errors`. `--fail-on-import-warnings` exits 1 on any input warning before writing, even with `--allow-errors`. A missing sketch font only warns unless you pass `--fail-on-missing-fonts`. `--flat-faces compact`/`--curved-faces chord` set mesh face modes for `run --out`. `--json-out FILE` writes the JSON those commands print, as plain UTF-8 (through an atomic rename for a regular new/target file); `--script-relative` makes a script's own file paths relative to the script. A design saved by another build is rebuilt on the command line; any body that comes out differently is named on stderr and in `rebuilt_differently` of the JSON report (a bare `--results` list has no field — read stderr).
- **Signing** (`file.verify`, `file.gpg_keys`) runs headless; **saving with `sign` does not** — the app's Save signs, GnuPG may ask for a smartcard PIN, and Preferences ▸ Security carries `sign_saved_designs`, `signing_key`, `trusted_signing_keys` and `verify_opened_designs`. Verify a received design with `file.verify` or `doc.open {verify: true}` before trusting its contents, and read a `truncated` chain as "history was cut", never as valid. After exporting a drawing or STEP, `file.verify_export` says whether the file still matches the design it was stamped from.
- Bridged MCP (watch the agent model): turn the control channel on (or `solidcraft --control 7878`), then `solidcraft-cli mcp` finds the running app started last from its token and process files; or `solidcraft-cli mcp --connect 127.0.0.1:7878`. A bridged server starts before the app and retries on the first call. Pass `--allow-path DIR` for the folders a bridged agent may save in.
- Token and discovery files (`<port>.token`, `<port>.pid`, `current.port`) live in the `control/` directory of the data folder (`crates/engine/src/recovery.rs`).
  <!-- os:macos -->
  The data folder is `~/Library/Application Support/SolidCraft`.
  <!-- os:end -->
  <!-- os:windows -->
  The data folder is `%LOCALAPPDATA%\SolidCraft` (`$env:LOCALAPPDATA\SolidCraft` in PowerShell).
  <!-- os:end -->
  <!-- os:linux -->
  The data folder is `$XDG_DATA_HOME/solidcraft`, by default `~/.local/share/solidcraft`. A Flatpak keeps its own data under `~/.var/app/io.tangencylabs.solidcraft`.
  <!-- os:end -->
  `SOLIDCRAFT_CONTROL_DIR` moves it and `SOLIDCRAFT_CONTROL_TOKEN` supplies a known token (at least 32 characters) (`crates/control/src/auth.rs`).
- Generators: install a package folder (id = folder name, `generator.toml` + `.sc`), then `generator.list`, `generator.parse`, `generator.insert` and `component.set_link_parameters`. `generator.check` is the author-side test.
- Split a design when the user asks for parts: `component.save_part {component}` writes `.scprt` and links it; `component.split_all` does every top-level component; `drawing.save_file` writes a `.scdwg`. Linked files are a graph — keep them together. Saving the design to another file (Save As outside Drawing, or Save a Copy) leaves a linked `.scdwg` pointing at the original and puts the drawing in the new file; use `drawing.save_file` to move the drawing into its own file.
- Web: `solidcraft.io/app` runs the same engine in the browser; pages drive it through the API in `docs/browser-api.md`.
