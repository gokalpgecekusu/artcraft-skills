# mailcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

**An encrypted mailbox.** The person handles the recovery key. Never ask for it, print it, store it or open its file. Never read the clipboard after they copy it, or capture the screen while it shows.

- **Prefer the bridge.** The owner's window takes the key from the credential store, and `mcp --connect` needs none.
- **Outside the window**, every CLI command that opens the mailbox, `mcp --file` included, needs `--recovery-key-file FILE|-` (`mcp` refuses `-`). The CLI does not use the credential store, so the owner runs such commands. Without the option it exits 1 with `<path> is encrypted: give its recovery key with --recovery-key-file FILE (or - for standard input)`.
- **A wrong key** answers `that isn't the key of this mailbox (or the beginning of its file is damaged)`. Stop and tell the owner.
- **A window without the key** shows a locked screen. `app.status` (MCP `status`) answers `"mailbox":"opening"` with `"stage":"problem"`, and other requests answer `the mailbox is still opening`. Waiting does not help: ask the owner to act in the window. If they continue without the key, the window holds an empty mailbox; no mail is lost.
- **Plaintext leaves through copies.** `export`, `convert`, `file.saveAs` and `--save` to another file write unencrypted data. Ask the owner first. `--save` over the same file stays encrypted.

Sources: `apps/mailcraft-cli/src/main.rs`, `crates/ui-egui/src/opening.rs`, `apps/mailcraft/src/launch.rs`.

**Control channel.** Start the app with `--control <port>`; it listens on `127.0.0.1` only and requires the per-port key from `<settings>/control-key.local-<port>` — exactly that name in every packaging including Flatpak (`crates/control-key/src/lib.rs`; one app per port, a stale file replaced at start, mode 0600 on Unix, removed on exit, a new key each start). The MCP bridge reads the same file. One JSON object per line:

<!-- os:macos -->
```sh
# The bridge reads control-key.local-7991 itself, so the key never enters this transcript:
mailcraft-cli mcp --connect 127.0.0.1:7991
# A client with no MCP bridge reads that owner-only file itself; only if it cannot, read the key here —
# into a variable; never print it, and keep it out of logs, commits and messages:
KEY=$(cat "$HOME/Library/Application Support/MailCraft/control-key.local-7991")
# {"id":1,"key":"<key>","method":"engine.execute","params":{"command":"view.allAccounts","params":{"kind":"inbox"}}}
# {"id":2,"key":"<key>","method":"ui.inspect"}
# {"id":3,"key":"<key>","method":"ui.screenshot"}
```
<!-- os:end -->
<!-- os:linux -->
```sh
# The bridge reads control-key.local-7991 itself, so the key never enters this transcript:
mailcraft-cli mcp --connect 127.0.0.1:7991
# For a Flatpak app, run the bridge through the Flatpak too:
#   flatpak run --command=mailcraft-cli io.github.billsecond.mailcraft mcp --connect 127.0.0.1:7991
# A client with no MCP bridge reads that owner-only file itself. Only if it cannot, load the key into
# a variable; never print it, and keep it out of logs, commits and messages:
KEY=$(cat "${XDG_CONFIG_HOME:-$HOME/.config}/mailcraft/control-key.local-7991")
# {"id":1,"key":"<key>","method":"engine.execute","params":{"command":"view.allAccounts","params":{"kind":"inbox"}}}
# {"id":2,"key":"<key>","method":"ui.inspect"}
# {"id":3,"key":"<key>","method":"ui.screenshot"}
```
<!-- os:end -->
<!-- os:windows -->
```powershell
# The bridge reads control-key.local-7991 itself, so the key never enters this transcript:
& $cli mcp --connect 127.0.0.1:7991
# A client with no MCP bridge reads the file itself. Only if it cannot, load the key into a variable;
# never print it, and keep it out of logs, commits and messages:
$key = (Get-Content "$env:APPDATA\MailCraft\control-key.local-7991" -Raw).Trim()
# {"id":1,"key":"<key>","method":"engine.execute","params":{"command":"view.allAccounts","params":{"kind":"inbox"}}}
# {"id":2,"key":"<key>","method":"ui.inspect"}
# {"id":3,"key":"<key>","method":"ui.screenshot"}
```
<!-- os:end -->

**21 method names**: the 18 dispatch arms' 19 names — `engine.execute` (and its `command` alias), `engine.commands`, `mailbox.inspect`, `ui.inspect`, `ui.fonts`, `app.status`, `ui.parity`, `ui.alerts`, `ui.click`, `ui.move`, `ui.drag`, `ui.key`, `ui.text`, `ui.screenshot`, `ui.resize`, `ui.focus`, `ui.minimize`, `app.quit` — plus `auth` and `auth.challenge`. Any other name is taken as a command id through the fall-through (`ui.language`, `ui.tab`, `ui.theme`, …), which is why the doc's method table lists 21 ids: the 18 arm ids plus `ui.swipeAction`, `ui.closeToTray` and `ui.dockBadge`, all window commands. The key path, the 0600 mode, the per-start key, the HMAC-SHA256 challenge (`mailcraft-control-v1 ` + nonce, compared in constant time), the 1 MiB line cap and the 30 s unauthorised timeout come from `crates/control-key/` and `apps/mailcraft/src/control_server.rs`. A request that would **turn Encrypt off** is refused before it reaches the engine (`crates/ui-egui/src/encryption.rs` `refused_from_outside`), and a request counts as the control channel's for a few frames afterwards, so no choice it caused is taken for the owner's (`crates/ui-egui/src/decrypting.rs` `touch_control`).

**MCP.** `mailcraft-cli mcp` (headless: `--file F` or `--sample`) or `--connect HOST:PORT` (bridged to a window; the bridge refuses to send the key to anything but a loopback address). **21 tools**, protocol **`2025-06-18`**, 1 MiB lines; `save_attachment` returns an attachment's bytes, as `data` or (with `path`) as a new file inside `--files`. **`--file` takes the mailbox lock (`<mailbox>.lock`)**: a file open in MailCraft or in another MCP server is refused; for several clients at once, start one app with `--control` and have each client use `mcp --connect` (`crates/engine/src/mailbox_lock.rs`, `docs/mcp.md`). `--files DIR` is the only way an agent may name files (read and written by the server itself, new files only, extension-checked); `--allow send,delete,accounts,mailbox,settings,input` grants a class without asking. The tool table and per-tool arguments are in `references/automation-surface.md`.

<!-- os:linux -->
For an MCP client on Linux, give the full path of the CLI (`/usr/bin/mailcraft-cli` from a deb or rpm):

```json
{"mcpServers":{"mailcraft":{"command":"/usr/bin/mailcraft-cli","args":["mcp","--connect","127.0.0.1:7991"]}}}
```
<!-- os:end -->
<!-- os:windows -->
For an MCP client on Windows, give the full path of the CLI:

```json
{"mcpServers":{"mailcraft":{"command":"C:\\Program Files\\MailCraft\\mailcraft-cli.exe","args":["mcp","--connect","127.0.0.1:7991"]}}}
```
<!-- os:end -->

**Headless screenshots** (no focus stealing, works with a locked screen):

```sh
cargo run -p mailcraft-ui-egui --example ui_shot -- script.jsonl
# lines: control requests, {"shot": "out.png"}, {"open": "file.ics"}, {"steps": 5}, {"wait": 250},
#        {"empty": true}, {"width": 1440, "height": 900}, {"scale": 2}, {"locale": "en-GB"}
```

The window is 1440×900 pt at 2× with a fixed clock; the headless window has no host, so nothing can sign in, send or receive (`crates/ui-egui/examples/ui_shot.rs`).

**Document model.** One mailbox per window. Everything is a command id: engine ids and the window's `ui.*` ids go through the same `engine.execute`; a command's params are a JSON object, and commands that ask a person a question do not ask it through the control channel (a repeating item is the whole series unless `"scope": "occurrence"` names a day). Anything that writes to other people is refused unless the params say `"send": true`. Up to 13 messages can be written at once, at most 12 windows of their own; a command acting on one takes `"compose": <id>` (`crates/engine/src/composing.rs`, `crates/ui-egui/src/windows.rs`; `docs/control-protocol.md`).
