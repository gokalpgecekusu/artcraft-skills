# stencilcraft — Capabilities

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

### Platform and packaging

- **Desktop + CLI + web preview**: pure Rust; the same engine drives desktop, CLI and MCP stdio. A browser/WASM preview exists in source (`apps/stencilcraft/src/web.rs`,
  `Trunk.toml`, `trunk serve --locked` in `apps/stencilcraft`) with local file import/download and a subset of actions; the release workflow sets `has-web: false`, no
  web package ships in 0.1.1, and it lacks full export/machine parity. Optional translation data builds only when `CRAFT_I18N_DIR` is set; default builds are English.
<!-- os:macos -->
- **macOS**: DMG contains `StencilCraft.app` only (no `stencilcraft-cli` in `Contents/MacOS`); the CLI is separate release zips (`stencilcraft-cli-<ver>-macos-aarch64.zip`, `-x86_64.zip`, `-universal.zip`).
<!-- os:end -->
<!-- os:windows -->
- **Windows**: per-machine MSI (`stencilcraft-<ver>-windows-<arch>.msi`, default `C:\Program Files\StencilCraft`) installs `stencilcraft.exe`, `stencilcraft-cli.exe`,
  docs/shortcuts (no PATH change); portable zip (`stencilcraft-<ver>-windows-<arch>-portable.zip`) holds the same exes, docs and `portable.txt` (data in
  `StencilCraftData` beside the exe).
<!-- os:end -->
<!-- os:linux -->
- **Linux**: deb/rpm install `/usr/bin/stencilcraft` and `/usr/bin/stencilcraft-cli`; `stencilcraft-<ver>-linux-<arch>.tar.gz` wraps `bin/stencilcraft` and `bin/stencilcraft-cli` in one `stencilcraft-<ver>-linux-<arch>/` folder; AppImage and
  Flatpak (`ai.storyteller.stencilcraft`, `/app/bin/stencilcraft-cli`, run with `flatpak run --command=stencilcraft-cli …`) contain both. Flatpak settings stay under
  `~/.var/app/ai.storyteller.stencilcraft`.
<!-- os:end -->
