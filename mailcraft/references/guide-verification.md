# mailcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

Public beta, unproven against real servers beyond one mailbox, and often unsigned: trust nothing
you did not re-open.

<!-- os:macos linux -->
1. **Print the installed version first.** `command -v mailcraft-cli && mailcraft-cli --version`
   must answer `mailcraft-cli 0.19.0`. A missing CLI means "not installed yet", not "not
   supported": install it from the release asset (*Getting the CLI*) or work from the build the
   user has. If the version differs, **the installed build wins** — re-run `mailcraft-cli commands
   --json` and `mailcraft-cli parity` before trusting any id, count or parameter here.
<!-- os:end -->
<!-- os:windows -->
1. **Print the installed version first.** `& $cli --version` must answer `mailcraft-cli 0.19.0`. A
   missing CLI means "not installed yet", not "not supported": install it from the release asset
   (*Getting the CLI*) or work from the build the user has. If the version differs, **the installed
   build wins**: re-run `& $cli commands --json` and `& $cli parity` before trusting any id, count or
   parameter here.
<!-- os:end -->
<!-- os:macos linux -->
2. **Throwaway round trip.** In a scratch directory:
   `mailcraft-cli run --sample --cmd 'folder.new={"name":"T"}' --save t.mailcraft`, then `info`,
   `list`, `export t.mailcraft t.mbox`, then `convert t.mbox t2.mailcraft` and compare `file.info`
   counts. For calendar and contacts: `mailcraft-cli export t.mailcraft t.ics`, then
   `mailcraft-cli convert t.ics t2.mailcraft`, and the same with `.vcf`.
<!-- os:end -->
<!-- os:windows -->
2. **Throwaway round trip.** In a scratch directory:

   ```powershell
   & $cli run --sample --cmd 'folder.new={\"name\":\"T\"}' --save t.mailcraft
   & $cli info t.mailcraft
   & $cli list t.mailcraft
   & $cli export t.mailcraft t.mbox
   & $cli convert t.mbox t2.mailcraft
   ```

   Compare `file.info` counts. For calendar and contacts: `& $cli export t.mailcraft t.ics`, then
   `& $cli convert t.ics t2.mailcraft`, and the same with `.vcf`.
<!-- os:end -->
3. **Never trust a silent export.** `export`/`convert` print `wrote <path>` only after the command
   returned Ok; check the file exists, is non-zero, and re-read it (`show`, `info`, or open the
   `.eml`/`.ics` in another program). A failing command in `run` stops the run and writes nothing.
   For a PDF, check it starts with `%PDF-` and opens (`file.print` / `file.saveAsPdf`).
4. **Re-check the command set you script against.** `mailcraft-cli commands --json` should hold 442
   ids with 300 `safe` / 84 `owner` / 58 `never`; `mailcraft-cli parity` should answer 268 of 324
   in scope (82.7%). A different number is a different build: trust it over this skill.
5. **Copy the whole mailbox, not just the file.** A working mailbox is `<name>.mailcraft` **plus**
   `<name>.mailcraft.blobs/` (bodies, attachments, `headers-<n>.pack`); copying the file alone
   loses them. `<name>.mailcraft.dav/` is only a calendar/contacts document cache and may be left
   behind. An encrypted mailbox keeps `.sealed/` and `.sealed-dav/` instead; copy those with it.
   `file.saveAs` (File › Open & Export › Save Mailbox As) makes a self-contained, unencrypted copy.
6. **Mind form 5 before you downgrade.** A 0.17.0-or-later (including 0.19.0) window saves the
   mailbox in form 5 on open, and **v0.16.0 and earlier then refuse it**. Keep the
   `<file>.before-<version>` copy; a mailbox first made by this version has none and cannot go
   back. Reading it with the CLI or an agent does not rewrite it. **v0.15.0 and earlier also refuse
   a mailbox holding a header-word rule.** Before you go back to an older build, copy the settings
   file: that build cannot read its encrypted entries, and it counts send-as addresses as aliases.
7. **Keep the user's original untouched.** `file.save`/`save_mailbox` writes in place; work on a
   copy and keep every `.format1`/`.format2`/`.before-<version>` file the app leaves beside a
   converted mailbox until you are sure you are not going back.
