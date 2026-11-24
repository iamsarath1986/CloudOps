# Current progress — FinanceTracker cloud/platform track

Status: In progress · Owner: Sarath with Codex · Updated: 2026-11-24 (Asia/Dubai)

## Current focus

**M01 — Linux and networking** is the active implementation milestone. [M00](M00.md) is a prerequisite audit of the existing application, not complete. Use `/Users/sarathts/PycharmProjects/FinanceTracker`; keep learning records and platform documentation in CloudOps.

Daily detail and acceptance criteria: [M01 log](M01.md). Session workflow: [AGENTS.md](../AGENTS.md). Supporting curriculum: [milestone index](../milestones/README.md) and the root documents.

## Latest verified state

On 2026-10-24, read-only inspection and probes established:

- FinanceTracker's working tree was clean; its existing three-service Compose stack was running. Backend and PostgreSQL reported healthy; frontend had no configured health check.
- Backend container runs Linux and its probe process has UID 0. Container service DNS resolves `db`; a TCP connection to `db:5432` and a read-only SQL `SELECT 1` both succeed.
- Backend `/health` returns HTTP 200 and `{"status":"ok"}`. Source inspection shows it does not query the database; the database probe above is separate evidence.
- Frontend returns HTTP 403 for the internal hostname `frontend`, with Vite's explicit host-rejection message; the same internal connection with `Host: localhost:5173` returns HTTP 200. This confirms an application-level rejection, not failed routing or TCP connectivity. The browser's host-to-container path and login were not tested.
- Only `/health` is exposed as a health route in the running API schema; separate readiness and graceful shutdown remain unverified.

## Next action

Build `platform/scripts/net-triage.sh` in CloudOps for staged DNS, route, TCP, optional TLS, and HTTP checks with bounded probes and useful exit codes. Validate it against the existing local API and frontend without changing application data. Use the [network runbook](../docs/runbooks/network-triage.md) to explain each stage. Then draft the CIDR plan and address FinanceTracker readiness and process behavior with its own repository instructions.

## Open dependencies and findings

- **Credential finding:** CloudOps `Note.txt` contains plaintext AWS credentials. Do not use or reproduce them. Revocation/rotation has not been verified. On 2026-11-02 a full-history scan confirmed the file was never committed and no secrets exist in CloudOps git history ([M00](M00.md)).
- Application changes belong in the FinanceTracker repository, which is outside the current writable workspace; request command-specific filesystem approval when a write is needed.
- AWS is the recorded first target. Account access, budget, region, domain/HTTPS, and existing-data transfer requirements remain unresolved before provisioning. They do not block local M01 work.
- Current frontend is a Vite development server, and API liveness does not prove database readiness. Record production changes in the relevant milestone rather than calling this stack production-ready.

## Milestone status

These are adapted FinanceTracker outcomes; the original source files remain the topic reference. No future milestone is marked complete from planning alone.

| ID | Focus | Status |
|---|---|---|
| [M00](M00.md) | Audit existing application, tests, and repository foundations | In progress — audit |
| [M01](M01.md) | Linux, network diagnosis, CIDR, health and process behavior | In progress — active |
| M02 | Reusable Python/Bash/PowerShell operational automation | Not started |
| M03 | Cloud architecture, service boundaries, availability and recovery requirements | Not started |
| M04 | AWS identity, cost controls, network and first EC2 deployment | Not started |
| M05 | Terraform, state, modules and drift | Not started |
| M06 | Production containers, image security and registry | Not started |
| M07 | CI/CD, identity federation, deployment and rollback | Not started |
| M08 | Local Kubernetes fundamentals | Not started |
| M09 | EKS deployment and migration | Not started |
| M10 | Metrics, logs, traces and actionable alerts | Not started |
| M11 | SRE, SLOs and operational processes | Not started |
| M12 | Measured capacity, high availability, backup and recovery | Not started |
| M13 | Azure foundations and enterprise identity | Not started |
| M14 | AKS and multi-cluster GitOps | Not started |
| M15 | Security controls and governance | Not started |
| M16 | Cost allocation and optimisation | Not started |
| M17 | Reusable deployment patterns and golden paths | Not started |
| M18 | Developer self-service and catalogues | Not started |
| M19 | AI infrastructure, observability and cost controls | Not started |
| M20 | Bounded read-only operations assistant and MCP | Not started |
| M21 | Hybrid connectivity and multi-cloud operation | Not started |
| M22 | Production review, hardening and capstone | Not started |

## Daily summary

### 2026-10-24 — Session 1

- Reviewed the milestone sequence, its existing deployment-focused override, and relevant root references; inspected the existing FinanceTracker project.
- Established the working agreement and canonical lowercase `progress/` paths. Updated README/index wording to match milestone-by-milestone execution.
- Started M01 with real DNS/TCP/SQL/HTTP probes and diagnosed Vite's HTTP 403 without changing configuration. Added a runbook grounded in those results.
- Recorded outstanding requirements and the next implementation step. No milestone closed, no application code changed, and no cloud resource created.
- Actual effort: not timed. Cloud spend: not measured.

### 2026-11-02 — Session 2

- Pre-publication secret scan of CloudOps git history and working tree: no secrets found; `Note.txt` was never committed. Details in [M00](M00.md). No milestone status changed.
- Next action unchanged (M01 `net-triage.sh`); separately, rotate the AWS key from `Note.txt`.

### 2026-11-24 — Session 3

- Reviewed staged and unstaged changes on CloudOps `main` with `git status --short --branch` and `git diff HEAD` to draft the requested commit message. Changes cover the FinanceTracker workflow, milestone audit/progress records, [network runbook](../docs/runbooks/network-triage.md), and ignored local credential notes.
- `git diff HEAD --check` passed. Runtime behavior and the earlier secret-scan findings were not reverified; no commit was created.
- M00/M01 status and blockers remain unchanged. Next implementation action: build and verify `platform/scripts/net-triage.sh` as described above.
