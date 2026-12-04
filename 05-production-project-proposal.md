# Section 5 — Production Project Proposal: **Runway**

## Six-month portfolio — FinanceTracker

Operate the existing FinanceTracker app as one cumulative portfolio project. The application repository owns FastAPI, Vue, Compose, the Dockerfiles, and app CI. CloudOps owns Terraform, local kind manifests, operational scripts, progress, and sanitized runbooks and evidence. The optional Week 6 `/version` change is a small exercise in tracking releases within FinanceTracker. [Weekly schedule](WEEKLY_STUDY_PLAN.md)

The target AWS lab uses the existing Caddy production frontend on one EC2 host. The database stays internal to the Compose network. The local kind environment uses separate disposable PostgreSQL data. The diagram shows target components whose deployments and credentials still need verification.

```mermaid
flowchart LR
    user[Browser] -->|HTTPS| frontend[Caddy and Vue on EC2]
    frontend -->|/api| backend[FastAPI]
    backend --> pg[(PostgreSQL test volume)]
    ci[GitHub Actions] --> registry[Approved image registry]
    registry -->|Image digest| frontend
    registry -->|Image digest| backend
    tf[CloudOps Terraform] -->|Network and host| frontend
    backend -.->|Sanitized logs and alarms| monitoring[CloudWatch]
    pg -.->|Encrypted backup| backup[Private off-host storage]
```

| Weeks | Increment | Portfolio evidence |
|---|---|---|
| 1–8 | Linux and network diagnostics, independent Python, isolated tests and migrations, reproducible builds and Compose | Request path, healthy and failed checks, test results, and a volume-persistence check |
| 9–12 | PR checks, a registry digest, and a first manually verified AWS lab deployment | CI run, digest, minimal network diagram, TLS and browser smoke checks |
| 13–17 | Terraform, protected delivery, alerting, and recovery | Reviewed plan, state controls, deployment and rollback, delivered alarm, and measured restore |
| 18–21 | The same app in a separate local kind cluster | Manifests, service discovery, probe and rollout results, and one diagnosis |
| 22–26 | Repeat the full workflow and present it | Clean rebuild, setup and recovery runbook, three labeled incident-style reports, and a brief demo |

### Safety and cost controls

- Confirm AWS access, approved region and spend limit, DNS/TLS, and the disposition of the noted credential before provisioning. Require MFA, short-lived roles, least privilege, private storage, and controlled management access. Keep secrets out of Git, CI output, images, and Terraform state where practical. Protect the state backend as sensitive. [AWS IAM guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · [GitHub OIDC on AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws)
- Enable and verify budget notifications. Treat them as alerts, because charges can accrue before a notification arrives. Timebox one small EC2 lab at a time. Review costs and inventory after each lab, including storage, snapshots, IP addresses, and registries that may remain. Remove approved disposable resources after verifying the target and retention. Keep backups and the original FinanceTracker data protected. [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) · [EC2 stop and start](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html)
- Use synthetic data and separate storage and credentials in study environments. Treat deployment rollback, migration compatibility, and database restore as distinct checks. Validate a restore in an isolated application and measure elapsed recovery time and the latest recovered data point. [PostgreSQL dump and restore](https://www.postgresql.org/docs/current/backup-dump.html) · [AWS recovery testing](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel_backing_up_data_periodic_recovery_testing_data.html)
- Reserve local kind for Kubernetes study. EKS, AKS, enterprise landing zones, additional apps, developer portals, and AI platform work remain outside the six-month deliverables.

## Long-term Runway platform reference

The sections below describe a later senior platform project. Use the six-month portfolio scope above for the current implementation.

## 1. The idea in one paragraph

**Runway is a small internal cloud platform that spans AWS and Azure, plus the workloads that run on it.** It provides one paved road from a Git repository to a running service that is observed, governed, cost-attributed and recoverable, on either cloud. The platform covers:

- landing zones on both clouds
- versioned Terraform modules and reusable CI/CD workflows
- two Kubernetes clusters (EKS and AKS) delivered by GitOps
- a shared observability stack and an event-management layer that routes L1 and L2 alerts
- policy guardrails and a cost model
- a self-service portal where an engineer requests a service, an environment or a sandbox account and gets a reviewed pull request instead of a ticket

FinanceTracker is the application. The existing Vue frontend, FastAPI backend, and PostgreSQL database start on a single EC2 host with Compose. Later platform topics include developer self-service, a shared AI gateway, and Flightdeck, a strictly read-only operations assistant over MCP.

**The platform is the subject. The application stays boring.**

## 2. Why this project, and not the obvious alternatives

| Candidate | Why it is rejected |
|---|---|
| "Deploy a three-tier app to AWS with Terraform" | Covers maybe a third of the JD. It has no Azure, no onboarding, no self-service, no governance across footprints, no change or problem management and no FinOps. It is the project everyone builds, so it does not stand out. |
| "The same app, built twice: once on AWS, once on Azure" | Duplicates every exercise, which your brief explicitly rejects. You learn the second cloud as a vocabulary list rather than as a different control plane. |
| "Build an AI agent for DevOps" | Inverts the JD's priorities. AI is *advantageous*; operating AWS and Azure platforms is *required*. An AI-first portfolio reads as an AI candidate with weak infrastructure. |
| "Kubernetes home lab" | Free and useful, but there is no bill (so no FinOps), no cloud identity, no landing zone and no managed services. It evidences almost nothing on the cloud side. |
| "A multi-region, active-active global system" | Unachievable at 10 h/week, expensive, and the JD does not ask for it. Senior engineers are recognised by what they chose not to build. |
| **Runway** | The platform *is* the product, which matches the team you are applying to ("Platform Engineering team, the backbone of our cloud modernization journey"). Both clouds have a *reason* to exist in it. Operations are structural, not decorative. AI arrives last and is scoped to what the JD asks for. |

**Workload scope.** M00 audits the existing FinanceTracker repository. Application code, Dockerfiles, and application CI stay there. CloudOps holds infrastructure, platform guidance, and progress.

## 3. The components

Each one exists because it solves a specific engineering problem, and each one is a teaching device. Anything that could not say which problem it solves was deleted.

### 3.1 The platform: `runway-platform` (the real subject)

| Part | The problem it solves |
|---|---|
| **Landing zones**: AWS Organizations (OUs: `management`, `security`, `shared-services`, `workloads-dev`, `workloads-prod`, `sandbox`); Azure management groups `runway → platform / landing-zones / sandbox` over two subscriptions | "Operating large public cloud footprints" means many accounts and subscriptions under one set of guardrails. A small multi-account structure teaches the same blast-radius, billing and policy-inheritance lessons as a large one. |
| **Account/subscription vending** (Terraform, requested via portal PR) | Onboarding at scale starts with "give this team an isolated, governed place to work", not with a pod. |
| **Terraform modules + live roots** | Reproducible infrastructure with small states and small blast radii. Reviewed plans, drift detection and the ability to rebuild from nothing. |
| **Reusable CI/CD workflows** (`build-sign-push`, `deploy`, `tf-plan-apply`, `drift-detect`, `change-record`) | One improvement reaches every consumer. The test: *can you add a mandatory pipeline stage without touching any workload repo?* |
| **EKS (AWS) and AKS (Azure)**, add-ons delivered by **Argo CD** | The JD names both. Two clusters in two clouds are what make GitOps genuinely justified rather than fashionable (ADR-018). |
| **Observability stack**: OTel Collector, Amazon Managed Service for Prometheus, Loki, Tempo, Grafana; CloudWatch and Azure Monitor as native sources | One place to answer "what is broken, where, since when" across both clouds. Built as code. |
| **Event management (`ems-bridge`)** and L1/L2 alert tiers | Models the JD's "Level 1 and Level 2 incidents are configured within EMS". Alerts become incident records automatically, each with an owner tier and a runbook. |
| **Policy**: SCPs, Azure Policy, Kyverno, conftest | Guardrails at four enforcement points, so autonomy can be granted safely. |
| **FinOps**: tags, budgets, anomaly detection, FOCUS exports, OpenCost, `finops-collector` | Cost per service, per team and per environment across both clouds, on your own money. |
| **Golden path**: template repo, `workload.yaml`, `workload` module | Onboarding in hours without platform-team involvement. The requirement almost nobody can evidence. |
| **Catalogues**: service catalogue (Backstage-format `catalog-info.yaml`) and data catalogue (`catalog/data/*.yaml`) | The JD's "Publish and maintain … a data catalogue for the technology area". Who owns what, what data lives where, its classification, retention and recovery point. |
| **Docs**: ADRs, SDDs, runbooks, incidents, problems, changes, EOL register, estimates | The JD asks for detailed designs, support procedures, operations manuals and deployment architecture. Here they are part of the deliverable. |

### 3.2 Workloads

| Component | Where | The problem it exists to teach |
|---|---|---|
| **FinanceTracker frontend** — Vue 3 build served through Caddy in the production Compose configuration | EC2 first | Serves the browser UI and proxies `/api` requests to FastAPI. |
| **FinanceTracker backend** — FastAPI, SQLAlchemy, Alembic | EC2 first | Provides authenticated account, transaction, recurring entry, budget, and dashboard APIs. |
| **FinanceTracker PostgreSQL** | Compose volume first | Gives the project real state to back up, restore, and migrate as requirements evolve. |
| **`runway-portal`**: React SPA on S3 + CloudFront; Node/TypeScript BFF on AKS with Entra ID SSO | Both | The JD's "strong full-stack development" and "self-service portals". The front door to the platform. The BFF holds credentials; the browser never does. |
| **`ai-gateway`** (M19): Python/FastAPI | AKS | The platform's shared, governed LLM access layer. Per-team quotas, token metering and cost attribution, caching, timeouts, a circuit breaker, and routing Azure OpenAI → Amazon Bedrock → non-AI fallback. |
| **`insights-worker`** (optional M19 example) | Later approved test environment | Runs approved synthetic insight jobs through `ai-gateway` to demonstrate backpressure, validation, and cost measurement. |
| **`flightdeck`** (M20): remote MCP server + bounded agent | AKS | Read-only operations assistant. Evidence for the JD's "AI agents" and "MCP integrations" in the most defensible form there is: bounded, audited and measured. |
| **`finops-collector`** (M16): CronJob | EKS | Normalises AWS and Azure FOCUS cost data and publishes showback. |
| **Lambda jobs**: `backup-verify`, `idle-detector` | AWS | Scheduled platform jobs where serverless is the correct choice: short, periodic, event-free. No pod needs to exist for them. |

### 3.3 Why both clouds have a job (ADR-015)

Workloads are not split across clouds for coverage. Each cloud hosts what it is best placed to host in an enterprise like the target employer:

- **AWS** is the first deployment target. Start with FinanceTracker Compose on EC2. Introduce managed PostgreSQL, EKS, or other services when the relevant milestone establishes a reason and a verified migration plan.
- **Azure / AKS** hosts the enterprise-identity-facing and AI tier: the portal BFF (next to Entra ID, the workforce IdP), `ai-gateway` (next to Azure OpenAI over a private endpoint) and `flightdeck`.
- The two meet in three places, all without a static credential: `insights-worker` → `ai-gateway`, `ai-gateway` → Bedrock (fallback), and AKS → AMP (metrics remote-write). That is the recurring lesson of the architecture: **federated identity across cloud boundaries, never keys** (ADR-017).

## 4. How the project maps to the job description

| JD requirement (quoted) | Where it is built | Evidence produced |
|---|---|---|
| "Proficiency in managing and operating AWS and Azure cloud platforms" | M04–M16, M21, continuously | Two live footprints operated for over a year, two bills explained, incident records on both |
| "operating large public cloud footprints and onboarding applications using governed and automated DevOps practices" | M04, M13, M15, M17, M18 | Verify cloud controls, then measure onboarding of a FinanceTracker component through the golden path. |
| "Security, Governance, Resilience, FinOps" | M12, M15, M16 | Threat model and controls matrix, policies that blocked real deploys, measured RTO/RPO, a cost anomaly with before/after numbers |
| "Develop solution architecture for assigned projects in accordance with established EA standards" | M03, M12, M22 | Solution Design Documents to a template, 27 ADRs with rejected options argued properly |
| "meets service-level requirements in terms of expected availability, capacity, continuity, security, performance, and reliability" | M10–M12 | SLOs with burn-rate alerts, capacity plan with a measured ceiling, DR drills |
| "ensure Level 1 and Level 2 incidents are configured within EMS" | M11 | Alert taxonomy, L1/L2 routing, `ems-bridge` auto-creating incident records |
| "incidents are resolved within agreed service levels … Problem Management Process" | M11 onward | 20+ incident records, 5+ problem records linking repeat incidents to one cause |
| "Own and manage changes within the technology area" | M07, M11, M13 | Change records from PR + deployment, a freeze window, a failed change with a PIR, change failure rate tracked |
| "documentation and a data catalogue … detailed designs, configuration details, support procedures, operations manuals, and deployment architecture" | Every milestone; M18 | `docs/`, `catalog/`, the data catalogue rendered in the portal |
| "Manage end-of-life replacement of equipment and/or software" | M09, M14, M21 | Track the actual runtime and add-on lifecycle, verify upgrades, and document any approved replacement. |
| "Guide Project Managers … according to agreed costs and timescales" | Every milestone | `docs/estimates/`: estimate versus actual for hours and cost, per phase |
| "Strong full-stack development … Python, TypeScript/JavaScript, APIs, React, Node.js" | M00, M18, M19 | Deploy and operate FinanceTracker’s FastAPI and Vue services, then apply the same practices to scoped platform tooling. |
| "REST APIs, Backend services, Integrations, Web-based applications" | M00, M18, M19 | OpenAPI contracts, contract tests, cross-cloud integrations |
| "Docker, Kubernetes, Amazon EKS, Azure AKS" | M06, M08, M09, M14 | Hardened signed images, two production-style clusters upgraded in place |
| "Infrastructure as Code … Terraform … Python, Bash, PowerShell" | M02, M05 onward | Versioned modules, tests, drift detection, state recovery; `net-triage.sh`, Python tooling, one PowerShell module |
| "Git, CI/CD pipelines, Automated testing, Automated deployment" | M07, M14 | Reusable workflows, a test pyramid including Terraform tests and a k6 gate, measured rollback, GitOps |
| "Cloud-native platforms, Internal developer tools, Self-service portals, Automation solutions" | M17, M18 | Golden path, portal, vending, templates |
| "Monitoring, Logging, Observability, Troubleshooting across application and cloud infrastructure layers" | M10 onward | Dashboards and alerts as code, 36 scenarios diagnosed across layers |
| "AWS SA Professional / AWS DevOps Professional / Azure Solutions Architect Expert" | §21 | Taken after the matching milestones; the project is the preparation |
| "AI / GenAI, AI agents, MCP integrations" *(advantageous)* | M19, M20 | AI gateway with fallback and cost control, a read-only MCP agent with evals and an injection test |
| "unify control across datacentres, networks, public and private cloud" *(team description)* | M21 | A local "datacentre" governed through Arc and SSM by the same policy, with cross-cloud VPN in a timeboxed window |

Every JD line has somewhere it gets built, and nothing in the project exists without a JD line or a failure it prevents. Each component had to pass that test.

## 5. Evolution: how Runway grows

The project begins as one service on one VM and grows. Each stage is a working system you can demonstrate and a stable point to return to.

| Version | Milestones | ≈Month | What Runway is at this point |
|---|---|:-:|---|
| **v0: local** | M00–M03 | 1–3 | Audit FinanceTracker’s existing Compose setup and document its network paths, automation, and first deployment design. |
| **v1: hand-built on AWS** | M04 | 4–5 | FinanceTracker Compose on one EC2 instance with DNS, HTTPS, access controls, and verified backups. |
| **v2: codified and release-ready** | M05–M07 | 5–8 | Terraform, hardened and signed images, and CI/CD for the selected FinanceTracker runtime. Promote by digest, measure rollback, and record changes. |
| **v3: Kubernetes and operations** | M08–M12 | 8–14 | Deploy FinanceTracker locally on Kubernetes and verify the approved EKS migration and rollback. Measure observability, SLOs, capacity, availability, and recovery. |
| **v4: multi-cloud** | M13–M16 | 14–18 | Azure landing zone, Entra ID as workforce IdP federated to AWS, AKS, Argo CD delivering to both clusters, cross-cloud workload identity. Security and governance across both clouds. FinOps across both bills. |
| **v5: developer self-service** | M17–M18 | 19–20 | A versioned workload contract, service and data catalogues, and a scoped request flow. Measure FinanceTracker onboarding through the path. |
| **v6: AI-capable, hybrid, hardened** | M19–M22 | 21–24 | AI gateway with cross-cloud fallback, `insights-worker`, Flightdeck over MCP, a local "datacentre" under Arc and SSM, a threat model, hardening, and the capstone design exercise. |

**If you stop at v3 you still have a coherent, defensible project.** Each later version adds scope without invalidating what came before.

## 6. Explicitly out of scope

This is written down so that scope creep has to argue with a document rather than with your mood at 11 p.m.

- **No service mesh.** You will be able to explain what Istio or Linkerd would give you (mTLS, traffic shifting, L7 telemetry) and why three services do not justify the operational cost.
- **No Kafka, data pipelines or warehouse.** SQS teaches the queueing lessons for far less.
- **No model training, fine-tuning or permanent GPU serving.** You operate AI; you do not build models. One timeboxed self-hosted inference lab is the limit.
- **No multi-region active-active, and no cross-cloud DR.** You will have a single-region primary with a *tested* backup-restore and pilot-light recovery, which is what most enterprises actually run (ADR-014).
- **No custom Kubernetes operators.** You will understand the reconcile loop; you will not write a controller.
- **No GCP.** Two clouds deeply beat three shallowly.
- **No microservice sprawl, no public users, no mobile app.** Three business workloads is the point.

## 7. Repository layout

The existing FinanceTracker repository owns the application, its images, and application CI. The example layout below applies to CloudOps, which owns infrastructure, shared tooling, and operating documentation. M17 can verify that the existing application consumes the shared workflows and modules across repositories.

```
runway/
├── README.md                       # what it is, the numbers table, what I operate, what I built, what I didn't
├── Makefile                        # up, down, test, scan, loadtest, inject
├── catalog/                        # catalog-info.yaml per component; data/ entries (data catalogue)
├── docs/
│   ├── adr/  architecture/  solution-designs/  runbooks/  incidents/  problems/  changes/
│   ├── capacity/  continuity/  cost/  security/  operations/  lifecycle/  platform/  estimates/
├── platform/
│   ├── modules/                    # aws-network, aws-eks, aws-rds, aws-account, azure-network, azure-aks, azure-keyvault,
│   │                               # azure-openai, k8s-baseline, observability, workload, ...
│   ├── live/aws/<account>/<env>/<component>/   live/azure/<subscription>/<env>/<component>/
│   ├── policy/                     # SCPs, Azure Policy, Kyverno, conftest (OPA)
│   ├── gitops/                     # Argo CD app-of-apps, cluster add-ons (M14+)
│   ├── observability/              # dashboards, alert rules, SLOs as code
│   ├── loadtest/                   # k6
│   └── scripts/                    # net-triage.sh, inject-fault.sh, Python tools, one PowerShell module
├── .github/workflows/              # reusable workflows + thin callers
├── workloads/ runway-portal/ ai-gateway/ ems-bridge/ finops-collector/  # optional later platform tooling
├── flightdeck/                     # MCP server (read-only tools), agent, evals
└── templates/golden-path/          # template repo source (published as its own repo in M17)
```

Documentation conventions for every folder under `docs/` are in [Appendix A2](appendix/A2-documentation-standards.md).

## 8. Budget, in one paragraph

Two clouds cost more than one. Plan for **roughly $50–90/month on average**:

- near zero through M00–M03
- spikes to around $120–150 in the EKS, HA/DR and VPN windows
- budget alerts in both clouds before the second resource exists, and a hard alarm at $120

`make up` and `make down` every session is the discipline that makes this affordable, and it is also your IaC discipline. Operations phases include a few 48–72-hour "soak windows" where prod stays up so that real time passes over it. The known surprise bills (NAT Gateway data processing, log ingestion, a forgotten node pool) are exercises in [M16](milestones/M16-finops.md), not accidents. If your ceiling must stay near $60, the fallbacks are in [Section 22](22-timeline.md): Grafana Cloud's free tier, more local-cluster work, shorter windows, and skipping Multi-AZ and VPN windows. Each has a named cost to your learning.

→ Next: [Section 6 — Final Project Architecture](06-final-project-architecture.md)
