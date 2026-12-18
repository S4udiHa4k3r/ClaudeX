---
name: secrets-scan
description: Use when checking code or a repo for leaked credentials before committing.
---

# Secrets Scan

- Scan for API keys, tokens, private keys, passwords, and .env files.
- Match known key formats and high-entropy strings.
- Check staged diffs and history, not just the working tree.
- Report file, line, and secret type; never print the full secret.
- Recommend rotation + a pre-commit hook to prevent recurrence.
