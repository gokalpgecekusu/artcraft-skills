# notecraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

<!-- os:macos linux -->
1. **Version first.** `notecraft --version` prints `notecraft 0.0.46` and
   `notecraft-cli --version` prints `notecraft-cli 0.0.46`. `--version` prints and exits, no
   window. If a version differs from the pin, the installed build wins: re-read
   `notecraft-cli commands` and the MCP `tools/list`, then correct the counts here.
<!-- os:end -->
<!-- os:windows -->
1. **Version first.** `& $cli --version` prints `notecraft-cli 0.0.46`. The GUI is a windowed
   program and may show no output. If the version differs from the pin, the installed build wins:
   re-read `& $cli commands` and the MCP `tools/list`, then correct the counts here.
<!-- os:end -->
2. **Inventory the surface.** `notecraft-cli commands` lists 74 ids in 22 namespaces; MCP
   `initialize` → `tools/list` shows 10 tools headless, 13 with a window. Fewer means an older or
   half-installed build.
<!-- os:macos linux -->
3. **Throwaway round trip.** In a fresh folder:

   ```sh
   NB=$(mktemp -d); NC="notecraft-cli --notebooks $NB"
   $NC run notebook.create name=Probe
   $NC run node.create parent=probe kind=section title=Work
   $NC run node.create parent=probe/work kind=page title=Plan format=cmgfm
   $NC run page.save path=probe/work/plan body=$'# Plan\n\nship it'
   $NC tree && $NC search ship && $NC check probe   # check exits 1 on a folder-rule problem
   ```

   `page.save` prints the new `updated` timestamp. Then lock the page
   (`$NC run page.read_only path=probe/work/plan locked=true`) and confirm the next `page.save`
   fails with "this page is locked read only"; unlock it with `locked=false`.
<!-- os:end -->
<!-- os:windows -->
3. **Throwaway round trip.** In a fresh folder:

   ```powershell
   $NB = Join-Path $env:TEMP ('nc-probe-' + (Get-Random)); New-Item -ItemType Directory $NB | Out-Null
   & $cli --notebooks $NB run notebook.create name=Probe
   & $cli --notebooks $NB run node.create parent=probe kind=section title=Work
   & $cli --notebooks $NB run node.create parent=probe/work kind=page title=Plan format=cmgfm
   & $cli --notebooks $NB run page.save path=probe/work/plan "body=# Plan`n`nship it"
   & $cli --notebooks $NB tree
   & $cli --notebooks $NB search ship
   & $cli --notebooks $NB check probe   # exits 1 on a folder-rule problem
   ```

   `page.save` prints the new `updated` timestamp. Then lock the page
   (`& $cli --notebooks $NB run page.read_only path=probe/work/plan locked=true`) and confirm the
   next `page.save` fails with "this page is locked read only"; unlock it with `locked=false`.
<!-- os:end -->
4. **Reopen outside the app.** The page file must carry the YAML front matter (`index.md`) or the
   `<meta name="notecraft:…">` keys and body (`index.html`), with `assets/` beside it; copy the
   folder, `check` the copy and compare the tree.
5. **Export and print are review steps.** `export.prepare` writes nothing; `export.write folder=…`
   into a fresh folder through the local CLI or window (not MCP/control), reopen it as a notebook
   and compare the tree. For Print to NoteCraft, drop
   a PDF in `send-to-notecraft` and confirm a printout page appears — intake needs the window
   (GUI-side).
6. **Back up before bulk edits** (`backup.*` or any folder sync) and record the version with every
   automated change: folder format 0 still moves.
