# Boilerplate reuse

Read this document when generating a project or adding configuration, CI, observability, visual tests, hooks, environments, or Docker.

Treat `boilerplate` as templates, not a folder to copy wholesale.

## New projects

- Create a local `AGENTS.md` that links to [the central template](https://github.com/TurniXXD/engineering-kit/blob/main/AGENTS.md) and contains only local additions or overrides.
- Add `.gitignore` from `boilerplate/.gitignore`, copying only sections for stacks the project uses.
- Omit Python, Rust, Go, backend, Docker, and infrastructure rules when those stacks are absent.

## Tooling

- Reuse `boilerplate/.husky/pre-commit` and `boilerplate/.husky/commit-msg` when the project uses Git hooks.
- Reuse only required Husky, lint-staged, Prettier, commitlint, and ESLint dependencies and scripts from `boilerplate/package.json` and `boilerplate/commitlint.config.cjs`.
- Start TypeScript and Next.js projects from `boilerplate/eslint.config.mjs` and adapt paths only when structure requires it.
- Start visual regression from `boilerplate/playwright.visual.config.ts`. Its initial locale is `en`; update locales and locale-aware paths before broad use.

## Sentry, CI, and environments

- When Sentry is required, implement the complete pattern in `boilerplate/sentry/README.md`: shared configuration, logger, API helper, browser, Node.js, Edge, instrumentation, source maps, and environment variables.
- Start CI from `boilerplate/.github/workflows/ci.yml`. Match commands to the target stack and omit jobs for absent stacks.
- Start environment examples from `boilerplate/.env.example` and include only variables the application uses.

## Docker

Use `boilerplate/dockerfiles` only when Docker is required. Copy only templates for stacks present in the project: `nextjs.Dockerfile`, `python-be.Dockerfile`, `rust-be.Dockerfile`, or `go-be.Dockerfile`.

Do not add backend Dockerfiles to a landing page or simple presentation site.
