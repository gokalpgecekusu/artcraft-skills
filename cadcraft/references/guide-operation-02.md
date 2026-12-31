# cadcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

**Headless CLI (what an agent will use most).**
<!-- os:macos linux -->
```sh
cadcraft-cli info drawing.dxf                       # JSON summary: counts, extents, layers, styles, skipped, readNotes…
cadcraft-cli convert drawing.dxf out.svg            # dxf|dwg|dwt|svg|png|pdf; PNG is 2400×1600
cadcraft-cli convert plan.pdf plan.dxf              # a PDF's first page becomes editable geometry
cadcraft-cli convert drawing.dwg detail.png --window 0,0,20000,15000   # frame a rectangle
cadcraft-cli run --sample --script 'CIRCLE 22,3 1\n' --save out.dxf --export out.png
cadcraft-cli run drawing.dxf --script-file setup.scr --save out.dxf
cadcraft-cli run drawing.dxf --cmd 'circle {"center":[10,10],"radius":4}' --cmd 'zoom {"mode":"extents"}' --export sel.png
cadcraft-cli run drawing.dxf --cmd 'pdfimport {"path":"plan.pdf","page":2,"scale":50}' --save plan.dxf
cadcraft-cli run drawing.dxf --cmd 'properties.describe {"handles":["2F"]}'
cadcraft-cli run drawing.dxf --cmd 'imageattach {"path":"site.png","at":[0,0],"width":120}'
cadcraft-cli commands dim                           # command catalog (JSON), filtered
cadcraft-cli sample floorplan out.dxf               # built-in sample drawings
cadcraft-cli roundtrip drawings/ --same-format --keep-saved --tolerance 1e-6
cadcraft-cli mcp                                    # open window if launcher allows agents, else headless
cadcraft-cli mcp --headless                        # never the window
cadcraft-cli mcp --when-closed launch              # while agents are allowed, open the app and wait
cadcraft-cli mcp --connect 127.0.0.1:7979          # deprecated: bridge to an app started with --control
cadcraft-cli mcp --automation-read-root "$PWD/work" --automation-write-root "$PWD/work/out"
```
<!-- os:end -->
<!-- os:windows -->
```powershell
cadcraft-cli info drawing.dxf                       # JSON summary: counts, extents, layers, styles, skipped, readNotes…
cadcraft-cli convert drawing.dxf out.svg            # dxf|dwg|dwt|svg|png|pdf; PNG is 2400×1600
cadcraft-cli convert plan.pdf plan.dxf              # a PDF's first page becomes editable geometry
cadcraft-cli convert drawing.dwg detail.png --window 0,0,20000,15000   # frame a rectangle
cadcraft-cli run --sample --script 'CIRCLE 22,3 1\n' --save out.dxf --export out.png
cadcraft-cli run drawing.dxf --script-file setup.scr --save out.dxf
cadcraft-cli run drawing.dxf --cmd 'circle {\"center\":[10,10],\"radius\":4}' --cmd 'zoom {\"mode\":\"extents\"}' --export sel.png
cadcraft-cli run drawing.dxf --cmd 'pdfimport {\"path\":\"plan.pdf\",\"page\":2,\"scale\":50}' --save plan.dxf
cadcraft-cli run drawing.dxf --cmd 'properties.describe {\"handles\":[\"2F\"]}'
cadcraft-cli run drawing.dxf --cmd 'imageattach {\"path\":\"site.png\",\"at\":[0,0],\"width\":120}'
cadcraft-cli commands dim                           # command catalog (JSON), filtered
cadcraft-cli sample floorplan out.dxf               # built-in sample drawings
cadcraft-cli roundtrip drawings/ --same-format --keep-saved --tolerance 1e-6
cadcraft-cli mcp                                    # open window if launcher allows agents, else headless
cadcraft-cli mcp --headless                        # never the window
cadcraft-cli mcp --when-closed launch              # while agents are allowed, open the app and wait
cadcraft-cli mcp --connect 127.0.0.1:7979          # deprecated: bridge to an app started with --control
New-Item -ItemType Directory -Force work\out | Out-Null   # roots must exist
cadcraft-cli mcp --automation-read-root "$PWD/work" --automation-write-root "$PWD/work/out"
```

Windows PowerShell 5.1 strips plain double quotes from arguments to an `.exe`, so the JSON above writes each one as `\"`. A script file read by `--script-file` may carry a byte order mark.
<!-- os:end -->
Framing: `convert` fits model-space extents; `run --export` uses the current view only if a command changed it; `--window x0,y0,x1,y1` shows exactly that rectangle. `--view current` follows the session view: a drawing opens on the view stored in its file when it has usable `$VIEWCTR`/`$VIEWSIZE`, else on fitted extents with 10 % spare (the CLI help only mentions the latter). CLI PNG/SVG/PDF always render **model space**. The CLI uses the same raster decoder and PDF reader, so IMAGEATTACH and PDF import work headlessly.

**Browser page API (web build).**
```js
await window.cadcraft.execute("circle", {center: [0, 0], radius: 5});
const catalog = await window.cadcraft.commands();
const drawing = await window.cadcraft.docInspect({});
const png = await window.cadcraft.screenshot({});   // inline pngBase64 on the web
await window.cadcraft.request("engine.execute", {command: "zoom", params: {mode: "extents"}});
```
Each call is a promise; a rejection carries the control channel's `error`. `docInspect` maps to `document.inspect`, `uiInspect` to `ui.inspect`, `screenshot` to `ui.screenshot`. The page API reaches the same control methods as desktop but only from the hosting web page. The optional `window.cadcraftFileProviders` bridge (described under Capabilities) is the same-origin persistence path (`docs/web-file-providers.md`).

**Command-first workflow.** Anything the UI can do is a command: `engine.execute {command, params}` runs the JSON form with no dialogs; typing (`cmdline.input`) drives the interactive prompt machines exactly like a user. A refused command-line line still replies `ok: true` — check `error`. Command errors never take the app down (panic guard); a UI panic autosaves unsaved drawings and reports it. UI commands exist only in the app catalog; headless returns "unknown command" for them.
