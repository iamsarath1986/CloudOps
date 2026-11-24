# Working agreement — CloudOps and FinanceTracker

Updated: 2026-10-24.

## Project and sources

- This repository contains the cloud/platform curriculum, operating documentation, platform tooling, and progress records.
- Reuse the existing application at `/Users/sarathts/PycharmProjects/FinanceTracker`. Do not create a replacement Runway application, `cargo-api`, or `carrier-sim` to satisfy examples in the curriculum.
- Read FinanceTracker's own `AGENTS.md` before working there; read its `PROJECT_PLAN.md` before structural application changes. Keep application code, Dockerfiles, and application CI in that repository. Keep curriculum progress here; document the owning repository for each deliverable.
- Start each session by reading `progress/current.md`, the active `progress/MNN.md`, its source file in `milestones/`, and relevant root supporting documents.
- The user's current instructions take precedence. The current execution plan at the top of `README.md` governs adaptations; the original Runway sections below it are reference material.

## Milestone workflow

1. Work through M01–M22 in dependency order, one active implementation milestone at a time. Audit M00 prerequisites against the existing application rather than rebuilding it. M00 remains open until applicable gaps are verified or explicitly deferred with a reason.
2. At milestone start, record scope, FinanceTracker equivalents, measurable completion criteria, deliverables, dependencies, and known gaps in `progress/MNN.md`. Preserve the source milestone files as the curriculum.
3. Explain the concept needed for the next concrete step in plain language, implement or guide that step, and verify real behavior. Use builds, health checks, application use, logs, and focused tests as evidence.
4. Retain the practical approach already established in `README.md`: no mandatory quizzes, standalone homework, or deliberate failure drills. Do not fabricate incidents to satisfy a template. Record real findings as findings; reserve incident reports for actual incidents or explicitly requested isolated drills.
5. Adapt example services and deployment units to FinanceTracker. For example, its existing `/health` is a liveness starting point, not proof of database readiness. A Compose deployment does not need an unused bare-Uvicorn systemd unit; document any replacement and verify it on the eventual target.
6. Mark a deliverable complete only with evidence. Separate implemented, verified, deferred, and not started. Source checks that were replaced or deferred must have a reason and an explicit destination when follow-up is needed.
7. Close a milestone only when its recorded applicable criteria pass and remaining gaps are resolved or explicitly deferred. Update both progress files, then start the next milestone. Do not mark learner competence, cloud controls, or remote repository settings verified from source inspection alone.

## Daily progress — required

- Canonical paths are **`progress/current.md`** and **`progress/MNN.md`** (lowercase directory, uppercase milestone ID). Use the existing directory; do not create a second `Progress/` tree.
- Update both files during every working session and before the final response. Create a milestone log when that milestone starts.
- `current.md` holds the active milestone, overall status, roadmap status, current evidence, blockers/dependencies, and the exact next action.
- `MNN.md` holds the milestone's agreed scope/checklist, acceptance criteria, decisions, verification evidence, and an append-only dated session history. Add a separate entry for a later session on the same date; do not erase earlier outcomes.
- Use the user's local date (`Asia/Dubai`) for daily entries. Record what changed, commands/checks and outcomes, unresolved items, and the next step. Never invent hours, costs, results, or earlier progress.
- Link to actual artifacts and record the repository where a command ran. Avoid copying private application records, secrets, full environment dumps, or unnecessary network identifiers into progress logs.

## Working with the existing runtime

- Preserve FinanceTracker's PostgreSQL data and existing user changes. Do not run `docker compose down -v`, volume pruning, database resets, data-changing tests against the live database, or automatic teardown.
- Begin with read-only inspection. Docker commands and writes outside this workspace may require environment approval; request the actual necessary command when that boundary is reached. Do not copy the application here to bypass a write restriction.
- FinanceTracker currently uses FastAPI, Vue 3/TypeScript/Vite, PostgreSQL, and Docker Compose. Recheck actual configuration before relying on stored ports or service status.
- Current local defaults: frontend `5173`, host API `8001` mapped to container `8000`, database `5432`. Containers address PostgreSQL as `db:5432`; a browser's `localhost` refers to the browser's machine.
- Existing Docker configuration is a development baseline, not verified production configuration. Production frontend serving, external URLs/CORS, readiness, process signals, secrets, backups, and network exposure need evidence as the relevant milestones progress.
- AWS is the recorded first deployment target. Before provisioning, resolve account access, budget, region, domain/HTTPS plan, and existing-data migration requirements as the README requires. No cloud resources were provisioned during setup on 2026-10-24.
- Never use credentials discovered in notes or print secret files. `Note.txt` contains plaintext AWS credentials found during setup; revocation/rotation has not been verified. Keep only the finding in progress records, never the values.
- Preserve unrelated edits. Do not commit, push, provision, or publish merely to update local progress; perform these when needed within the user's authorized scope.
