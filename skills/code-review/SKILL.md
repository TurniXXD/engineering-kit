---
name: code-review
description: Review a diff, branch, or pull request against project AGENTS.md conventions and for real defects - correctness, security, error handling, types, performance, compatibility, tests, accessibility, dependencies, and environment changes. Reports verified, severity-ranked findings with impact and fix; does not edit code unless asked.
---

# Code review

The goal is to find defects that would hurt users or maintainers, not to restyle the code.

## Scope

1. Determine what is under review: uncommitted changes (`git diff HEAD`), a branch (`git diff <base>...HEAD`), a commit, or a pull request. If unclear, ask.
2. Read the nearest `AGENTS.md` or `CLAUDE.md` and only the referenced documents relevant to the changed areas.
3. Read each changed file in full where the hunk depends on surrounding code, plus direct callers of changed functions and changed public types.

## What to check

- **Correctness:** logic errors, edge cases, off-by-one, null and empty states, races, broken callers of changed signatures.
- **Security:** unvalidated input at trust boundaries, injection, authorization gaps, secrets in code or logs, unsafe deserialization, SSRF, open redirects, personal data in diagnostics.
- **Error handling:** silent failures, swallowed promises, missing loading, empty, and error states in async UI, errors that leak internals.
- **Type safety:** `any`, unchecked casts, non-null assertions hiding real nulls, schema and type drift.
- **Performance:** N+1 queries, unbounded loops or payloads, heavy client bundles, missing pagination; only where measurable impact is plausible.
- **Compatibility:** changed public API, config, database schema, URLs, or storage formats without migration.
- **Tests:** changed behavior without tests, tests that cannot fail, deleted or skipped tests, weakened assertions or thresholds.
- **Accessibility (UI changes):** accessible names, labels, keyboard support, focus visibility, contrast regressions.
- **Dependencies:** new packages, their necessity, maintenance status, license, and lockfile consistency.
- **Environment:** new variables missing from `.env.example`, validation, or deployment docs; client exposure of private values.
- **Project conventions:** deviations from `AGENTS.md` that have practical consequences. Unnecessary abstractions count when they add indirection without a second consumer.

## Verify before reporting

For each candidate finding, reread the code path and confirm the failure scenario. Run a focused test or command when cheap. Drop anything you cannot support with a concrete scenario. Never invent findings, and do not pad the list with style preferences.

## Report

Rank most severe first. For each finding:

```text
[severity] path/to/file.ts:42 - <one-line defect>
Explanation: <what is wrong>
Impact: <concrete failure scenario: inputs or state -> wrong result>
Fix: <recommended correction>
```

Severities: `critical` (exploitable, data loss, outage), `high` (wrong behavior in common paths), `medium` (edge-case bug, missing test for changed behavior), `low` (maintainability issue with real cost). Put optional nits in a separate short list, or omit them.

End with what was not reviewed and which checks were run. If nothing survived verification, say so plainly.

## Repeated mistakes

When a verified finding is the same kind of mistake as an earlier one (check `git log`, earlier review comments, and the current session; do not assume), add one line under the report: the recurring mistake, where it happened before, and the smallest lasting prevention. Prefer a test, lint rule, or hook when the mistake can be detected mechanically; otherwise propose one sentence for the project's `AGENTS.md` or `CLAUDE.md`. If a rule already exists, propose enforcing or rewording it, not repeating it. Write the change only when the user agrees.

Do not modify the reviewed code unless the user asks. When asked to apply fixes, fix one finding at a time and rerun the relevant check.
