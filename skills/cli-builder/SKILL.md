---
name: cli-builder
description: Use when designing a command-line tool's interface.
---

# CLI Builder

- Design around verbs and clear subcommands.
- Sensible defaults; make the common case one command.
- Helpful --help, clear errors, and a non-zero exit on failure.
- Read from stdin and write clean stdout for piping.
- Keep output human-readable, with a --json mode for tooling.
