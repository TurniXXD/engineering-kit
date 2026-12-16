# engineering-kit

Shared development rules, workflow skills, templates, and boilerplate for projects built with coding agents. It works with Claude Code, Codex, and the pi coding agent, and the Markdown stays readable without any of them.

## What it provides

| Part | Path | Purpose |
| --- | --- | --- |
| Rules | `AGENTS.md`, `docs/agent/` | Universal stack defaults and boundaries, routed to focused documents |
| Skills | `skills/` | Workflow procedures loaded on demand (planning, commits, handoff, deployment, review, audit) |
| Commands | `commands/` | Thin slash-command entry points that delegate to skills |
| Templates | `templates/` | `PLAN.md`, `TODO.md`, `HANDOFF.md`, `DEPLOY.md` |
| CLI | `bin/agents-md` | Install, update, status, uninstall, repository snapshot, TODO lint |
| Adapters | `adapters/` | Runtime-specific notes and the optional Claude Code status line |
| Evals | [evals/](evals/README.md) | Manual regression tests for skill routing and agent rules |
| Boilerplate | `boilerplate/` | Project configuration templates (unchanged by the toolkit) |

`skills/` and `templates/` are the single source of truth. Skill folders reference templates through relative symlinks, and runtimes receive links or copies of those folders. Nothing is maintained twice.

## Skills and commands

| Skill | Use when | Command |
| --- | --- | --- |
| `planning` | Substantial or multi-session change; converting an approved plan into tasks | `/plan`, `/do-todo` |
| `git-activity` | Committing session work with explanatory messages | `/log-session` |
| `session-handoff` | Stopping mid-task or resuming previous work | `/resume-session` |
| `code-review` | Reviewing a diff, branch, or pull request | `/review` |
| `repository-audit` | Assessing an unfamiliar, legacy, or generated repository | `/audit` |
| `deployment` | Releasing through a project `DEPLOY.md` runbook | `/deploy` |

Commands differ per runtime: Claude Code and Pi use `/plan`; Codex uses `/prompts:plan` or the skill directly as `$planning`. See [docs/agent/workflows.md](docs/agent/workflows.md) for the lifecycle and when each step is worth it.

## Compatibility

| Capability | Claude Code | Codex | Pi |
| --- | --- | --- | --- |
| Reads `AGENTS.md` | Yes, when no `CLAUDE.md` exists; otherwise `@AGENTS.md` import | Yes | Yes (also `CLAUDE.md`) |
| Skill location used by installer | `~/.claude/skills`, `.claude/skills` | `~/.agents/skills`, `.agents/skills` | `~/.agents/skills`, `.agents/skills` (shared with Codex) |
| Commands | `~/.claude/commands`, `.claude/commands` | `~/.codex/prompts` (global only, deprecated by Codex) | `~/.pi/agent/prompts`, `.pi/prompts` |
| Explicit skill invocation | `/<skill>` | `$<skill>` | `/skill:<skill>` |
| Status line | Optional script in `adapters/claude/statusline` | Not provided | Not provided |

Shared across runtimes: every `SKILL.md`, every template, command bodies (only `description`, `argument-hint`, and `$ARGUMENTS` are used, which all three support), and the CLI. Runtime-specific: target directories, invocation syntax, and the status line. Details and caveats: [Claude Code](adapters/claude/README.md), [Codex](adapters/codex/README.md), [Pi](adapters/pi/README.md).

## Installation

Requirements: bash (3.2 or newer), git, and standard POSIX tools on macOS or Linux. Copy mode also needs `shasum` or `sha256sum`. The status line needs `jq`.

```bash
git clone https://github.com/TurniXXD/engineering-kit.git ~/engineering-kit
```

Preview, then install globally for all runtimes as symlinks:

```bash
~/engineering-kit/bin/agents-md install --dry-run
```

```bash
~/engineering-kit/bin/agents-md install
```

Optionally put the CLI on `PATH`:

```bash
ln -s ~/engineering-kit/bin/agents-md ~/.local/bin/agents-md
```

Common variants:

```bash
agents-md install --runtime claude,pi
```

```bash
agents-md install --project . --runtime codex --only planning,do-todo
```

Project installs copy files by default so the result can be committed and shared; global installs link by default so `git pull` updates them. Override with `--mode link|copy`.

### Updating

With link mode, `git pull` in the toolkit updates content immediately. Run `agents-md update` afterwards to add new skills or commands, refresh copies, and remove items deleted from the toolkit. `--only <name>` updates a single item without touching the rest.

### Status

```bash
agents-md status
```

States: `ok`, `outdated` (copy differs from toolkit), `modified` (edited after install), `missing`, `foreign` (path now points elsewhere), `broken` (toolkit moved). `--json` gives machine-readable output. The exit code is 1 when any entry needs attention.

### Uninstalling

```bash
agents-md uninstall
```

Only files listed in the manifest are removed. Modified copies are kept unless you pass `--force`, which backs them up first. `--runtime` and `--only` narrow the removal.

### How ownership works

- The manifest (`~/.local/state/agents-md/manifest.tsv`, or `<project>/.agents-md/manifest.tsv`) lists every toolkit-managed path with its mode and content hash.
- An existing path not in the manifest is user-managed. Install reports it as a conflict, leaves it untouched, and exits with code 3.
- `--force` moves the existing path into `<state>/backups/<timestamp>/` before replacing it. Backups are never placed inside skill directories, where runtimes would discover them.
- In Claude Code a skill shadows a command of the same name. The installer treats that as a conflict too.
- Repeated installs are idempotent: unchanged entries report `keep`.
- No credentials, tokens, or runtime authentication state are read or copied.

Exit codes: `0` success, `1` error, drift, or lint problems, `2` usage error, `3` completed with skipped conflicts.

## Developer utilities

```bash
agents-md snapshot --json
```

Read-only summary of branch, HEAD, upstream ahead and behind, linked worktree, staged, unstaged, untracked, and conflicted counts, stashes, changed files that look like secrets or local configuration, and the presence and task counts of `PLAN.md`, `TODO.md`, `HANDOFF.md`, and `DEPLOY.md`. Used by the commit and handoff skills.

```bash
agents-md todo-lint TODO.md
```

Validates task IDs, statuses, dependencies, blockers, and completed-task checklists against [the TODO format](skills/planning/references/todo-format.md).

## Example project setup

```text
my-app/
├── AGENTS.md      # links to the central template, adds local overrides only
├── CLAUDE.md      # optional; contains "@AGENTS.md" if the project needs Claude-only additions
├── DEPLOY.md      # from templates/DEPLOY.md, filled with real commands
├── PLAN.md        # only while a substantial change is in flight
└── TODO.md        # tasks derived from PLAN.md
```

A local `AGENTS.md`:

```markdown
# my-app

Follows the [central template](https://github.com/TurniXXD/engineering-kit/blob/main/AGENTS.md).

## Local overrides

- Deployment: see DEPLOY.md.
```

## Adding a skill

1. Create `skills/<name>/SKILL.md` with `name` (matching the folder; lowercase, digits, hyphens) and a `description` under 1024 characters that says when to use it and when not to.
2. Keep frontmatter to portable fields (`name`, `description`, optionally `license`, `metadata`). Put runtime-specific metadata in the adapter, not the shared skill.
3. Put long reference material in `skills/<name>/references/` and link templates with relative symlinks into `templates/`.
4. Add a command in `commands/<name>.md` only when a user-triggered entry point is useful. It starts with `Load and follow the \`<skill>\` skill.`
5. Route to it from `AGENTS.md` with one line, then run `tests/run.sh`.
6. If the trigger matters, add a case to `evals/cases.json` and run it.

## Adding a runtime adapter

1. Read the runtime's current documentation for instruction files, skills, and commands.
2. Add its directories to `skill_dir` and `command_dir` in `lib/targets.sh` and its name to the `--runtime` parser in `bin/agents-md`.
3. Document discovery paths and caveats in `adapters/<runtime>/README.md` and add a column to the compatibility table.
4. Add install and uninstall cases to `tests/test_install.sh`.

## Security considerations

- Skills and commands are instructions that agents execute. Review changes to them like code.
- `DEPLOY.md`, `HANDOFF.md`, and commit messages must never contain credentials. The skills reference secret locations instead of values.
- `snapshot` flags `.env` files, keys, and credential-like paths before staging; it is a heuristic, not a secret scanner.
- The status line reads only documented stdin data and local git. It does not read keychains, OAuth tokens, or undocumented endpoints.
- The toolkit has no telemetry, daemon, or network access.

## Tests

```bash
tests/run.sh
```

Covers installation, repeated installation, dry runs, conflicts, backups, the Claude skill-command shadow check, copy-mode drift, update pruning, uninstallation that preserves user files, usage errors, missing git, snapshot JSON, TODO lint, status line output, the eval runner against a stub, and documentation links and metadata. ShellCheck runs when installed. CI runs the suite on Ubuntu and macOS.

## Attribution

Workflow concepts for `/do-todo`, `git-activity`, `/log-session`, `DEPLOY.md`, and the snapshot utility are adapted from [chemix/architect](https://github.com/chemix/architect) under the MIT License. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Shared Claude skills

`skills/claude/` contains the Claude skill library migrated from dotfiles-macos,
including each skill's scripts, references and other support files. It is separate
from the six toolkit workflow skills installed by `bin/agents-md`.

Mac Home Manager links this library from its local engineering-kit checkout. The
agent VM uses agents-infra's hourly updater to fetch public `main`, retain immutable
revisions and link `~/.claude/skills/<name>` as its unprivileged agent user. Publish
reviewed changes on `main` for distribution; local branches are not uploaded or
merged automatically. Existing sessions should be reopened after updates.

`commands/claude/` holds generic Claude Code commands copied from
[davila7/claude-code-templates](https://github.com/davila7/claude-code-templates)
under the MIT License. They use Claude-only frontmatter and inline shell, so
`bin/agents-md` does not install them for other runtimes. Mac Home Manager links each
one to `~/.claude/commands/<name>.md`; the agent VM updater links skills only.

Only generic skills and commands belong in this public library. Claude instructions,
personal context, settings, agents, hooks and personal commands live in **private**
agents-infra under `config/claude/user/`. OAuth sessions, MCP tokens and plugin caches stay outside Git.
Some skills require separate tools or Python dependencies; synchronizing their
source does not install these dependencies or authenticate external services.
