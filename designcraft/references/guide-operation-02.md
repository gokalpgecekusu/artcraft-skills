# designcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Document and window model
- Several documents open in tabs; each tab is its own `DocState` with its own undo history, selection and (optionally) its own `Document Fonts` scope. A document is spreads → pages → items; text lives in **stories** threaded through text frames; parent pages contribute items behind a page's own.
- **Coordinates are points (1/72 in), y down, in spread space**: on a facing spread the right page starts at `x = page width`; on a right-to-left spread page 1 is the left page and the order runs right to left. **Text offsets are UTF-8 byte offsets**, not character counts (`docs/mcp.md` §Text offsets).
- Commands that create items take `spread`: an integer, or `{"kind":"parent","index":N}`. `page` in guide/column commands is the page's **index within its spread**; `document.inspect` page `index` is absolute.
- **Page indices are 0-based and validated** in `layout.pages.delete` / `layout.pages.applyParent`: an index at or past `page_count` errors with the count in the message, and a repeated index counts once in the reply.
- **Tables have ids.** `table.insert` and `table.get` return a `table` id; table commands accept `{table, story?, row?, col?, rows?, cols?}` and, without a cell range, act on the whole table.
- **Saving:** the document's save format is Preferences › File Handling › Save documents as (`prefs.set {saveFormat}`), and a `.idml` path always wins over it. An `.idml` opened under the IDML default is the document's file, so Save writes back to it; otherwise the document starts unsaved. A save/export to the document's own file is refused with `onDiskChanged` when another writer changed that file since the document opened or last saved (a different path still writes).
- **Closing:** `file.close {index?}` closes without prompting and discards recovery data; the UI's File ▸ Close / tab × and `app.quit` ask when dirty; the control `app.quit` does not. Save first.

### Worked recipes
<!-- os:macos -->
```sh
# Save a copy as IDML, but only after checking what IDML cannot keep
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.idmlLosses={}' \
  --cmd 'file.saveACopy={"path":"handoff.idml"}'

# Save as IDML anyway when the notes are not needed (loss accepted for this write)
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.saveAs={"path":"handoff.idml","allowLoss":true}'

# A right-to-left book document, then a link to a page the document has
designcraft-cli run --cmd 'file.new={"pages":8,"facingPages":true,"binding":"rightToLeft"}'

# Relink missing graphics from files an agent hands over (web pickers use the same command)
designcraft-cli run --in catalogue.designcraft \
  --cmd 'links.relinkFolder={"dir":"artwork","extension":"tif"}'

# Explicitly show every layer of the selected placed PDF, then read the state back
designcraft-cli run --in brochure.designcraft \
  --cmd 'object.layerOptions={"useDefaults":false}' \
  --cmd 'object.pdfLayers={}'

# Split a reflowable EPUB before paragraphs of one style, for this export only
designcraft-cli run --in brochure.designcraft \
  --cmd 'document.epubSplit={"split":{"style":"Heading 1"}}' \
  --export book.epub

# Press-ready PDF/X-1a (flattened), then validate it
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.info={"title":"Brochure","author":"A. Designer","keywords":"print"}' \
  --export press.pdf
designcraft-cli validate-pdf press.pdf

# Split a facing spread into single pages for a print shop, then export pages as JPEGs and check the flattener
designcraft-cli run --in brochure.designcraft \
  --cmd 'layout.pages.splitSpread={"spread":0}' \
  --cmd 'file.exportJpeg={"path":"pages/page.jpg","ppi":150,"quality":90}' \
  --cmd 'file.flattenerPreview={}'

# Preflight with a total-ink limit, and ask which of the document's languages spelling actually checks
designcraft-cli run --in brochure.designcraft \
  --cmd 'preflight.run={"inkLimit":300}' \
  --cmd 'spelling.status={}'

# Story-wide hanging punctuation, then a list and a variable converted to text
designcraft-cli run --in brochure.designcraft \
  --cmd 'story.options={"opticalMargin":true,"opticalMarginSize":12}' \
  --cmd 'list.bullets={"on":true}' \
  --cmd 'variables.convertAllToText={"name":"Running Header"}' \
  --export page.pdf
```
<!-- os:end -->
<!-- os:linux -->
```sh
# Save a copy as IDML, but only after checking what IDML cannot keep
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.idmlLosses={}' \
  --cmd 'file.saveACopy={"path":"handoff.idml"}'

# Save as IDML anyway when the notes are not needed (loss accepted for this write)
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.saveAs={"path":"handoff.idml","allowLoss":true}'

# A right-to-left book document, then a link to a page the document has
designcraft-cli run --cmd 'file.new={"pages":8,"facingPages":true,"binding":"rightToLeft"}'

# Relink missing graphics from files an agent hands over (web pickers use the same command)
designcraft-cli run --in catalogue.designcraft \
  --cmd 'links.relinkFolder={"dir":"artwork","extension":"tif"}'

# Explicitly show every layer of the selected placed PDF, then read the state back
designcraft-cli run --in brochure.designcraft \
  --cmd 'object.layerOptions={"useDefaults":false}' \
  --cmd 'object.pdfLayers={}'

# Split a reflowable EPUB before paragraphs of one style, for this export only
designcraft-cli run --in brochure.designcraft \
  --cmd 'document.epubSplit={"split":{"style":"Heading 1"}}' \
  --export book.epub

# Press-ready PDF/X-1a (flattened), then validate it
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.info={"title":"Brochure","author":"A. Designer","keywords":"print"}' \
  --export press.pdf
designcraft-cli validate-pdf press.pdf

# Split a facing spread into single pages for a print shop, then export pages as JPEGs and check the flattener
designcraft-cli run --in brochure.designcraft \
  --cmd 'layout.pages.splitSpread={"spread":0}' \
  --cmd 'file.exportJpeg={"path":"pages/page.jpg","ppi":150,"quality":90}' \
  --cmd 'file.flattenerPreview={}'

# Preflight with a total-ink limit, and ask which of the document's languages spelling actually checks
designcraft-cli run --in brochure.designcraft \
  --cmd 'preflight.run={"inkLimit":300}' \
  --cmd 'spelling.status={}'

# Story-wide hanging punctuation, then a list and a variable converted to text
designcraft-cli run --in brochure.designcraft \
  --cmd 'story.options={"opticalMargin":true,"opticalMarginSize":12}' \
  --cmd 'list.bullets={"on":true}' \
  --cmd 'variables.convertAllToText={"name":"Running Header"}' \
  --export page.pdf
```
<!-- os:end -->
<!-- os:windows -->
```powershell
# Each string is one script line: command id, a space, then JSON parameters.
function Invoke-DcScript([string[]]$Lines, [string[]]$Options) {
  [IO.File]::WriteAllText("$PWD\job.dcs", ($Lines -join "`n"))
  & $cli script "$PWD\job.dcs" $Options
}

# Save a copy as IDML, but only after checking what IDML cannot keep
Invoke-DcScript 'file.idmlLosses {}', 'file.saveACopy {"path":"handoff.idml"}' '--in', 'brochure.designcraft'

# Save as IDML anyway when the notes are not needed (loss accepted for this write)
Invoke-DcScript 'file.saveAs {"path":"handoff.idml","allowLoss":true}' '--in', 'brochure.designcraft'

# A right-to-left book document
Invoke-DcScript 'file.new {"pages":8,"facingPages":true,"binding":"rightToLeft"}'

# Relink missing graphics from files an agent hands over (web pickers use the same command)
Invoke-DcScript 'links.relinkFolder {"dir":"artwork","extension":"tif"}' '--in', 'catalogue.designcraft'

# Explicitly show every layer of the selected placed PDF, then read the state back
Invoke-DcScript 'object.layerOptions {"useDefaults":false}', 'object.pdfLayers {}' '--in', 'brochure.designcraft'

# Split a reflowable EPUB before paragraphs of one style, for this export only
Invoke-DcScript 'document.epubSplit {"split":{"style":"Heading 1"}}' '--in', 'brochure.designcraft', '--export', 'book.epub'

# Press-ready PDF/X-1a (flattened), then validate it
Invoke-DcScript 'file.info {"title":"Brochure","author":"A. Designer","keywords":"print"}' '--in', 'brochure.designcraft', '--export', 'press.pdf'
& $cli validate-pdf press.pdf

# Split a facing spread into single pages for a print shop, then export pages as JPEGs and check the flattener
Invoke-DcScript 'layout.pages.splitSpread {"spread":0}', 'file.exportJpeg {"path":"pages/page.jpg","ppi":150,"quality":90}', 'file.flattenerPreview {}' '--in', 'brochure.designcraft'

# Preflight with a total-ink limit, and ask which of the document's languages spelling actually checks
Invoke-DcScript 'preflight.run {"inkLimit":300}', 'spelling.status {}' '--in', 'brochure.designcraft'

# Story-wide hanging punctuation, then a list and a variable converted to text
Invoke-DcScript 'story.options {"opticalMargin":true,"opticalMarginSize":12}', 'list.bullets {"on":true}', 'variables.convertAllToText {"name":"Running Header"}' '--in', 'brochure.designcraft', '--export', 'page.pdf'
```
<!-- os:end -->
- `file.save`/`saveAs`/`saveACopy` to a `.idml` path are refused when `file.idmlLosses` is non-zero unless `allowLoss`; the error starts "saving as IDML would lose content" and names both counts.
- `links.relinkFiles` takes `{files: [{name, base64, path?}], asset?}`; without `asset` it matches each missing graphic to the file whose path ends most like its link and leaves genuinely ambiguous ones missing (`ambiguous`), unreadable files in `failed`, unused files in `unused`.
- `file.new {binding}` accepts only `leftToRight`/`rightToLeft`; a saved preset stores and reports it.
- `object.layerOptions` returns `{hidden, useDefaults}`; `useDefaults` cannot be combined with a non-empty `hidden`. Read `object.pdfLayers` — its `overridden` flag separates a per-placement choice from the file's defaults.
- `document.epubSplit` with no `split` is a query; `off`, `"exportTags"` or `{"style": name}` sets it. After export, unzip the EPUB and count `OEBPS/content*.xhtml`.
- `story.options` also accepts `story`/`frame`; omit both to use the selection. Per-paragraph `ignoreOpticalMargin` opts a paragraph out.
- `selection.key {id}` then `object.align {edge, to?}` — with a key object set, `to` defaults to `keyObject`.
- `list.bullets`/`list.numbers` are toggles: with no `on` they turn off when every selected paragraph already has the list, else on.
- `file.info` sets the document's title/author/description/keywords (File Info dialog); PDF export writes them into the PDF's Info dictionary.
- `file.exportJpeg`/`file.exportPng` default to the whole document at 300 ppi; a spread becomes one `out-2-3.jpg`; with no `path` they return base64 images instead of files. `file.flattenerPreview {}` lists every spread; `page` (1-based) limits it to one page's spread.
- `layout.pages.splitSpread` takes `{spread}` (0-based) or `{page}` (1-based) and returns `{spreads}`; `layout.pages.moveToDocument`/`copyFromDocument` need a second open document (`document.list` gives indices).
- `preflight.run {inkLimit}` separates each spread at 72 dpi like `ink.separations`; `spelling.status` unchecked ≠ correct — check its `checked` flag per language.

### Open / save / export flows
- Open: `File ▸ Open…` (`Cmd+O`, `file.open {path}`) — content-sniffed; `.idml` and `.indd`/`.indt` route through the IDML interchange module.
- Save: `File ▸ Save` (`Cmd+S`, `file.save`) and `Save As…` (`Cmd+Shift+S`, `file.saveAs {path}`) write the native `.designcraft` package, or IDML for a `.idml` path; `file.saveACopy` writes a copy without changing the open document; writes are atomic.
- IDML safety: the UI asks before a lossy IDML save and offers "save in DesignCraft's format instead"; a headless save must pass `allowLoss` or it fails. `file.idmlLosses` is the query (`crates/engine/src/cmd/file/bytes.rs`, `crates/ui-egui/src/menus/run.rs`).
- Recovery: unsaved documents are written to the recovery folder every 30 s by default (`recoveryMinutes`, minimum 5 s) and reopened after a crash (`crates/engine/src/recovery.rs`; `file.recovery.{save,list,open}`, `file.revert`).
- Export: the `file.export*` commands above, or the CLI's `--export`. Every export returns `{path, bytes, …}` plus a `warnings` array where applicable — **read it**.
- Package: `File ▸ Package` (`app.packageDialog`, `Cmd+Alt+Shift+P`; `file.package {dir, idml?, pdf?, instructions?}`) relinks to a `Links` folder with package-relative link paths, copies placed files and document fonts, writes an IDML copy and a report. It copies the bytes the document loaded, not whatever is at the path now, and refuses to overwrite a font destination that changed after loading.
