# craft-anything — Verification protocol

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Verification protocol

<!-- os:macos -->
1. **Installed version first**: `"/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli" --version` must print `craft-anything-cli 0.7.0`. A different version means the installed build wins — run `capabilities` and `commands` again before trusting any id, count or flag in this skill.
<!-- os:end -->
<!-- os:linux -->
1. **Installed version first**: `craft-anything-cli --version` must print `craft-anything-cli 0.7.0`. A different version means the installed build wins: run `capabilities` and `commands` again before trusting any id, count or flag in this skill.
<!-- os:end -->
<!-- os:windows -->
1. **Installed version first**: `& $cli --version` must print `craft-anything-cli 0.7.0`. A different version means the installed build wins: run `capabilities` and `commands` again before trusting any id, count or flag in this skill.
<!-- os:end -->
<!-- os:macos linux -->
2. **Counts that prove the tool surface**: `craft-anything-cli capabilities` prints `"version":"0.7.0"`, `"tools":334` and 17 toolsets with each tool's `available` flag; `craft-anything-cli commands --json | python3 -c 'import json,sys; print(len(json.load(sys.stdin)))'` prints `334`; a stdio `tools/list` to `mcp --deep --all-tools` returns 334 and the same request without `--deep` (Clean room) 117, while `prompts/list` returns 6.
<!-- os:end -->
<!-- os:windows -->
2. **Counts that prove the tool surface**: `& $cli capabilities` prints `"version":"0.7.0"`, `"tools":334` and 17 toolsets with each tool's `available` flag; `(& $cli commands --json | ConvertFrom-Json).Count` prints `334`; a stdio `tools/list` to `mcp --deep --all-tools` returns 334 and the same request without `--deep` (Clean room) 117, while `prompts/list` returns 6.
<!-- os:end -->
3. **Environment, not guesswork**: `craft-anything-cli doctor` ends `"healthy":true`; read every `warn` (a stale installed skill is the usual one) and the `mcp:self-test` line, which names the protocol and the number of tools a default client gets. Ghidra, JADX, Frida and the rest are optional — `capabilities` `engines[].found` is the live answer.
4. **Prove one read end to end**: `craft-anything-cli --deep core-text-read --path <absolute path to a scratch .md> --limit 20` returns one evidence record with `operation` `core_text_read`, `coverage.examined`/`total`, `environment.clean_room` and `subject.sha256`; a zero byte in the first 8 KiB is refused as binary, which is the documented limit, not a bug.
5. **Prove a rebuild artefact**: `craft-anything-cli rebuild <target> "<request>" --rounds 1` (the flag defaults to 2), then reopen the folder and read `craft.json` (`MANIFEST_VERSION` 7), `checks/round-1/` and `app/`; a "Ready" step is a claim — open the built page and re-check it. One project per run: never edit a project folder while a rebuild is active (`--continue-in`/`--resume` continue it), and cite an evidence id for every claim about the original — absence is not proof. Approvals, the sign-in window and the Start Guide are GUI-only: check them in the app, never by launching the GUI from a CLI session.
6. **Kept round is not re-checked**: `inbox/build-progress.json` `checked` only says the last fully passing round's inputs are unchanged; a failure is never kept, so "Try again" must look again (`crates/ai/src/rebuild/kept_check.rs`). Version project folders by copying them; every file carries a version and a newer file refuses saves.
