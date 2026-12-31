# craft-anything — Known limitations and not-implemented

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Known limitations and not-implemented

Do not assign these:

- **Only Claude Code is the first-class builder.** Codex, Copilot, Grok Build, Kimi Code and the other ACP adapters are built; README says Maki and Devin have been run live, Kimi Code has not, and Codex has not been proven on a real install (`README.md` "AI"; `docs/STATUS.md`).
- **ACP agents are build-only**: Grok Build and Kimi Code refuse Clean room, deep chats and questions, because a native read doesn't ask permission; a deep build is allowed and an edit is gated only when the agent asks (`docs/STATUS.md`).
- **Approvals are a bar, not a wall.** They decide what the builder may do without asking; a builder allowed to run commands runs with the person's own permissions and could change project records another way. `commands: allow` is Auto mode's default and trusts the builder (`docs/claude-code.md`).
- **An agent cannot loosen approvals or spending**: `project_approvals_set`, `project_assets_budget` and `project_assets_allow` from MCP or an agent CLI may only tighten; changing the other way is the person's job in the app or CLI (`crates/engine/src/tools/project_tools.rs` `agent()`; `crates/engine/src/tool.rs` `AGENT_ENV`).
- **Not every builder gets the same powers.** Gemini CLI, Antigravity, Hermes, Maki and Aider get neither our tool server nor our approvals; Codex and OpenCode get the server without our approval decisions; DeepSeek Harness and ZCode are declared "not yet" for approvals; Devin only over ACP (`crates/ai/src/cli_agents/grants.rs`).
- **Grok Build and Kimi Code are build backends only**: chats and questions are refused (`docs/STATUS.md`).
- **Behaviour checks for apps and games are partial**; website checks are the mature path.
- **Some engine tools are tested only against stand-ins** (`crates/engine/src/tools/standin_tools.rs`; `docs/tool-status.md` marks each tool). That page has no entry for nine tools (`core_evidence_groups_list`, `web_openapi_export`, `web_site_sign_in`, `web_site_sign_out`, `game_unreal_sound_export`, `project_usage_reset`, `engines_analysis_stop`, `plugins_test`, `build_files_search`).
- **Clean room is not an OS sandbox**: it is a rule about which tools Craft Anything offers and refuses. A coding agent you run still acts as you, with its own permissions (`README.md` "Clean room or Deep").
- **Clean room offers only 117 tools** (measured over MCP); expecting the other 217 is a mode error, not a missing install.
- **Installing dependencies runs code**: npm install scripts, Rust build scripts and Python source packages execute on the machine. Craft Anything asks before a command kind it has not seen in the project; "always allow" then covers every later command of that kind, so grant it only for trusted dependencies (`README.md` "Responsible use").
- **`core_text_read` is not a parser**: it refuses a file with a zero byte in its first 8 KiB, cuts lines over 256 KiB, caps at 64 MiB, and runs nothing; use `core_target_triage` or the native tools for binaries (`crates/engine/src/tools/text_tools.rs`).
- **A saved website sign-in is a credential on disk**: anyone who can open your files on that computer could use it, it may also hold other sites passed through while signing in, and it is per host + port (`crates/engine/src/tools/site_sign_in.rs`).
- **The command ceiling a person sets is not implemented yet** (roadmap `[ ]`), only the 20-minute default and the build's shell budget; the admin ceiling "2 hours" in the release notes is not in this build (`docs/ROADMAP.md`).
- The managed tier is parked, not "next" (`docs/ROADMAP.md`); the browser build is a viewer, not the full workbench (`apps/craft-anything-web`; `README.md` Status).
- It **never bypasses DRM, logins or anti-cheat**, and the builder is told not to copy logos/photos/text without confirmation of ownership — respect that when writing requests (`README.md` "Responsible use").
