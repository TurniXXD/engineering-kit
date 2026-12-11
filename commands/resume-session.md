---
description: Resume previous work from HANDOFF.md, TODO.md, and git history after verifying every claim against the repository.
argument-hint: "[path to handoff, default HANDOFF.md]"
---

Load and follow the `session-handoff` skill, section "Resume from a handoff". If your runtime cannot load skills by name, read `skills/session-handoff/SKILL.md` in the engineering-kit toolkit.

Handoff: $ARGUMENTS (use `HANDOFF.md` when empty; if none exists, reconstruct state from `TODO.md` and `git log`).

- Verify branch, commits, uncommitted changes, and reported test results before acting.
- Report confirmed, contradicted, and unverifiable claims.
- Stop and ask if the contradictions change the next step; otherwise continue with the recommended next action.
