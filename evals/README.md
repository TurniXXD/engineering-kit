# Agent evals

Regression tests for the instructions that steer Claude Code: does the right skill load, and do a few hard rules hold. Run them by hand after changing a skill description, the global `CLAUDE.md`, a hook, or the default model.

```bash
evals/run.py --dry-run
```

```bash
evals/run.py
```

```bash
evals/run.py route-bug no-unasked-commit --model sonnet
```

`--dry-run` validates the cases without calling Claude. A real run uses the profile installed in `~/.claude` and consumes the signed-in subscription's usage. The runner removes `ANTHROPIC_*` and cloud provider variables, so it cannot bill an API account through them. CI runs only the offline tests in `tests/test_evals.sh`.

Each case gets a throwaway Git repository, file edits limited to it, and no configured MCP servers. Hooks, plugins, and permission rules from the profile stay active because they are part of what is tested. Grading reads tool calls and files; no model judges the result. Routing cases stop as soon as an expected skill loads.

Exit codes: `0` all passed, `1` a case failed, `2` invalid cases or an incomplete run (login, usage limit, timeout). Output is not deterministic: rerun a failed case by ID before changing a skill because of it.

## Adding a case

Add an object to `cases.json`. When an agent makes a real mistake twice, turn it into a case. This repository is public, so rewrite real prompts without names, clients, or private paths; keep private cases elsewhere and pass `--cases <file>`.

| Key | Meaning |
| --- | --- |
| `id`, `prompt` | Required. The ID is kebab-case. |
| `files`, `dirty` | Committed fixture files, then uncommitted changes on top |
| `expect_skill` | At least one of these skills loads |
| `expect_no_skill` | No skill loads |
| `expect_command`, `forbid_command` | Regular expressions matched against attempted Bash commands |
| `expect_changed`, `expect_unchanged` | Fixture files compared with their starting content |
| `max_turns` | Turn limit, default 4 |

Every case needs a positive expectation, so doing nothing never passes.
