# Central project template

This repository is the shared starting point for generated projects. Each new project keeps a small local `AGENTS.md` that links to [this central template](https://github.com/TurniXXD/engineering-kit/blob/main/AGENTS.md) and contains only project-specific additions or overrides.

## Default contract

- Read the nearest `AGENTS.md` before editing. Project-local instructions override this template where they intentionally differ.
- Use Next.js 16 with App Router, `proxy.ts`, Node.js 22 or newer, the repository-pinned pnpm (`pnpm@11.6.0` for new projects), strict TypeScript, and Server Components by default.
- Use Tailwind CSS v4 with semantic theme tokens, shadcn-style components, and Radix primitives for new projects. Preserve an existing project's styling stack unless a migration is authorized; do not mix SCSS and Tailwind conventions casually.
- Use Lucide icons, React Hook Form with Zod, next-auth, next-intl, and T3 Env. A project may deviate only through an explicit local override.
- Czech (`cs`) is the default locale. All user-facing text goes through translations.
- Use Zustand only when component state is insufficient.
- Use Playwright for E2E and visual tests, and Jest for unit tests.
- Dynamically load Three.js, `@react-three/fiber`, STL viewers, and other heavy visual features.
- Prefer arrow functions unless a framework API requires a declaration.

## Read only what the task needs

- Frontend structure, imports, components, primitives, naming, types, localization, routes, and SEO: `docs/agent/frontend-and-structure.md`.
- Tailwind, shadcn, Radix, CSS Modules, responsive UI, hover and pointer behavior, forms, accessibility, motion, media, and 3D: `docs/agent/ui-styling-and-media.md`.
- Backend decisions, privacy, API routes, integrations, validation, environments, and libraries: `docs/agent/backend-security-and-data.md`.
- Async behavior, errors, Sentry, and sensitive diagnostics: `docs/agent/async-errors-and-observability.md`.
- Tests, visual regression, CI, dependencies, verification cadence, and completion criteria: `docs/agent/testing-and-done.md`.
- Reusing files under `boilerplate`: `docs/agent/boilerplate-reuse.md`.
- Long or tool-heavy Codex work: `docs/agent/codex-workflow.md`.
- Multi-step lifecycle, persistent state files, and authorization boundaries: `docs/agent/workflows.md`.

## Workflow skills

Load a skill only when its trigger applies. Small fixes need none of them.

- Substantial or multi-session change, or turning an approved plan into tasks: `skills/planning`.
- Committing session work: `skills/git-activity`. Never push or deploy as part of committing.
- Stopping mid-task or resuming previous work: `skills/session-handoff`. Verify handoff claims against the repository.
- Reviewing a diff or pull request: `skills/code-review`.
- Assessing an unfamiliar or inherited repository: `skills/repository-audit`.
- Releasing: `skills/deployment`, only on explicit request and only through the project's `DEPLOY.md`.

Do not preload every reference. Open only the documents relevant to the requested behavior. When another repository references this template, resolve these paths under `https://github.com/TurniXXD/engineering-kit/blob/main/`.

## Durable boundaries

- Keep presentation sites frontend-only unless a concrete product requirement needs a separate backend. Do not add authentication, authorization, 3D, Docker, or copied infrastructure by default.
- Public sites cannot store data in cookies or `localStorage` before consent. Internal or clearly authenticated apps may define another documented policy.
- Use a dedicated API layer; never call `fetch` directly from React components. Treat client input as untrusted and validate it with Zod.
- Keep business logic, provider calls, database access, and parsing out of UI components.
- Reuse existing primitives, tokens, helpers, and project patterns before adding libraries or abstractions.
- Prioritize readability, consistency with the codebase, simplicity, and only then performance when needed.
- Every async UI surface defines loading, empty, error, and populated states.
- Preserve accessible names, labels, keyboard interaction, visible focus, mobile behavior, and low-power fallbacks.
- Preserve unrelated changes and prefer the smallest coherent diff. Avoid broad formatting churn outside the task.
- When touching legacy code, move the touched boundary toward these rules instead of cloning the legacy pattern.
- Do not change domains, deployment roots, production environment variables, DNS, or provider configuration unless the task explicitly authorizes it.

## Work discipline

- Check `boilerplate` before creating configuration or infrastructure, but copy only what the target stack needs.
- Run the narrowest relevant check while iterating. After the last relevant edit, run each required final gate once; rerun only after affected code changes or to confirm a failure fix.
- Keep command output bounded. Summarize success and retain the useful beginning and end of failures with a path to the full log.
- Never commit generated output, logs, secrets, local environment files, or test artifacts.
