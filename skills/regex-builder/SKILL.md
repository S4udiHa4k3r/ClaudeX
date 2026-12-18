---
name: regex-builder
description: Use when writing or debugging a regular expression.
---

# Regex Builder

- Write down the exact strings to match and to reject.
- Build incrementally; test against both sets at each step.
- Prefer explicit character classes over broad wildcards.
- Anchor and escape deliberately; watch catastrophic backtracking.
- Comment the final pattern so the next reader survives.
