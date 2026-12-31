# artcraft — Installation and updates

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## Install and update

The full collection — this router plus 21 app skills — is MIT licensed and lives at
<https://github.com/gokalpgecekusu/artcraft-skills>.

```sh
npx skills add gokalpgecekusu/artcraft-skills              # all 22 skills
npx skills add gokalpgecekusu/artcraft-skills --skill artcraft   # just this router (then add app skills)
```

For per-agent install targets, the separate CLI downloads, the unified `craft-ai-mcp --stdio`
gateway and control-channel authentication, read the repository's
[`AGENTS.md`](https://github.com/gokalpgecekusu/artcraft-skills/blob/main/AGENTS.md). The
[`README.md`](https://github.com/gokalpgecekusu/artcraft-skills/blob/main/README.md) is the human
overview; [`llms.txt`](https://github.com/gokalpgecekusu/artcraft-skills/blob/main/llms.txt) is the
short machine-readable summary.
