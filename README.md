<div align="center">

<img src="assets/ClaudeX-RiyadhAlruqi.png" alt="ClaudeX" width="760"/>

### 75 skills for Claude. One easy install.

ClaudeX is a community pack of ready-to-use skills that make Claude reliably
good at recurring work - designing, researching, shipping code, defending
systems, cleaning up a machine, writing reports, and more. Install the whole
pack as a plugin, or grab a single skill.

**Created by Riyadh-Alruqi & S4udiHa4k3r**

[![Skills](https://img.shields.io/badge/skills-75-8b5cf6.svg)](catalog.md)
[![Categories](https://img.shields.io/badge/categories-12-6366f1.svg)](catalog.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Install](https://img.shields.io/badge/install-1%20command-22d3ee.svg)](INSTALL.md)

</div>

> **Unofficial community project.** ClaudeX is made by the community and is
> **not affiliated with, endorsed by, or produced by Anthropic**. "Claude" is
> Anthropic's product; this pack is simply built to be used with it. Review any
> skill's `SKILL.md` before installing.

---

## What is a skill?

A skill is a small set of instructions - a packaged way of doing one kind of
task well. When your request matches a skill's one-line description, Claude
loads it and follows it for that task. You keep many installed at once; only
the relevant one activates.

## Install in one command

```bash
# Claude Code
/plugin marketplace add S4udiHa4k3r/ClaudeX
/plugin install claudex
```

Prefer a single skill, or using the Claude app? See [INSTALL.md](INSTALL.md)
for uploading one skill or copying folders.

## What's inside

| Category | Skills | Examples |
|----------|-------:|----------|
| Design | 8 | logo-design, color-palette, typography-pairing, ui-mockup |
| Publish | 6 | repo-launch, readme-forge, landing-page, seo-optimize |
| Research | 5 | deep-research, literature-review, fact-check |
| Inspect | 6 | secrets-scan, dependency-audit, code-review, accessibility-audit |
| Thinking | 6 | first-principles, devils-advocate, decision-matrix, pre-mortem |
| Education | 6 | lesson-plan, explainer, quiz-builder, flashcards |
| Communication | 6 | speech-writer, email-draft, hard-conversation, storytelling |
| Development | 8 | debug, refactor, test-strategy, api-design, commit-message |
| Cybersecurity | 7 | threat-model, detection-rules, phishing-analysis, incident-response |
| System | 6 | disk-cleanup, system-update, memory-optimize, backup-plan |
| Reports | 5 | report-builder, data-analysis, data-cleaning, dashboard-design |
| Productivity | 6 | workflow-automation, prompt-optimizer, regex-builder, sql-optimize |

Full list in [catalog.md](catalog.md).

## Who built it

75 skills, built by two people:

| Creator | Share | Skills |
|---------|------:|-------:|
| **RiyadhAlruqi** | 60% | 45 |
| **SaudiRoot** | 40% | 30 |

![RiyadhAlruqi](https://img.shields.io/badge/RiyadhAlruqi-60%25%20%C2%B7%2045%20skills-ff8a2a.svg?style=for-the-badge)
![SaudiRoot](https://img.shields.io/badge/SaudiRoot-40%25%20%C2%B7%2030%20skills-ff5a7a.svg?style=for-the-badge)

## Repository layout

```
ClaudeX/
  skills/<name>/SKILL.md     one folder per skill (the content)
  .claude-plugin/            plugin + marketplace manifest
  assets/                    logo and banner
  catalog.md                 index of every skill
  build_skills.py            regenerates the skills from source
  INSTALL.md                 three ways to install
```

## Add your own

A skill is just `skills/<name>/SKILL.md` with YAML front-matter:

```markdown
---
name: my-skill
description: One sentence saying exactly when to use this skill.
---

# My Skill

Short, actionable guidance for the task.
```

The `description` is what decides when the skill activates - make it specific.
PRs that add or sharpen skills are welcome.

## Credits

ClaudeX is created and maintained by:

- **Riyadh-Alruqi** - creator, design and branding
- **S4udiHa4k3r** - creator and maintainer

Banner, logo and all original content are (c) Riyadh-Alruqi & S4udiHa4k3r.

## License

MIT (c) Riyadh-Alruqi & [S4udiHa4k3r](https://github.com/S4udiHa4k3r).
Not affiliated with Anthropic.

---

<div align="center">

**Star the repo if ClaudeX saves you time.**

Made with care by **Riyadh-Alruqi** & **S4udiHa4k3r**

`claude` `claude-skills` `ai-skills` `productivity` `prompt-engineering`
`developer-tools` `cybersecurity` `design` `automation`

</div>
