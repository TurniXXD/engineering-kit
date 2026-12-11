---
description: Deploy strictly through the project's DEPLOY.md runbook with verification, impact review, explicit production approval, and post-deploy checks.
argument-hint: "<environment>"
---

Load and follow the `deployment` skill. If your runtime cannot load skills by name, read `skills/deployment/SKILL.md` in the engineering-kit toolkit.

Target environment: $ARGUMENTS

- Without a valid `DEPLOY.md` Release section for this environment, stop and offer to draft a runbook. Never invent commands.
- Show the SHA, impact, migrations, configuration changes, and rollback before releasing.
- Production requires my explicit confirmation in this session, even if I invoked this command.
- Run only the documented commands, then run every documented health check and report the result.
