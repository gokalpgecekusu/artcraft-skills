---
name: mailcraft
description: >-
  MailCraft is an open-source Outlook-shaped mail, calendar, contacts and tasks app (public beta):
  IMAP/SMTP with push and its own OpenID Connect provider, Microsoft 365 (Graph OAuth), Exchange Web
  Services (calendar/contacts preview), JMAP, a native .mailcraft mailbox, .eml/.mbox/.ics/.vcf
  import/export, .pst import, S/MIME/OpenPGP sign/encrypt, mailbox encryption, print/PDF, 442 engine commands, a 21-tool
  MCP server, a 21-method control channel and a 14-subcommand CLI. Use when the user names
  MailCraft, .mailcraft, mailcraft-cli, its MCP tools/control channel, or asks to
  read/search/file/flag/snooze/send mail, work calendar, contacts or to-dos from a terminal, sign or
  encrypt mail, print, spell-check offline, import a .pst, set up an OIDC provider, or asks what it
  can or cannot do or how to script, automate, verify or troubleshoot it — even for plain mail-client
  work ("organise this mailbox", "send this from a script"). Not for Microsoft Outlook itself.
  Supports skill workflows on macOS, Windows and Linux.
---

Matches MailCraft 0.19.0 (skill authored from its public source).

# MailCraft

<!-- os:macos -->
**Start here.** MailCraft is a mail, calendar, contacts and tasks program, and a community app the
launcher does not install, so check the build you will drive first — `command -v mailcraft-cli &&
mailcraft-cli --version` must answer `mailcraft-cli 0.19.0`; a missing CLI means install the [release
asset](references/guide-operation-install.md), a different version wins over this pin, so re-check `mailcraft-cli commands --json`.
<!-- os:end -->
<!-- os:linux -->
**Start here.** MailCraft is a mail, calendar, contacts and tasks program, and a community app, so
check the build you will drive first: `command -v mailcraft-cli && mailcraft-cli --version` must
answer `mailcraft-cli 0.19.0`. A missing CLI means install the [release asset](references/guide-operation-install.md). A different
version wins over this pin, so re-check `mailcraft-cli commands --json`.
<!-- os:end -->
<!-- os:windows -->
**Start here.** MailCraft is a mail, calendar, contacts and tasks program, and a community app, so
check the build you will drive first: `& "$env:ProgramFiles\MailCraft\mailcraft-cli.exe" --version` must answer
`mailcraft-cli 0.19.0`. A missing CLI means install the [release asset](references/guide-operation-install.md). A different version
wins over this pin, so re-check `mailcraft-cli commands --json`. The installer does not add the CLI
to `PATH`: in this guide `mailcraft-cli` means `& $cli`, set in [Getting the CLI](references/guide-operation-install.md).
<!-- os:end -->
Route ladder: `mailcraft-cli run` → `mailcraft-cli mcp` on stdio → loopback control channel
(`--control <port>` plus the per-start key file) → GUI; MCP `--file` takes the mailbox lock, so
parallel agents share one window through `--connect`. Biggest limits: live interoperability beyond
one Microsoft 365 mailbox is unproven; CalDAV/CardDAV is a desktop preview, read-only by default; an agent
never gets a file path or anything an encrypted message opens to; nothing may turn Encrypt off; and an
encrypted mailbox outside the window needs its owner's recovery key.

**Encrypted mailboxes:** never ask for, read, print or store a recovery key; prefer the owner’s window bridge. Plaintext copies require explicit owner consent. Before any mailbox mutation, external communication or live connection, read the applicable encryption/control and workflow references.

## Overview

MailCraft is an open-source, clean-room reimplementation of the classic Microsoft Outlook desktop
client in pure Rust — mail, calendar, people, to-dos, notes and a journal (`README.md`). It is in
**public beta** (`ROADMAP.md`), with the repository's own readiness estimates at ~25% for real work
against a live account and ~55% as a local viewer of exported mail (`ROADMAP.md` headline table —
the authors' estimates, not measurements; the repository's weakest area is live interoperability,
`docs/gaps.md` gap 1). Source: GitHub **UCSLabs/mailcraft**, a community project by UCS Care Group
(UCS Labs), MIT OR Apache-2.0, website https://mailcraft.work. One codebase serves macOS 11.0+
(universal), Windows (x64, x86, ARM64), Linux (x86_64, aarch64), FreeBSD, the browser through
WebAssembly and an Android app (`README.md`;
`apps/mailcraft-android/app/build.gradle.kts`). Architecturally it is WordCraft's shape applied to
mail: layered crates, **everything user-visible is a command with an id**, a swappable egui front
end, a loopback JSON control channel and an MCP server (`docs/architecture.md`).

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Automation surface at a glance; Mail, search, rules.
- [Capabilities (2)](references/guide-capabilities-02.md): Calendar, people, tasks, notes; Accounts and servers.
- [Capabilities (3)](references/guide-capabilities-03.md): Files and formats; Reading mail safely; Signatures and keys; Platform.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [Launch and headless CLI](references/guide-operation-launch-cli.md): paths, flags, command arguments, query/export/convert.
- [Encryption, live control and MCP](references/guide-operation-encryption-control-mcp.md): read before accessing an encrypted mailbox, connecting a client, reading attachments or sending anything.
- [Install the CLI](references/guide-operation-install.md): macOS, Windows and Linux setup, release verification and PATH.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [MailCraft — automation surface in detail](references/automation-surface.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
