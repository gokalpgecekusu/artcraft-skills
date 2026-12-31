# pdfcraft — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

Alpha-software discipline for every session; run these in order.
<!-- os:macos -->
Steps 2–6 need `pdfcraft-cli` — a launcher-only install has none (see Getting the CLI).
<!-- os:end -->
<!-- os:windows -->
Steps 2–6 need `pdfcraft-cli`, which sits beside `pdfcraft.exe` (see Getting the CLI).
<!-- os:end -->
<!-- os:linux -->
Steps 2–6 need `pdfcraft-cli`. With only an AppImage, unpack the CLI tarball first (see Getting the CLI).
<!-- os:end -->

1. **Pin check — always first.** Print the installed versions and compare with the pin `0.23.2`:
   <!-- os:macos -->
   ```sh
   "/Applications/PdfCraft.app/Contents/MacOS/PdfCraft" --version   # pdfcraft 0.23.2
   pdfcraft-cli --version                                            # only if the CLI is installed
   ```
   <!-- os:end -->
   <!-- os:windows -->
   ```powershell
   (Get-Item "<folder>\pdfcraft.exe").VersionInfo.ProductVersion   # 0.23.2
   pdfcraft-cli --version                                           # pdfcraft-cli 0.23.2
   ```
   <!-- os:end -->
   <!-- os:linux -->
   ```sh
   pdfcraft --version       # pdfcraft 0.23.2
   pdfcraft-cli --version   # pdfcraft-cli 0.23.2
   ```
   <!-- os:end -->
   If either differs, the installed app wins: re-check `pdfcraft-cli tools` names, `--help` flags and the `ui.*` method set before acting, and treat this skill's counts as possibly stale.
2. **Throwaway round-trip.** In a scratch folder: `pdfcraft-cli info in.pdf`, `pdfcraft-cli text in.pdf`, then `pdfcraft-cli edit in.pdf --rotate 1:90 --out out.pdf` to a *new* path, and reopen `pdfcraft-cli info out.pdf`; a damaged save shows as repair warnings in `info`. Keep the original bytes before any full rewrite (redaction, PDF/A conversion, password change, sanitize, Save As with garbage collection).
3. **Never trust a silent export.** Re-render exported images (`render`, `render_preview`), re-read exported text (`text`, `text_extract`), and open `.docx/.pptx` in Word, PowerPoint or LibreOffice (GUI-only) before calling Office export good — it is known lossy.
4. **Redaction is not done until audited.** Run `pdfcraft-cli audit out.pdf` (or the `doc_audit_redactions` tool) on the saved file; the audit exits non-zero on findings and fails closed on unreadable content.
5. **Signatures and print.** After signing, list and validate with `pdfcraft-cli run sign_list doc=1` (plus `pdfsig`/OpenSSL if available); before printing, `pdfcraft-cli run print_readiness doc=1`, and check the document's permissions. Page gaps, layer visibility and reading colours are view state. Printer's marks require one page a sheet and refuse `as_image`.
6. **Prepress and Office changes get their own check.** After `doc_fix_hairlines` or `doc_convert_colours`, re-render the pages and compare; after `doc_printer_marks`, check the page size in `doc_info` and re-render; after colour conversion, re-run `pdfa_verify` if the file claimed PDF/A. Office import is a conversion, not a fidelity guarantee: compare the page count and re-render the first pages, and remember LibreOffice must be installed and the converter is not network-sandboxed (File ▸ Open is GUI-only).

Hostile or huge files: `pdfcraft-cli check FILE` reports problems, and hitting a documented bound is a refusal, not corruption.
<!-- os:macos -->
Internal errors go to `logs/pdfcraft.log` under the user's Application Support/PdfCraft folder.
<!-- os:end -->
<!-- os:windows -->
Internal errors go to `%APPDATA%\PdfCraft\data\logs\pdfcraft.log`, or `PdfCraftData\logs` in a portable copy.
<!-- os:end -->
<!-- os:linux -->
Internal errors go to `logs/pdfcraft.log` under `$XDG_DATA_HOME/pdfcraft/`, else `~/.local/share/pdfcraft/`.
<!-- os:end -->
