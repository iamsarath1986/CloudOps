# DevOps learning status

Updated 2026-12-02 (Asia/Dubai).

- **Milestones complete** 0 of 23
- **FinanceTracker tasks** 2 verified, 119 pending
- **Optional section reviews** 0 of 276 checked

## Next steps

1. Continue [Week 1 Linux shell practice](WEEKLY_STUDY_PLAN.md#week-1) by creating a directory in the scratch repository, copying `notes.txt` into it, renaming the copy, and verifying the result. Return to the Python counting function in a later session to finish the Week 0 baseline.
2. Before the [Week 11 AWS lab](WEEKLY_STUDY_PLAN.md#week-11), confirm the exact Free plan expiry and remaining credit balance, plus the account owner, region, and budget alert recipient. Target $0 out-of-pocket and capture cloud evidence by the Week 17 checkpoint on 4 April.
3. Keep the [M00 audit](milestones/M00-foundations.md#financetracker-tasks) open. Its two verified tasks support Week 1. The isolated startup, tests, and migrations are scheduled for Week 6. The CI verification is scheduled for Week 9.

## Weekly progress

**Current focus** Week 1 shell navigation and search are verified. File creation, copying, and renaming in the scratch directory are next. The Week 0 Python baseline and remaining AWS details are open. [Weekly plan](WEEKLY_STUDY_PLAN.md)

Check a week when its pass check and independent explanation are verified. Record each week’s status, hours and Python practice, the diagnosed problem or blocker, and links to the evidence. Record the checkpoint result at Weeks 4, 8, 12, 17, 21, and 26. The milestone totals below count verified technical tasks.

- [ ] [Week 0](WEEKLY_STUDY_PLAN.md#week-0) · Setup in progress
- [ ] [Week 1](WEEKLY_STUDY_PLAN.md#week-1) · Linux shell in progress
- [ ] [Week 2](WEEKLY_STUDY_PLAN.md#week-2) · Users, services, and SSH
- [ ] [Week 3](WEEKLY_STUDY_PLAN.md#week-3) · Network diagnosis
- [ ] [Week 4](WEEKLY_STUDY_PLAN.md#week-4) · Bash and Git
- [ ] [Week 5](WEEKLY_STUDY_PLAN.md#week-5) · Python log parser
- [ ] [Week 6](WEEKLY_STUDY_PLAN.md#week-6) · FastAPI and isolated tests
- [ ] [Week 7](WEEKLY_STUDY_PLAN.md#week-7) · Docker images
- [ ] [Week 8](WEEKLY_STUDY_PLAN.md#week-8) · Compose and persistence
- [ ] [Week 9](WEEKLY_STUDY_PLAN.md#week-9) · PR checks
- [ ] [Week 10](WEEKLY_STUDY_PLAN.md#week-10) · Registry and image digest
- [ ] [Week 11](WEEKLY_STUDY_PLAN.md#week-11) · AWS access and network
- [ ] [Week 12](WEEKLY_STUDY_PLAN.md#week-12) · EC2 deployment and applications
- [ ] [Week 13](WEEKLY_STUDY_PLAN.md#week-13) · Terraform basics
- [ ] [Week 14](WEEKLY_STUDY_PLAN.md#week-14) · Terraform network and host
- [ ] [Week 15](WEEKLY_STUDY_PLAN.md#week-15) · State and modules
- [ ] [Week 16](WEEKLY_STUDY_PLAN.md#week-16) · Release and rollback
- [ ] [Week 17](WEEKLY_STUDY_PLAN.md#week-17) · Monitoring and recovery
- [ ] [Week 18](WEEKLY_STUDY_PLAN.md#week-18) · Local Kubernetes
- [ ] [Week 19](WEEKLY_STUDY_PLAN.md#week-19) · Services and configuration
- [ ] [Week 20](WEEKLY_STUDY_PLAN.md#week-20) · Rollouts and probes
- [ ] [Week 21](WEEKLY_STUDY_PLAN.md#week-21) · Kubernetes diagnosis
- [ ] [Week 22](WEEKLY_STUDY_PLAN.md#week-22) · End-to-end release
- [ ] [Week 23](WEEKLY_STUDY_PLAN.md#week-23) · Rebuild and restore
- [ ] [Week 24](WEEKLY_STUDY_PLAN.md#week-24) · Security, cost, and case reports
- [ ] [Week 25](WEEKLY_STUDY_PLAN.md#week-25) · CV and portfolio
- [ ] [Week 26](WEEKLY_STUDY_PLAN.md#week-26) · Practical assessment and applications

### Weekly evidence log

- **2026-12-01 · Planning.** Reconciled the six-month brief with the Runway curriculum. The first Week 0 action is the local tool and baseline check.
- **2026-12-01 · Week 0 setup started.** Verified both checkouts and the local Ubuntu shell, Git 2.43.0, Python 3.12.3, Docker Compose v5.7.1, and curl 8.5.0. Prepared a separate temporary Git repository with the `week0` branch for the unaided baseline.
- **2026-12-01 · Week 0 baseline, partial.** The learner located `backend/app/main.py`, correctly identified `8001` as the host port and `8000` as the backend container port, and explained why the working-tree diff was empty after staging. After a hint, the learner reported viewing the staged diff. The scratch Git repository independently showed `notes.txt` staged with three added lines. Python was deferred for this session. The baseline checkbox stays open.
- **2026-12-01 · Week 0 GitHub and sharing.** The learner confirmed GitHub sign-in with two-factor authentication and approved FinanceTracker for portfolio use. In FinanceTracker, Git reports the root, production, backend, and frontend local environment files as ignored and untracked. Before publishing, review the repository and its history for credentials and private data, including the literal password in `backend/app/tests/conftest.py`. Its test-only status remains unverified.
- **2026-12-01 · Week 0 AWS access.** The learner reported access to an AWS Free Tier account. The lab planning target is $0 out-of-pocket pending confirmation. Record the plan, remaining credits, and expiry before scheduling AWS use. The account owner, region, alert recipient, and AWS access safeguards still need confirmation. [AWS plan terms](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html)
- **2026-12-01 · Week 0 AWS plan.** The learner confirmed an AWS Free plan, $200 in total Free Tier credits granted, and about six months until the plan ends. The scheduled February–April cloud work fits the reported window if enough credits remain. Verify the exact expiration date and available balance in Week 11. Save sanitized evidence outside AWS by Week 17 so it is available for the final local demo. The $0 out-of-pocket planning target still applies. [AWS credit tracking](https://docs.aws.amazon.com/accounts/latest/reference/bcm-lite-free-tier-track.html)
- **2026-12-01 · Week 1 shell practice started.** In the scratch Git repository, the learner explained `pwd` and `ls -a`, then supplied terminal output showing the absolute working directory and `.git` in the listing. The next check is relative navigation with `cd`. Python practice and the Week 1 pass check are open.
- **2026-12-01 · Week 1 path and search practice.** The learner’s terminal output showed `cd ..` reaching `/tmp`, a relative path returning to the scratch directory, `cd /.` reaching `/`, and `cd ~` reaching the home directory. `find` returned `./notes.txt`. `rg -n 'port' notes.txt` returned matching lines 2 and 3. The next practice covers creating a directory, copying a file, and renaming the copy.

## Milestones

| Milestone | Status | Completed tasks | Pending tasks |
|---|---|---:|---:|
| [M00 — Prerequisite audit](milestones/M00-foundations.md#financetracker-tasks) | In progress | 2 | 3 |
| [M01 — Linux and networking](milestones/M01-linux-networking.md#financetracker-tasks) | Not started | 0 | 9 |
| [M02 — Operational automation](milestones/M02-automation.md#financetracker-tasks) | Not started | 0 | 5 |
| [M03 — Cloud architecture](milestones/M03-cloud-architecture.md#financetracker-tasks) | Not started | 0 | 5 |
| [M04 — AWS core infrastructure](milestones/M04-aws-core.md#financetracker-tasks) | Not started | 0 | 6 |
| [M05 — Terraform](milestones/M05-terraform.md#financetracker-tasks) | Not started | 0 | 5 |
| [M06 — Production containers](milestones/M06-containers.md#financetracker-tasks) | Not started | 0 | 5 |
| [M07 — CI/CD and releases](milestones/M07-cicd.md#financetracker-tasks) | Not started | 0 | 5 |
| [M08 — Local Kubernetes](milestones/M08-kubernetes-fundamentals.md#financetracker-tasks) | Not started | 0 | 5 |
| [M09 — Amazon EKS](milestones/M09-eks.md#financetracker-tasks) | Not started | 0 | 6 |
| [M10 — Observability](milestones/M10-observability.md#financetracker-tasks) | Not started | 0 | 5 |
| [M11 — SRE and production operations](milestones/M11-sre-operations.md#financetracker-tasks) | Not started | 0 | 5 |
| [M12 — Capacity, availability, and recovery](milestones/M12-capacity-ha-dr.md#financetracker-tasks) | Not started | 0 | 5 |
| [M13 — Azure foundations and identity](milestones/M13-azure-core.md#financetracker-tasks) | Not started | 0 | 5 |
| [M14 — AKS and multi-cluster GitOps](milestones/M14-aks-multicluster.md#financetracker-tasks) | Not started | 0 | 5 |
| [M15 — Security and governance](milestones/M15-security-governance.md#financetracker-tasks) | Not started | 0 | 5 |
| [M16 — FinOps](milestones/M16-finops.md#financetracker-tasks) | Not started | 0 | 5 |
| [M17 — Golden paths](milestones/M17-golden-paths.md#financetracker-tasks) | Not started | 0 | 5 |
| [M18 — Developer self-service](milestones/M18-developer-platform.md#financetracker-tasks) | Not started | 0 | 5 |
| [M19 — AI infrastructure](milestones/M19-ai-infrastructure.md#financetracker-tasks) | Not started | 0 | 5 |
| [M20 — Read-only operations assistant and MCP](milestones/M20-ai-agents-mcp.md#financetracker-tasks) | Not started | 0 | 5 |
| [M21 — Hybrid and multi-cloud](milestones/M21-hybrid-multicloud.md#financetracker-tasks) | Not started | 0 | 5 |
| [M22 — Production hardening and capstone](milestones/M22-hardening-capstone.md#financetracker-tasks) | Not started | 0 | 5 |

## Completed tasks

- **2026-11-30 · M00 local startup and network path.** In FinanceTracker, reviewed the README and development and production Compose definitions. `docker compose config --services` listed `db`, `backend`, and `frontend`. `docker compose ps --all` showed the development stack running with ports `5432`, `8001` → `8000`, and `5173` respectively. Existing logs contained the application startup and listening markers. Host requests to the frontend `/` and its `/api/health` proxy both returned HTTP 200. The proxy returned `{"status":"ok"}`.
- **2026-11-30 · M00 health, database access, and persistence.** In FinanceTracker, the direct API `/health` returned HTTP 200 with `{"status":"ok"}`. A separate `SELECT 1` using the backend connection returned `1`. Docker mount metadata confirmed the named `financetracker_postgres_data` volume is mounted at `/var/lib/postgresql/data`.

