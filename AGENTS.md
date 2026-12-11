# Working agreement — CloudOps and FinanceTracker

Updated 2026-12-01.

## Project and sources

- This repository contains the cloud/platform curriculum, operating documentation, platform tooling, and progress records.
- Use the existing FinanceTracker application as the workload throughout the roadmap and in worked examples. The checkout is at `/home/user/PycharmProjects/FinanceTracker` in this workspace and `/Users/sarathts/PycharmProjects/FinanceTracker` on the original Mac.
- Read FinanceTracker's own `AGENTS.md` before working there; read its `PROJECT_PLAN.md` before structural application changes. Keep application code, Dockerfiles, and application CI in that repository. Keep curriculum progress here; document the owning repository for each deliverable.
- Start each session by reading [STATUS.md](STATUS.md), the current entry in [WEEKLY_STUDY_PLAN.md](WEEKLY_STUDY_PLAN.md), and the relevant milestone files and supporting documents.
- The user's current instructions take precedence. The 26-week schedule governs the order of study. The longer Runway plan provides reference material.

## Milestone workflow

1. Use M00 to audit the existing application. Sequence scoped work by the weekly plan and satisfy technical dependencies before implementation. A week may verify part of several milestones, and a milestone can stay open beyond the six-month plan.
2. Use the `FinanceTracker tasks` section in each milestone for its acceptance criteria. Record agreed scope changes and their reasons in the milestone file. Check an optional section review after using or reviewing the supporting material.
3. Explain the required concept in plain language. For learning exercises, let the learner attempt the task first and offer hints or review. Verify work through builds, health checks, application use, logs, and focused tests. Treat the weekly Python prompts as optional self-study.
4. Use actual observations and the bounded exercises scheduled in disposable lab environments. Label each case as an observed finding or controlled exercise. Preserve the live FinanceTracker stack and data during all practice.
5. Adapt example services and deployment units to FinanceTracker. For example, its existing `/health` is a liveness starting point, not proof of database readiness. A Compose deployment does not need an unused bare-Uvicorn systemd unit; document any replacement and verify it on the eventual target.
6. New tasks start as `- [ ]`. Mark a task `- [x]` only after its requirements are fulfilled and verified. A blocked or unverified task stays unchecked. Record a reason and follow-up destination for any agreed change that moves a requirement to another milestone.
7. Mark a milestone complete only when all its required tasks are checked and all its applicable acceptance criteria have been verified. Source inspection alone does not verify learner competence, deployed cloud controls, or remote repository settings.

## Progress tracking

- Use the `FinanceTracker tasks` checkboxes for milestone completion and task counts. Track weekly checkpoints and optional section reviews separately in [STATUS.md](STATUS.md).
- Update `STATUS.md` after each completed task, in the same change that checks the corresponding box. Record what passed, the evidence, and the repository where checks ran. Also update the summary when a milestone starts, a blocker changes the next step, or an agreed scope change affects the counts.
- When checking an optional section review, update its total in `STATUS.md` in the same change.
- When a week starts or finishes, update its tracker entry and record the attempt, a blocker or diagnosis, and the pass evidence. Record any Python practice the learner chooses to share. Keep the weekly box unchecked while its pass check or independent explanation is unverified.
- Use the local date (`Asia/Dubai`) for verification records. Link to actual artifacts, tests, or workflow runs when available. Keep private application records, credentials, and full environment dumps out of tracking files.

## Working with the existing runtime

- Preserve FinanceTracker's PostgreSQL data and existing user changes. Do not run `docker compose down -v`, volume pruning, database resets, data-changing tests against the live database, or automatic teardown.
- Begin with read-only inspection. Docker commands and writes outside this workspace may require environment approval; request the actual necessary command when that boundary is reached. Do not copy the application here to bypass a write restriction.
- FinanceTracker currently uses FastAPI, Vue 3/TypeScript/Vite, PostgreSQL, and Docker Compose. Recheck actual configuration before relying on stored ports or service status.
- Current local defaults: frontend `5173`, host API `8001` mapped to container `8000`, database `5432`. Containers address PostgreSQL as `db:5432`; a browser's `localhost` refers to the browser's machine.
- FinanceTracker has development Compose and a production Compose configuration with Caddy serving the built Vue frontend and proxying `/api` to FastAPI. Verify production URLs, TLS, readiness, process signals, secrets, backups, and network exposure at the relevant milestones.
- AWS is the recorded first deployment target. Before provisioning, resolve account access, budget, region, domain/HTTPS plan, and existing-data migration requirements as the README requires. No cloud resources were provisioned during setup on 2026-10-24.
- Never use credentials discovered in notes or print secret files. The setup audit recorded an AWS credential finding in `Note.txt`. A local scan of the staged and working copies on 2026-12-09 returned zero AWS credential matches. Revocation or rotation of the credentials reported during setup remains unverified. Keep only the finding in progress records, never the values.
- Preserve unrelated edits. Do not commit, push, provision, or publish merely to update local progress; perform these when needed within the user's authorized scope.
