---
name: code-review
description: Use when reviewing a diff or PR for correctness, security, and clarity.
---

# Code Review

- Read the change against its intent; check edge cases and error paths.
- Flag injection, auth, and data-exposure risks first.
- Look for N+1 queries, needless allocations, and race conditions.
- Prefer concrete, minimal suggestions over style nits.
- Rank findings by severity; separate must-fix from nice-to-have.
