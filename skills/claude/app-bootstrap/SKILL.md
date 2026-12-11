---
name: app-bootstrap
description: Bootstraps a new app, website, backend, service, API, bot or automation from the user's engineering-kit and existing infrastructure instead of from scratch. Use before creating any new project or adding a new deployable service, even a small one.
---

# App bootstrap

The canonical standards and boilerplate live in `~/work/test/engineering-kit` (GitHub `TurniXXD/engineering-kit`). Infrastructure patterns live in `~/work/test/rpi-infra`, `~/work/test/server-infra` and `~/work/test/agents-infra`. Reuse real files; never re-invent them.

## Steps

1. **Check availability.** `ls ~/work/test/engineering-kit`. If missing, stop and tell the user explicitly; do not continue from memory. Note `git -C ~/work/test/engineering-kit log -1 --oneline` and whether it has uncommitted changes (they belong to someone else; read, do not touch).
2. **Read the contract.** `engineering-kit/AGENTS.md`, then only the `docs/agent/*.md` files the project needs (`frontend-and-structure`, `ui-styling-and-media`, `backend-security-and-data`, `async-errors-and-observability`, `testing-and-done`, `boilerplate-reuse`).
3. **Clarify only what changes the stack**: project type (presentation site, app, backend, bot, automation), runtime target (Vercel, server Docker, RPi ARM64), data/auth needs, locales. Presentation sites stay frontend-only (kit rule).
4. **Select integrations per need** from what exists:

   | Need | Source |
   | --- | --- |
   | Next.js app defaults, lint, commitlint, husky | `boilerplate/package.json`, `eslint.config.mjs`, `commitlint.config.cjs`, `.husky/` |
   | Env template | `boilerplate/.env.example` (T3 Env per kit contract) |
   | Sentry and error logging | `boilerplate/sentry/` (read its `README.md`) |
   | Docker image | `boilerplate/dockerfiles/{nextjs,go-be,python-be,rust-be}.Dockerfile` |
   | CI | `boilerplate/.github/workflows/ci.yml` |
   | Visual tests | `boilerplate/playwright.visual.config.ts` |
   | Planning, handoff, deploy docs | `templates/{PLAN,TODO,HANDOFF,DEPLOY}.md` |
   | Secrets | Infisical (`rpi-infra/stacks/infisical`, `rpi-infra/docs/secrets.md`) |
   | Deploy | Komodo (`rpi-infra/stacks/komodo`) or Vercel; follow the target's `DEPLOY.md` |
   | Monitoring, logs, health | `rpi-infra/monitoring/README.md`, `server-infra` Prometheus/Loki/Grafana |

   The kit has no boilerplate for auth, database, structured logging library, health endpoints or Komodo config. For those, follow the kit docs and copy patterns from an existing repo that already does it (for example `watcher-agents`, `business-agents`, `personal-web`), and say which.
5. **Create the project**: copy only what the stack needs, adapt names and versions, add a short local `AGENTS.md` that links the central kit `AGENTS.md` and lists only project-specific overrides.
6. **Verify**: install, lint, typecheck, tests, build. Docker: `docker build` only if the user agrees to use the local daemon.
7. **Never** modify engineering-kit itself, deploy, create cloud resources, or add real secrets.

## Report (in Czech)
- Source boilerplates used, with kit paths and kit commit.
- Integrations included and omitted, with the reason for each.
- Adaptations made to copied files.
- Patterns copied from other repos.
- Verification run and results; what was not verified.
