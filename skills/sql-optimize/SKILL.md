---
name: sql-optimize
description: Use when a query is slow or needs tuning.
---

# SQL Optimize

- Read the query plan; find the full scans and big sorts.
- Index the columns in joins and filters; verify they're used.
- Select only needed columns; push filters down early.
- Avoid N+1 and correlated subqueries where a join works.
- Re-measure on realistic data, not a tiny sample.
