---
description: Review the current changes, a branch, or a pull request for verified defects and report severity-ranked findings without editing code.
argument-hint: "[base ref, branch, commit, or PR; default uncommitted changes]"
---

Load and follow the `code-review` skill. If your runtime cannot load skills by name, read `skills/code-review/SKILL.md` in the engineering-kit toolkit.

Review target: $ARGUMENTS (uncommitted changes against `HEAD` when empty).

Report only findings you verified, ranked by severity, each with file and line, explanation, impact, and recommended fix. Do not modify code unless I ask.
