---
description: Convert an approved PLAN.md into an actionable TODO.md, merging with existing tasks without losing IDs, statuses, or notes.
argument-hint: "[path to plan, default PLAN.md]"
---

Load and follow the `planning` skill, section "Decompose into TODO.md", and its `references/todo-format.md`. If your runtime cannot load skills by name, read `skills/planning/SKILL.md` in the engineering-kit toolkit.

Source plan: $ARGUMENTS (use `PLAN.md` when empty).

- Inspect the current implementation before creating or updating tasks.
- Preserve existing task IDs, completed tasks, History, and user Notes.
- Mark tasks Completed only when the repository confirms their acceptance criteria.
- Write only `TODO.md`. Do not change the plan or source code, and do not commit.
- Run `agents-md todo-lint` if available and report the result.
