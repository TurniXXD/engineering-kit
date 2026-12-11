---
description: Inspect the working tree and propose safe, logically grouped commits with explanatory messages; commit only after approval, never push.
argument-hint: "[optional focus or 'authorized' to commit without a second confirmation]"
---

Load and follow the `git-activity` skill. If your runtime cannot load skills by name, read `skills/git-activity/SKILL.md` in the engineering-kit toolkit.

Extra input: $ARGUMENTS

1. Inspect status, staged and unstaged diffs, and recent log.
2. Separate this session's changes from pre-existing or other agents' changes.
3. Flag secrets, local configuration, and generated files.
4. Propose commit groups with subject, body, and explicit file lists.
5. Wait for my approval before staging or committing, unless I already authorized committing in this session.
6. Never push, deploy, rewrite history, or stage with `git add -A` or `git add .`.
