# Claude Code adapter

Verified against the Claude Code documentation on skills, memory, and status line (November 2026).

## Discovery

| Item | Global | Project |
| --- | --- | --- |
| Instructions | `~/.claude/CLAUDE.md` | `AGENTS.md` is read directly when no `CLAUDE.md` or `CLAUDE.local.md` exists in the working directory or above it; otherwise add `@AGENTS.md` to `CLAUDE.md` |
| Skills | `~/.claude/skills/<name>/SKILL.md` | `.claude/skills/<name>/SKILL.md` |
| Commands | `~/.claude/commands/<name>.md` | `.claude/commands/<name>.md` |

`CLAUDE_CONFIG_DIR` overrides `~/.claude`. Claude Code does not read `.agents/skills`, so `agents-md install --runtime claude` links or copies skills into the Claude directories. Symlinked skill directories are supported.

## Naming caveats

- A skill and a command with the same name resolve to the skill. The installer reports this as a conflict ("would shadow") instead of hiding an existing command.
- If a built-in command shares a name with a toolkit command, the built-in may win. Invoke the skill directly instead, for example `/code-review`.

## Project instructions

Projects that already have `CLAUDE.md` keep it and import the shared file:

```markdown
@AGENTS.md
```

## Optional status line

`adapters/claude/statusline/statusline.sh` prints model, effort, context usage, git branch and dirty count, worktree, directory, session duration, and the 5-hour and 7-day rate-limit usage when Claude Code provides them.

- Data comes only from the documented stdin JSON and local `git`. It reads no credentials and makes no network calls.
- Requires `jq`. Without it the script prints a short notice.
- Running subagents are not shown: the documented input exposes only `agent.name` for `--agent` sessions, and transcript layouts are not a supported interface.

It is never installed automatically. To enable it, add this to `~/.claude/settings.json` with the absolute path of your checkout:

```json
"statusLine": {
  "type": "command",
  "command": "/absolute/path/to/engineering-kit/adapters/claude/statusline/statusline.sh",
  "refreshInterval": 10
}
```

Remove the block to disable it.
