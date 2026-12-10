# Conversion voice guide skill

An open source Agent Skill that writes a conversion-focused content voice guide and the exact call to action copy for any brand, in any industry.

It works from two things: **real data about your audience** and **13 well-studied cognitive biases**, each paired with a guardrail so the copy persuades without misleading.

## What you get

1. `content-voice-guide.md`: who's reading (with sourced evidence), how the brand sounds, how it uses each bias, call to action anatomy, honesty rules, mechanics, a plain-language glossary and a publishing checklist.
2. `conversion-copy.md`: every homepage string, section by section, tagged with the biases it uses; product image specs; every call to action across the site; key emails; and A/B tests.

## Install

Copy the `conversion-voice-guide` folder into your skills directory (for Claude Code, `~/.claude/skills/` or your project's `.claude/skills/`), or upload the `.skill` file where your Claude app allows custom skills.

To install for Claude Code from GitHub:

```
git clone https://github.com/jodyferry/skills ~/code/skills
cp -R ~/code/skills/conversion-voice-guide ~/.claude/skills/
```

## Use

Ask something like:

- "Write a conversion voice guide for Acme Bikes. Goal: newsletter sign-ups."
- "Use the conversion voice guide skill on our SaaS homepage at example.com. Goal: free trials."

The skill asks for missing inputs, researches your audience if web search is available, and runs `scripts/lint_copy.py` before delivering.

## Lint on its own

```
python3 scripts/lint_copy.py copy.md --no-dashes --banned synergy,disrupt
```

Flags vague button labels, banned words, dashes (optional), long sentences, percentages without a source and placeholder testimonials. Exits 1 when it finds something, so it can run in CI.

## Files

```
conversion-voice-guide/
├── SKILL.md                         The workflow
├── references/
│   ├── biases.md                    The 13 biases: research, use, guardrails, evidence notes
│   ├── voice-guide-template.md      Skeleton for the voice guide
│   ├── conversion-copy-template.md  Skeleton for the copy doc
│   └── industry-notes.md            How biases and rules shift by industry
├── scripts/
│   └── lint_copy.py                 Copy linter
├── README.md
└── LICENSE                          MIT
```

## Credit

The list of 13 biases follows Joanna Wiebe's Copyhackers post "The 13 Cognitive Biases You NEED To Study" (Dec 2026). Descriptions, guardrails and the method are original, with citations to the underlying research in `references/biases.md`. Not affiliated with Copyhackers.

## Not legal advice

`references/industry-notes.md` points to rules that commonly apply. Have counsel review copy in regulated industries.
