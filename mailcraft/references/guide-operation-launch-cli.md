# mailcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Run on macOS.** If MailCraft is missing, use a release artifact or build from source (a
developer path — full Rust toolchain). The launcher does not install MailCraft's macOS builds. The
macOS disk image is not Apple-signed yet: on macOS 15+ allow it under System Settings › Privacy &
Security › Open Anyway (`README.md`).

```sh
cargo run --release -p mailcraft -- --sample                     # invented mailbox, keeps nothing
cargo run --release -p mailcraft -- --control 7991               # real mailbox + control channel
open -a MailCraft                                                # only if you installed it yourself
```
<!-- os:end -->
<!-- os:linux -->
**Run on Linux.** If MailCraft is missing, use a release `.deb`, `.rpm`, `.flatpak`, `.AppImage` or
tarball (x86_64 and aarch64), or build from source (a developer path with the full Rust toolchain).
The ArtCraft Launcher also lists MailCraft among its community apps and can install it on Linux
(`README.md`). The user installs a deb or rpm, with administrator rights. Check a download against
`SHA256SUMS.txt`. An AppImage can update itself, so check the version before each session
(`apps/mailcraft/src/self_update.rs`). Remembered sign-ins use the Secret Service (GNOME Keyring or
KWallet).

```sh
mailcraft --sample                                               # invented mailbox, keeps nothing
mailcraft --control 7991                                         # real mailbox + control channel
```

From a source checkout, `cargo run --release -p mailcraft -- --sample` does the same. In a shortcut
name such as `Mod+P`, `Mod` is `Ctrl` on Linux, and `Option` is `Alt`.
<!-- os:end -->
<!-- os:windows -->
**Run on Windows.** If MailCraft is missing, install the `.msi` from the release, use the portable
zip, or build from source (a developer path with the full Rust toolchain). The ArtCraft Launcher
also lists MailCraft among its community apps and can install it on Windows. The MSI installs for
all users into `C:\Program Files\MailCraft\` with a Start Menu shortcut
(`packaging/windows/mailcraft.wxs`). The builds are signed, but SmartScreen may still warn.
Tell the user about it; do not work around it (`README.md`). A copy installed from the MSI can
update itself, so check the version before each session (`apps/mailcraft/src/self_update.rs`).

```powershell
Start-Process "$env:ProgramFiles\MailCraft\mailcraft.exe" -ArgumentList '--sample'            # invented mailbox, keeps nothing
Start-Process "$env:ProgramFiles\MailCraft\mailcraft.exe" -ArgumentList '--control','7991'    # real mailbox + control channel
```

From a source checkout, `cargo run --release -p mailcraft -- --sample` does the same. In a shortcut
name such as `Mod+P`, `Mod` is `Ctrl` on Windows, and `Option` is `Alt`.
<!-- os:end -->

- App flags (`apps/mailcraft/src/main.rs`): `--sample`, `--control <port>`, `--control-agents-only`, `--mailbox <file>`, `--version`; any other argument is a file to open (`.eml` in its own window, `.ics`/`.vcf` imported after a yes, `.mbox` imported after saying how many and where) or a `mailto:` link. A second start hands its files to the open window and exits.
<!-- os:macos -->
  MailCraft can be the default email reader: the owner chooses it in Mail › Settings › General.
<!-- os:end -->
<!-- os:linux windows -->
  A `webcal:` link opens Subscribe to Internet Calendar with the address filled in; nothing is read until the owner presses Subscribe (`apps/mailcraft/src/single_instance.rs`).
<!-- os:end -->
- Settings folder holds `mailbox.mailcraft`, its `.blobs` (and any `headers-<n>.pack`), an optional `.dav` cache for calendar and contact documents, `ui.json`, logs and the control key (`crates/control-key/src/lib.rs`, `docs/control-protocol.md`). `MAILCRAFT_NO_PREFS` runs without reading or writing preferences.
<!-- os:macos -->
  It is `~/Library/Application Support/MailCraft`.
<!-- os:end -->
<!-- os:linux -->
  It is `$XDG_CONFIG_HOME/mailcraft`, default `~/.config/mailcraft`. A Flatpak is sandboxed and keeps its own folders.
<!-- os:end -->
<!-- os:windows -->
  It is `%APPDATA%\MailCraft\`, for the installed app and the portable zip alike.
<!-- os:end -->
- Environment that matters to agents: `MAILCRAFT_CONTROL_PORT`, `MAILCRAFT_CONTROL_AGENTS_ONLY=1`, `MAILCRAFT_CONTROL_KEY` (bridge), `MAILCRAFT_PASSWORD`, `MAILCRAFT_ACCESS_TOKEN`, `MAILCRAFT_MS_CLIENT_ID`/`MAILCRAFT_GOOGLE_CLIENT_ID`/`MAILCRAFT_GOOGLE_CLIENT_SECRET`, `MAILCRAFT_CLIENT_SECRET` (a custom identity provider's client secret for `sync`), `MAILCRAFT_PST_PASSWORD`, `MAILCRAFT_PDFCRAFT_CLI`, `MAILCRAFT_PHOTOCRAFT_CLI`, `MAILCRAFT_DAV=0` (turns off the desktop CalDAV/CardDAV preview, on by default there; `MAILCRAFT_DAV=1` turns on its unfinished sending of changes) and `MAILCRAFT_ZIMBRA=1` (unfinished Zimbra accounts). `MAILCRAFT_REPORT_URL` is read at build time (`option_env!`) and `MAILCRAFT_RELEASE_KEY` belongs to the release script; the `MAILCRAFT_*BENCH_*` and `MAILCRAFT_SHOT*` variables belong to harnesses.

<!-- os:macos -->
**CLI** (`mailcraft-cli` is not inside any app bundle — get it from the release asset):
<!-- os:end -->
<!-- os:linux -->
**CLI** (`mailcraft-cli` comes with the deb, rpm, Flatpak and tarball; see *Getting the CLI*):
<!-- os:end -->

<!-- os:macos linux -->
```sh
mailcraft-cli info demo.mailcraft                    # accounts and counts (JSON)
mailcraft-cli folders demo.mailcraft                 # folder tree with counts
mailcraft-cli list demo.mailcraft --folder inbox --query "has:attachment" --limit 50
mailcraft-cli show demo.mailcraft 12                 # one message in full (JSON)
mailcraft-cli import demo.mailcraft newsletter.eml team.ics people.vcf --folder Inbox
mailcraft-cli import-pst demo.mailcraft archive.pst --dry-run
mailcraft-cli export demo.mailcraft out.mbox                     # by extension
mailcraft-cli export demo.mailcraft one.eml --id 12
mailcraft-cli convert archive.mbox archive.mailcraft
mailcraft-cli run --sample --cmd mail.markAllRead --cmd 'folder.new={"name":"Later"}' --save demo.mailcraft
mailcraft-cli run --file demo.mailcraft --cmd 'file.print={"what":"messages","ids":[12],"path":"m.pdf"}'
mailcraft-cli run --file demo.mailcraft --cmd 'view.search={"query":"is:flagged"}' --cmd mail.list --print
mailcraft-cli sync demo.mailcraft --account ada@example.org      # MAILCRAFT_PASSWORD / MAILCRAFT_ACCESS_TOKEN
mailcraft-cli detect ada@example.org                             # servers + sign-in for an address
mailcraft-cli commands --json                        # every command id, label, location, shortcut, params, agent class
mailcraft-cli parity --markdown
mailcraft-cli mcp --sample                           # MCP on stdio, headless
mailcraft-cli mcp --connect 127.0.0.1:7991           # bridge to the running window
```
<!-- os:end -->
<!-- os:windows -->
**CLI** (`mailcraft-cli.exe` sits beside the app in the MSI and the portable zip):

```powershell
& $cli info demo.mailcraft                    # accounts and counts (JSON)
& $cli folders demo.mailcraft                 # folder tree with counts
& $cli list demo.mailcraft --folder inbox --query "has:attachment" --limit 50
& $cli show demo.mailcraft 12                 # one message in full (JSON)
& $cli import demo.mailcraft newsletter.eml team.ics people.vcf --folder Inbox
& $cli import-pst demo.mailcraft archive.pst --dry-run
& $cli export demo.mailcraft out.mbox                     # by extension
& $cli export demo.mailcraft one.eml --id 12
& $cli convert archive.mbox archive.mailcraft
& $cli run --sample --cmd mail.markAllRead --cmd 'folder.new={\"name\":\"Later\"}' --save demo.mailcraft
& $cli run --file demo.mailcraft --cmd 'file.print={\"what\":\"messages\",\"ids\":[12],\"path\":\"m.pdf\"}'
& $cli run --file demo.mailcraft --cmd 'view.search={\"query\":\"is:flagged\"}' --cmd mail.list --print
& $cli sync demo.mailcraft --account ada@example.org      # MAILCRAFT_PASSWORD / MAILCRAFT_ACCESS_TOKEN
& $cli detect ada@example.org                             # servers + sign-in for an address
& $cli commands --json                        # every command id, label, location, shortcut, params, agent class
& $cli parity --markdown
& $cli mcp --sample                           # MCP on stdio, headless
& $cli mcp --connect 127.0.0.1:7991           # bridge to the running window
```

Windows PowerShell 5.1 strips `"` from inline JSON passed to an `.exe`, so write each one as `\"`
inside `--cmd`, as above. MCP and the control channel take JSON unchanged.
<!-- os:end -->

`--folder` takes an id, a **kind** (`inbox`, `sent`, `drafts`, `deleted`, `junk`, `archive`, `outbox` — in any language of the mailbox) or a path such as `Inbox/Projects`. `run` executes its `--cmd` list in order, stops at the first error (exit 1) and only then saves (`--save` → `file.saveAs`), printing `wrote <path>` on stderr after a successful write. **It takes the mailbox's lock while it saves**, so a file open in a window or another MCP server is refused rather than overwritten. `--print` echoes each command's result as JSON. Paths given to `export`/`convert` decide the format; an unknown extension is refused with the list of formats. `list --query` reads for as long as it needs (up to five minutes) and warns how many messages it could not search (`unsearched`).
