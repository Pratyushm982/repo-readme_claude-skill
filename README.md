<h1 align="center">RepoReadMe</h1>

<h4 align="center">A <a href="https://code.claude.com/docs/en/skills">Claude skill</a> that builds and updates clean, consistent README files for your repositories.</h4>

<p align="center">
  <img src="https://img.shields.io/badge/Claude-skill-orange.svg" alt="Claude skill">
  <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg" alt="Python">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License"></a>
</p>

<p align="center">
  <a href="#summary">Summary</a> •
  <a href="#key-features">Key Features</a> •
  <a href="#how-to-use">How To Use</a> •
  <a href="#project-structure">Project Structure</a> •
  <a href="#license">License</a>
</p>

## Summary

RepoReadMe turns writing a project README into one command. Claude reads your project, proposes a
structure, waits for your changes, and then writes a README that tells visitors what the project is
and how to run it. It is for repository READMEs, not GitHub profile pages.

## Key Features

* **Reads the project for you** — local folder or GitHub URL, plus any context and images you give it.
* **Asks before writing** — you approve the outline and decide who commits.
* **Consistent layout** — title, badges, section links, one or two images, then Summary, Key Features, How To Use, Project Structure.
* **Three ways to update** — default layout, your own example, or refresh what you already have.
* **License included** — adds a standard MIT license if the project has none.
* **Short and honest** — no filler, no invented claims, credits only for borrowed work.
* **Self-checking** — catches broken links, missing images, leftover placeholders and private details.

## How To Use

You'll need [Claude Code](https://code.claude.com/docs) and Python 3.8+.

```bash
git clone https://github.com/Pratyushm982/repo-readme_claude-skill.git
cd repo-readme_claude-skill

# Windows (PowerShell)
Copy-Item -Recurse repo-readme "$HOME\.claude\skills\repo-readme"

# Linux / macOS
mkdir -p ~/.claude/skills && cp -r repo-readme ~/.claude/skills/
```

Then open any project in Claude Code and type:

| Command | Does |
|---|---|
| `/repo-readme build` | Create a README from scratch |
| `/repo-readme update` | Update the existing one |
| `/repo-readme build, follow the layout of <url>` | Use your own example |

Add anything you want included in the same message: a description, image paths, results, credits.

## Project Structure

```
repo-readme_claude-skill/
├── repo-readme/              # the skill (copy this folder)
│   ├── SKILL.md              # instructions Claude follows
│   ├── scripts/
│   │   ├── scan_repo.py      # collects facts about a project
│   │   └── check_readme.py   # validates the finished README
│   ├── templates/
│   │   └── default.md        # default layout
│   └── resources/
│       ├── style-guide.md    # length, tone, what to leave out
│       └── example-readme.md # a finished example
├── README.md
└── LICENSE
```

## License

MIT — see [LICENSE](LICENSE).
