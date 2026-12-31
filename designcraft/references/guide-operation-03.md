# designcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### End-to-end examples
<!-- os:macos -->
```sh
# Headless: build a page and export it three ways (--scale applies to the exports after it)
designcraft-cli run --sample \
  --cmd 'frame.create={"rect":[36,36,540,300],"content":"text","text":"Hello"}' \
  --export page.png --scale 2 --export page@2x.png --export page.pdf

# Discover then call a command (never guess params)
designcraft-cli commands links && designcraft-cli describe links.relinkFiles

# Drive a running app (start it with a control port first)
designcraft --sample --control 7979 &
designcraft-cli app document.inspect
designcraft-cli app --method ui.render '{"page":0,"scale":2}'
```
<!-- os:end -->
<!-- os:linux -->
```sh
# Headless: build a page and export it three ways (--scale applies to the exports after it)
designcraft-cli run --sample \
  --cmd 'frame.create={"rect":[36,36,540,300],"content":"text","text":"Hello"}' \
  --export page.png --scale 2 --export page@2x.png --export page.pdf

# Discover then call a command (never guess params)
designcraft-cli commands links && designcraft-cli describe links.relinkFiles

# Drive a running app (start it with a control port first)
designcraft --sample --control 7979 &
designcraft-cli app document.inspect
designcraft-cli app --method ui.render '{"page":0,"scale":2}'
```
<!-- os:end -->
<!-- os:windows -->
```powershell
# Headless: build a page and export it three ways (--scale applies to the exports after it)
& $cli run --sample --cmd 'frame.create={\"rect\":[36,36,540,300],\"content\":\"text\",\"text\":\"Hello\"}' --export page.png --scale 2 --export page@2x.png --export page.pdf

# Discover then call a command (never guess params)
& $cli commands links
& $cli describe links.relinkFiles

# Drive a running app (start it with a control port first)
Start-Process designcraft -ArgumentList '--sample', '--control', '7979'
& $cli app document.inspect
& $cli app --method ui.render '{\"page\":0,\"scale\":2}'
```
<!-- os:end -->
MCP registration (`docs/mcp.md`):
<!-- os:macos -->
```sh
claude mcp add designcraft -- designcraft-cli mcp \
  --automation-read-root "$PWD" --automation-write-root "$PWD/out"
claude mcp remove designcraft    # undo the registration; the app and its files stay
```
<!-- os:end -->
<!-- os:linux -->
```sh
claude mcp add designcraft -- designcraft-cli mcp \
  --automation-read-root "$PWD" --automation-write-root "$PWD/out"
claude mcp remove designcraft    # undo the registration; the app and its files stay
```
For the open window, give the agent folder `~/Documents/ArtCraft/Agents/DesignCraft`, or a folder above it, as both roots.
<!-- os:end -->
<!-- os:windows -->
```powershell
claude mcp add designcraft '--' $cli mcp --automation-read-root "$PWD" --automation-write-root "$PWD\out"
claude mcp remove designcraft    # undo the registration; the app and its files stay
```
For the open window, give the agent folder `Documents\ArtCraft\Agents\DesignCraft`, or a folder above it, as both roots.
<!-- os:end -->
