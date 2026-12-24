# Contributing

Thanks for helping. This repo holds agent skills for the ArtCraft apps: plain Markdown files that teach an AI agent what each app can do. The apps have their own repos.

## Where to report a problem

- **A skill is wrong or out of date:** [open an issue here](https://github.com/gokalpgecekusu/artcraft-skills/issues/new).
- **The app itself has a bug:** report it in that app's repo. The [skills table](README.md#the-skills) links to each one.

A useful issue names:

1. the skill, and the line or command that is wrong
2. your app version, from `<app>-cli --version`
3. your system: macOS, Windows or Linux
4. what happened, with the error text

Remove tokens, passwords and private file names before you post.

## Send a pull request

Small fixes can go straight to a pull request. Open an issue first for a new skill, a new folder layout or an installer change. We can then agree on the approach.

1. Fork the repo and make a branch.
2. Change one skill or one topic per pull request.
3. Say how you checked it: the command you ran, or a link to the app's source at that version.

Please leave version numbers, release dates and zip files alone. The maintainer updates those with each release.

## Rules for skill content

- **Match one app release.** Each `SKILL.md` has a `Matches <App> <version>.` line. Every command, count, file path and limit must be true for that version. Skip nightly builds and planned features.
- **Check it first.** Run the command, or read the source at the release tag. If you cannot confirm something, leave it out.
- **Say what the app does today.** Release history belongs in the release notes.
- **Keep the description short.** The `description` at the top of `SKILL.md` has a limit of 1,024 characters. Some agents refuse to load a longer one.
- **Write it yourself.** Use the app's public source, docs and behavior. Do not copy text, images or code from commercial software or its manuals.
- **Keep secrets out.** Use placeholders for tokens, passwords, email addresses and home folders.

## Text for one system

Most text applies to macOS, Windows and Linux. When a step differs, put each version between markers:

```md
<!-- os:macos linux -->
Run `photocraft-cli --version`.
<!-- os:end -->

<!-- os:windows -->
Run `& $cli --version` in PowerShell.
<!-- os:end -->
```

Each marker sits alone on its line, outside tables and code blocks. The names are `macos`, `linux` and `windows`. If you can test on only one system, say so in the pull request.

## Try your change

Install the skills from your branch, restart your agent, and give it a task that uses the skill you changed.

macOS or Linux:

```sh
bash install.sh --force
```

Windows, in PowerShell:

```powershell
.\install.ps1 -Force
```

Both commands install to `.agents/skills` in your home folder and replace the copies already there. Add `--claude` or `-Claude` for Claude Code. [AGENTS.md](AGENTS.md#install-pick-your-target) lists the other agents.

## License

The repo uses the [MIT license](LICENSE). By sending a pull request, you agree to release your work under it.
