# lightcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

**Drive it — the three supported routes**

1. One-shot CLI (best for batch work, no session state):
   <!-- os:macos linux -->
   ```sh
   lightcraft-cli run --import ./shoot develop.set control=light.exposure value=0.7 \
       develop.auto app.export dir=out longEdge=2048 colorSpace=displayP3 subfolder='{date}/{album}'
   lightcraft-cli run --library ./lib library.select ids=[3] develop.get
   lightcraft-cli run --demo --script steps.jsonl --keep-going    # JSON lines; stdin works too
   lightcraft-cli run --connect 127.0.0.1:7980 ui.set view=detail ui.screenshot path=ui.png
   lightcraft-cli render in.dng -o out.jpg --set light.exposure=0.5 --size 2048 --quality 92
   lightcraft-cli merge hdr-batch ./brackets                      # every bracket set in the folder
   ```
   <!-- os:end -->
   <!-- os:windows -->
   ```powershell
   lightcraft-cli run --import .\shoot develop.set control=light.exposure value=0.7 develop.auto app.export dir=out longEdge=2048 colorSpace=displayP3 subfolder='{date}/{album}'
   lightcraft-cli run --library .\lib library.select ids=[3] develop.get
   lightcraft-cli run --demo --script steps.jsonl --keep-going    # JSON lines; stdin works too
   lightcraft-cli run --connect 127.0.0.1:7980 ui.set view=detail ui.screenshot path=ui.png
   lightcraft-cli render in.dng -o out.jpg --set light.exposure=0.5 --size 2048 --quality 92
   lightcraft-cli merge hdr-batch .\brackets                      # every bracket set in the folder
   ```

   Windows PowerShell 5.1 strips plain double quotes from arguments to an `.exe`. Put JSON values that need quotes in a `--script` file.
   <!-- os:end -->
   One JSON line per command (`{command, ok, result|error, ms}`); non-zero exit on failure (and on a result carrying `notSaved`); a bare word starts the next command, `key=value` values parse as JSON when they can (`docs/mcp.md` "One-shot commands").
2. Control channel (best for interacting with a live UI):
   ```json
   {"id":1,"method":"engine.execute","params":{"command":"develop.set","params":{"values":{"light.highlights":-45}}}}
   {"id":2,"method":"ui.dropFiles","params":{"paths":["./shoot"]}}
   ```
   Discover identifiers with `engine.commands`, `develop.controls`, `ui.widgets`; never hard-code translated labels or widget positions. Group slider bursts in `develop.beginInteraction` / `develop.endInteraction`, and pass the returned `interaction` serial on follow-up calls. Use `ui.menu.invoke` with the command id when testing menu shortcuts. Automation cannot change the Edit In program: `ui.set` refuses `settings.externalEditor` and `settings.photocraftPath`, and typing or pasting into those fields is refused or taken back (`docs/control-protocol.md` "Methods").
   <!-- os:macos -->
   On macOS `ui.key` injects egui events and does **not** synthesize Cocoa menu accelerators.
   <!-- os:end -->
3. MCP (`lightcraft-cli mcp`): 16 helper tools headless (27 with a window) — `command_list`, `command_run`, `command_batch`, `import`, `export`, `agent_folders` and the rest — 7 resources, and one generated `cmd_*` tool per command only with `--command-tools` (503 tools headless). In connect mode the UI tools are added; in headless mode they return an error explaining how to start the app (`docs/mcp.md`).
   <!-- os:windows -->
   In an MCP client config, set `command` to the full path of `lightcraft-cli.exe` and `args` to `["mcp"]`, because nothing is on `PATH`. Double each backslash inside JSON.
   <!-- os:end -->
   <!-- os:linux -->
   In an MCP client config, set `command` to the CLI's absolute path (`/usr/bin/lightcraft-cli` for the deb and rpm) and `args` to `["mcp"]`. For a Flatpak install, set `command` to `flatpak` and `args` to `["run", "--command=lightcraft-cli", "ai.storyteller.lightcraft", "mcp"]`.
   <!-- os:end -->

**Look at the result.** Any UI work must be verified visually: `lightcraft-cli snapshot --demo --script tour.jsonl -o out.png` or `{"method":"ui.screenshot","params":{"path":"a.png","headless":true}}`. Before capturing, poll `ui.inspect` until the expected `loupe.photo` is active, `loupe.source` is `render` or `cached`, `loupe.pending` is false and the render queues are empty — or `loupe.failed` is set (`docs/control-protocol.md` "Before capturing a finished Detail view").
