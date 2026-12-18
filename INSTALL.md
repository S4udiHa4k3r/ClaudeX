# Installing ClaudeX

ClaudeX is a collection of standalone skills. Each skill is a folder under
`skills/<name>/` containing a `SKILL.md`. There are three ways to use them -
pick whichever matches how you run Claude.

> ClaudeX is an unofficial community project and is not affiliated with
> Anthropic. Review a skill's `SKILL.md` before you install it.

---

## Option 1 - Claude Code plugin (easiest, all skills at once)

If you use Claude Code, add this repo as a plugin marketplace and install it:

```bash
# in Claude Code
/plugin marketplace add S4udiHa4k3r/ClaudeX
/plugin install claudex
```

All 70+ skills become available. Update later with:

```bash
/plugin marketplace update claudex
```

---

## Option 2 - Upload a single skill to claude.ai

Use this when you only want one or two skills in the Claude app.

1. Zip the skill folder you want, e.g. `skills/logo-design/`, so the zip has
   `SKILL.md` at its top level (or inside one folder).
2. In claude.ai, open **Settings -> Capabilities -> Skills** and upload the zip.
3. The skill triggers automatically when your request matches its description.

To grab one folder without cloning everything:

```bash
# download just one skill folder
npx degit S4udiHa4k3r/ClaudeX/skills/logo-design logo-design
zip -r logo-design.skill logo-design
```

---

## Option 3 - Clone and copy

```bash
git clone https://github.com/S4udiHa4k3r/ClaudeX
# copy any skills you want into your own skills directory,
# or point your tooling at ClaudeX/skills
```

---

## How skills work

A skill is instructions, not code. When your request matches a skill's
one-line `description`, Claude loads that skill's `SKILL.md` and follows it for
that task. You can keep as many as you like installed at once; only the
relevant one activates.

Browse everything in [catalog.md](catalog.md).
