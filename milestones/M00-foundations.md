# Milestone M00 — Engineering Foundations and the FinanceTracker Audit

*Phase 00 · ~3 weeks · Months ~0–1 · Prerequisites: none · Unlocks: M01 (Linux and networking), M06 (containers can be pulled forward from here)*

## FinanceTracker tasks

- [ ] Read FinanceTracker’s repository instructions and verify its local Compose startup, service and port mapping, and browser-to-API path.
- [ ] Verify the API health response, read-only PostgreSQL connectivity, and which volume persists the database.
- [ ] Run the existing tests and apply migrations against a disposable database. Record how the test environment is isolated from live data.
- [ ] Verify the repository’s CI checks and applicable merge controls. Record the observed settings and a workflow result.
- [ ] Record production-baseline gaps, their owning repositories, and the milestones where they will be addressed.

## Why this phase exists

- [ ] **Optional section review.** Identify the FinanceTracker goal this phase supports.

The JD asks you to *"ensure process and enhancement specifications are translated into effective programs with error-free code using enterprise development tools, methods, and languages"* and to *"publish and maintain high-quality documentation … within standard templates and documentation guidelines"*. Before any cloud resource exists, you need three things every later phase stands on:

1. **A repository with enforced discipline** — branch protection, required checks, a decision record. Every later artefact (Terraform, pipelines, runbooks, incident records) lives here, and the JD's "Git … automated testing" requirement starts here.
2. **An existing workload to operate** — FinanceTracker already has a Vue frontend, FastAPI backend, and PostgreSQL. Transactions, recurring entries, budgets, and the dashboard provide real paths for deployment and operations work.
3. **The documentation habit** — ADRs and a README written from day one, because documentation written later is fiction.

It is first because nothing depends on the cloud yet, and because a clean foundation is far cheaper than a retrofit.

## Concepts to learn

- [ ] **Optional section review.** Connect the concepts needed for this phase to a FinanceTracker task.

- **Git's object model**: blob, tree, commit, ref. Once you see that a branch is a movable pointer and a commit is an immutable snapshot with a parent hash, `rebase`, `reflog`, `cherry-pick` and `bisect` stop being scary. Understand *why* rebasing a shared branch rewrites hashes and breaks collaborators.
- **Trunk-based development** vs long-lived branches: integration pain grows with branch age. Short-lived branches, small PRs, required checks.
- **Branch protection, CODEOWNERS, required status checks, signed commits** — the enterprise controls around a repository, and what each one prevents.
- **Semantic versioning** and what "breaking change" means to a consumer. You will version Terraform modules and APIs with it later.
- **Architecture Decision Records**: context, options considered, decision, consequences, and *what evidence would change your mind*. Who reads them (future you, reviewers, auditors) and when.
- **Twelve-factor principles**, specifically config in the environment, stateless processes, disposability (fast start, graceful stop), dev/prod parity, logs as event streams. Every later runtime (EC2, Fargate, Kubernetes) assumes them.
- **API design basics you will be held to later**: resource modelling, status codes, idempotency keys for `POST`, pagination, versioning, and an OpenAPI contract as the source of truth.
- **The testing pyramid**: unit → contract → integration → smoke. Why a fast suite that runs on every PR beats a slow thorough one that people skip.
- **Database migrations** and the *expand–contract* pattern (preview — M07 makes you live it).
- **Makefiles as the interface**: `make dev`, `make test`, `make lint`. Anyone should run the project without reading your mind.

## Architecture decisions in this phase

- [ ] **Optional section review.** Review the options and trade-offs that apply to FinanceTracker’s architecture.

### ADR-001 — Repository ownership
- **Problem:** Application changes and platform changes need clear owners and verification paths.
- **Decision:** Keep application code, Dockerfiles, Compose definitions, and application CI in FinanceTracker. Keep this roadmap, progress, runbooks, and infrastructure code in CloudOps.
- **Trade-offs:** Changes spanning both repositories need linked verification and a coordinated release order.

## Hands-on labs

- [ ] **Optional section review.** Review the lab outcomes and identify any checks that could support the FinanceTracker work.

1. **Break and recover Git.** In a scratch clone: commit to the wrong branch, amend a pushed commit, force-push over "a colleague's" work, delete a branch with unmerged commits. Recover each with `reflog`. *Proves: you can recover before you need to.*
2. **`git bisect`** a regression you plant across 20 commits, then automate it with `git bisect run make test`. *Proves: you can find which change broke something without reading every diff.*
3. **Branch protection.** Require a PR, one passing check and linear history on `main`. Try to push directly and watch it fail. *Proves: controls are enforced, not promised.*
4. **Idempotency.** Review the `POST /transactions` handler and determine whether a retry can create a duplicate. Use a disposable database and synthetic data if a runtime check is needed.
5. **Migration pain on a laptop.** Rename a column in one migration while the old code still runs against the database. Watch it break. *Proves: the most common real deployment outage, met safely.*
6. **Secret in history.** Commit a fake secret, remove it with `git filter-repo`, then write down why the credential is still compromised and must be rotated. *Proves: removal ≠ revocation.*

## Project implementation

- [ ] **Optional section review.** Compare the proposed implementation with the FinanceTracker components in scope.

- Inspect FinanceTracker’s existing FastAPI routes and generated OpenAPI documentation, Vue frontend, Alembic migrations, and backend tests.
- Review `docker-compose.yml` for local startup and `docker-compose.prod.yml` for the Caddy-based production configuration. Verify `GET /health` and database access separately.
- Audit existing CI, required checks, and ownership in the application repository. Record observed controls and gaps in CloudOps.
- Record the verification evidence and the next action in `STATUS.md`.

## Engineering problems to hit deliberately

- [ ] **Optional section review.** Review the listed failure symptoms and the signals that could distinguish their causes.

| Problem | How to cause it | What you should learn |
|---|---|---|
| Lost work | Hard-reset away three commits | `reflog` is your safety net; nothing committed is really lost locally |
| Duplicate records from retries | Retry a `POST` without idempotency | Why retries require idempotent operations |
| Schema/code mismatch | Rename a column while old code runs | Backward compatibility is a deployment property, not a code property |
| Secret committed | Commit `.env` | Rotation is the fix; history rewrite is hygiene |
| Flaky test | Test that depends on wall-clock time | Flaky tests destroy trust in CI faster than missing tests |

## Troubleshooting exercises

- [ ] **Optional section review.** Walk through the diagnostic steps for a relevant example using the evidence described.

- **"CI is red on main but it passed on my branch."** Cause something that passes in isolation and fails after merge (two PRs that each pass but conflict semantically). Find it with `bisect`. Write the fix to your branching rules.
- **"The API returns 500 on the list endpoint for some pages only."** Plant an off-by-one in pagination that only fails at a boundary. Find it from logs and a failing test, not by reading code first.

Use the existing application’s CI results, logs, and isolated tests to investigate any findings in this audit.

## Runway deliverables

- [ ] **Optional section review.** Identify which example artifacts are useful references for the FinanceTracker deliverables.

- FinanceTracker Compose startup and browser-to-API evidence
- PostgreSQL persistence, isolated test, and migration evidence
- Inventory of repository checks and platform gaps with owners and milestones

## Runway completion criteria

- [ ] **Optional section review.** Compare the example criteria with the verification evidence required for the FinanceTracker tasks.

- A PR cannot merge without lint, types and tests passing; you have demonstrated it by opening a failing PR.
- Verify the documented FinanceTracker startup and test paths from a clean, isolated environment.
- You recover a deleted branch from `reflog` without looking anything up.
- `git bisect run` finds a planted regression automatically.
- Explain without notes: what `rebase` does to hashes and why that matters on shared branches; why config lives in the environment; who reads an ADR and when; why `POST` needs idempotency when clients retry.

## Mentor checkpoints

- [ ] **Optional section review.** Review the prompts and capture any questions relevant to the current work.

- **Audit review:** use the existing transaction endpoints to discuss authentication, pagination limits, retry behavior, and what the tests cover.
- **Repository review:** identify which verification belongs in FinanceTracker CI and which belongs in CloudOps infrastructure checks.
- **The failure I'll inject after you think you're done:** a change that is green in CI but breaks a consumer of your API contract. You will find it from the evidence.

## Resources

- [ ] **Optional section review.** Consult a listed resource for a concept or task in this milestone.

- *Pro Git* (free at git-scm.com) — ch. 3 (Branching), ch. 7.6 (Rewriting History), ch. 10 (Git Internals: objects and refs).
- The Twelve-Factor App (12factor.net) — III Config, VI Processes, IX Disposability, X Dev/prod parity, XI Logs.
- Michael Nygard, "Documenting Architecture Decisions" (the original ADR post) — and the adr.github.io template list.
- FastAPI docs — "Bigger Applications", "Testing", "Settings and Environment Variables"; Alembic tutorial.

## Estimate vs actual

- [ ] **Optional section review.** Review the estimate and compare it with measured effort or cost when available.

| | Hours | Cost |
|---|---|---|
| Planned | 30 | $0 |
| Actual | | |
| Variance note | | |
