# Skills

Open source Agent Skills for Claude. Each folder is one skill, with its own `SKILL.md` and `README.md`.

## Skills

| Skill | What it does |
|---|---|
| [conversion-voice-guide](conversion-voice-guide/) | Writes a conversion voice guide and CTA copy for any brand, using audience data and 13 cognitive biases with honesty guardrails. |

## Install

For Claude Code, clone this repo and copy the skill folders you want into your skills directory:

```
git clone https://github.com/jodyferry/skills ~/code/skills
cp -R ~/code/skills/conversion-voice-guide ~/.claude/skills/
```

To update later, run `git -C ~/code/skills pull` and copy the folder again.

For the Claude app, download a skill's `.skill` file from the [releases page](https://github.com/jodyferry/skills/releases) and upload it where your app allows custom skills.

## License

MIT. See [LICENSE](LICENSE).
