# mailcraft — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

`docs/gaps.md` is the ranked list (20 rows) and outranks anything here. The blocking items, in its
order: **1** live interoperability beyond one Microsoft 365 mailbox is unproven; **2** two-way sync
leaves folder renames/moves/deletes, drafts, copies within an account, imported mail,
categories and importance on this computer; **3** Microsoft sign-in needs an administrator in some
organisations and the Microsoft publisher is unverified; **4** remembered Linux
sign-ins unproven across a restart; **5** Graph covers little, JMAP on desktop and web (including
servers that store messages encrypted), **CalDAV calendars and CardDAV contacts are a
desktop preview, read-only by default** (not tried on real iCloud; an accepted meeting may show twice),
Exchange servers for mail, their own calendars (preview) and contacts only, Zimbra switched off;
**6** HTML mail is close, not exact; **7** composing is a small formatting set;
**8** the mailbox is held in memory, and **form 5 is one-way**; **9** the meeting workflow is
thinnest outside Microsoft 365; **10** time-zone leftovers; **11** alerts only while the program
runs; **12** no `.ost`/`.msg`/`.olm`; **13** text encodings — closed; **14** eighteen languages,
seventeen previews; **15** printing goes through the PDF viewer on Windows (the engine writes the
PDF itself); **16** signing and encrypting happen only at Send, an encrypted draft cannot be edited,
revocation is not checked, and macOS trust anchors are not read; **17** the long tail (Action
Shortcuts, search folders, Sweep, Ignore, Focused Inbox, voting, @mentions, contact groups, CSV
contacts, task recurrence, To-Do bar, keytips, ribbon customisation) — it lists Snooze although the
snooze commands exist; **18** the macOS builds are not Apple-signed and the Linux packages are
unsigned; **19** the Android release is behind the `ANDROID_RELEASE` flag and no store listing was seen;
**20** the CASA and DASA security requirements are not all met.

Other gaps:

- **Catalogue features with no command**: 56 of 324 in-scope rows. The large families are `insert.*` (charts, diagrams, shapes, tables, text boxes), `compose.*` (voting), `view.*` (people pane, To-Do bar), `format.*` (styles, line spacing) and folder/calendar permissions (`crates/engine/src/catalog.rs`; `docs/parity-checklist.md`).
- **Encryption is one-way for automation**: an agent may turn Encrypt **on** and may never turn it **off**, may not set an account's encryption or signing key, may not re-open an encrypted message, and is never given what an encrypted message opens to (see *Working with an AI agent*).
- **CalDAV/CardDAV are a desktop preview, read-only by default**: desktop only (off in CLI/headless), not Google's, contact groups not shown, not tried on real iCloud, an accepted meeting may show twice; sending changes is unfinished (`MAILCRAFT_DAV=1`, not proven on real servers) and `account.davSet`/`davOff` need `accounts`. **Zimbra** remains behind `MAILCRAFT_ZIMBRA=1`.
- **JMAP calendars and Microsoft 365 group calendars are read-only**; JMAP account folders cannot be changed up, and a JMAP secret is asked for at each start.
- **JMAP encrypted-bodies servers** open only on desktop with the owner's key (the browser shows a bar), decrypted list previews stay window-only while open, search/rules know only server-listed fields, and replies omit people known only inside the encryption with a notice.
- **Personal Microsoft accounts with SMTP disabled**: mail stays held in the Outbox (`535 5.7.139`) and must go from Outlook.com in a browser, never via Graph; meeting mail from these accounts still uses Graph and may not reach anyone (`docs/gaps.md`).
- **Exchange calendars and contacts are a preview** tried on Grommunio, not on a real Exchange Server; meeting replies for a Microsoft account given through Graph are sent by the server, unsigned.
- **A custom OIDC identity provider is unproven on a real mailbox**: the issuer discovery, PKCE S256, the loopback redirect, the client secret and revocation are code paths with tests, and `docs/oauth-servers.md` says every address in it is made up and nothing was tried against a real mailbox. A provider that describes itself nowhere needs its addresses typed by hand.
- **Agents get less than the owner**: no file paths at all (a `path` param is refused; content goes in and out as base64, and `--files DIR` is the only way to name files), `ui.click`/`ui.key` need `--allow input`, `app.quit`, `sync.*` (host requests included), clipboard commands, `ui.previewAttachment`, `mail.openAttachment`, `ui.openDataFolder`, `ui.removeAllData`, `ui.signatureFile`, `ui.openDraftAttachment`, `ui.replaceStoredMailbox`, `ui.downloadStoredMailbox`, `ui.encryptMailbox`, `ui.decryptMailbox`, `ui.encryptionLeftovers`, `ui.showRecoveryKey`, `ui.endMicrosoftSessions`, `ui.downloadPicturesUnencrypted`, `mail.decryptAgain`, `account.setSigning`/`setEncryption` and the owner's key commands are never for agents; `rules.edit`, `signature.*` (including `signature.html`), `ui.keepPictures`, `ui.privateTitles`, `ui.dockBadge` and the dictionary need `settings`; `account.davSet`/`davOff` and `ui.allowSync` need `accounts`; `people.moveToFolder` is a delete. A sealed JMAP message's window-only decrypted row preview never reaches an agent (`crates/engine/src/agent.rs`; 84 `owner`, 58 `never` ids).
- **One window, one Undo history**: an agent and the owner share the window, the message being written and the undo stack (`docs/gaps.md` known rough edges).
- **Search may be partial in automation**: `mail.list`/`list_messages` return `unsearched` and rows may carry `snippetUnread` (`crates/engine/src/cmd/mail.rs`, `docs/mcp.md`).
- **Spelling is US English only**: `review.spelling` accepts `en-US` (or `en-US-x-builtin`) and refuses anything else; the window uses the OS dictionary where one exists (`crates/spell/`).
- **All Accounts needs two or more accounts**: with one account the command is refused (`view.allAccounts` `.when(two_mailboxes)`).
- **Header-word rules break older builds' reading**: v0.15.0 and earlier refuse to open a mailbox holding one (`docs/file-format-parity.md`).
- **Signature files are desktop-only**; agents cannot configure the file setting, and signature commands (`signature.*`, including `signature.html`) are class `settings`. HTML signatures carry at most 32 embedded PNG/JPEG/GIF/WebP pictures; `<style>`, relative/`file:` images and unrequested web pictures do not come through.
- The app ships no AI features of its own: agent control is external, over the CLI, control channel or MCP. Notes and journal have data and commands but no windows. No POP; no server-side Sieve; no shared-mailbox list (the owner types the address).
