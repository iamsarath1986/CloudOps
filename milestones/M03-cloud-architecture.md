# Milestone M03 — Cloud Architecture Fundamentals (Vendor-Neutral) and the First Solution Design

*Phase 03 · ~2 weeks · Months ~2.6–3.1 · Prerequisites: M01 · Unlocks: M04 (AWS core), M13 (Azure core)*

## FinanceTracker tasks

- [ ] Document the first FinanceTracker deployment’s requirements and measurable targets for availability, latency, recovery time, and acceptable data loss.
- [ ] Diagram user, deployment, and recovery paths from the actual service and dependency inventory. Verify the local user path against the running application.
- [ ] Compare options for compute, networking, and database placement. Record the chosen single-EC2 baseline, key failure modes, and the conditions for revisiting it.
- [ ] Estimate the target design’s monthly cost and storage growth using documented assumptions. Record how those estimates will be checked after deployment.
- [ ] Review the scoped design against the documented requirements and record remaining risks and owners.

## Why this phase exists

- [ ] **Optional section review.** Identify the FinanceTracker goal this phase supports.

The JD's first responsibility is to *"develop IT solutions that meet customer requirements … robust, appropriate, of high quality, conforming to corporate standards"*, and it asks you to *"develop solution architecture for assigned projects in accordance with established EA standards"* and *"ensure that the developed architecture/solution meets service-level requirements in terms of expected availability, capacity, continuity, security, performance, and reliability."* That is architecture work, and a *Senior* engineer is expected to do it.

This phase deliberately contains **no cloud console**. You learn the ideas that AWS and Azure both implement — regions, zones, fault domains, stateless tiers, queues, caches, RTO/RPO — so that when you meet a product name in M04 you are learning a *row* of the concept table, not a button. It is the thing that makes your knowledge transfer from AWS to Azure in M13 rather than starting again.

You also write **Runway's first Solution Design Document** and **ADR-002** (AWS first). Being able to defend a design on paper before building it is the Senior skill the JD describes.

## Concepts to learn

- [ ] **Optional section review.** Connect the concepts needed for this phase to a FinanceTracker task.

Read [Appendix A1](../appendix/A1-cloud-architecture-concepts.md) alongside this milestone; it is the concept-to-service map.

- **Failure domains:** host → rack/fault domain → availability zone → region → provider. What each protects against and what it costs. Why "multi-AZ" is the default for production and "multi-region" is a business decision.
- **Availability maths:** serial dependencies multiply (99.9% × 99.9% = 99.8%); redundancy adds nines only if failures are independent. MTBF, MTTR, and why MTTR is usually the cheaper lever.
- **Stateless vs stateful tiers:** why you push state into managed databases, caches and object stores so compute can be disposable, scaled horizontally and replaced.
- **Scaling:** vertical vs horizontal; what stops horizontal scaling (shared state, sticky sessions, database connections).
- **Load balancing:** L4 vs L7, health checks, connection draining, cross-zone balancing.
- **API gateways and reverse proxies:** authentication, rate limiting, routing — and when a load balancer is enough.
- **Caching:** cache-aside, TTLs, invalidation, stampede, what must never be cached.
- **Queues:** decoupling, buffering, backpressure, at-least-once delivery and why consumers must be idempotent, dead-letter queues, visibility timeouts.
- **Databases:** managed relational vs self-managed, read replicas vs standby replicas, connection pooling, backups vs replication (replication faithfully copies your deletion).
- **Object storage:** durability vs availability, storage classes, lifecycle rules.
- **Identity:** authentication vs authorisation; human vs workload identity; why short-lived credentials beat long-lived keys.
- **Secrets:** lifecycle — creation, distribution, rotation, revocation, audit.
- **Resilience patterns:** timeouts, retries with jitter, circuit breakers, bulkheads, load shedding, graceful degradation.
- **RTO and RPO** as business decisions that constrain architecture and cost; DR strategies: backup-restore, pilot light, warm standby, active-active.
- **The shared responsibility model**, concretely for a VM, a managed Kubernetes cluster and a managed database.
- **Well-Architected thinking:** operational excellence, security, reliability, performance efficiency, cost optimisation, sustainability — as review questions, not slogans.
- **Solution design practice:** requirements (functional, non-functional), constraints, assumptions, options, decision, risks, cost estimate, delivery estimate. How to present an estimate to a project manager honestly (ranges and assumptions, not single numbers).

## Architecture decisions in this phase

- [ ] **Optional section review.** Review the options and trade-offs that apply to FinanceTracker’s architecture.

### ADR-002 — AWS first, Azure second
- **Problem:** The JD requires *"proficiency in managing and operating AWS and Azure"*. Learning both at once halves the depth of each.
- **Options:** (a) Azure first; (b) AWS first; (c) both in parallel.
- **Decision:** (b) AWS first, Azure from M13.
  1. AWS primitives are explicit and unforgiving — you build internet gateways, NAT, route tables, security groups, NACLs and IAM policy JSON yourself — so they teach networking and identity mechanically.
  2. EKS is the less-managed Kubernetes (VPC CNI IP consumption, Pod Identity/IRSA, the load balancer controller, Karpenter), so it teaches more operation.
  3. Two of the three certifications the JD names are AWS Professional.
  4. Azure's distinctive strengths — Entra ID as enterprise identity, management-group governance with Azure Policy, Arc for hybrid, Azure OpenAI — line up with the *later* phases (governance, platform, hybrid, AI), so you learn Azure where it is strongest.
- **Counter-arguments, stated honestly:** enterprises like the employer are often Microsoft-heavy; PowerShell is named; Entra ID is usually the identity source of truth. Mitigations: Entra becomes the workforce IdP for *both* clouds in M13, and you operate Azure for ~10 months before the end.
- **Trade-offs:** Azure proficiency arrives at month ~14; if a job search starts earlier, your Azure story is thinner. Option (c) was rejected because it produces two shallow skill sets and doubles cost.
- **The rule that follows:** never duplicate every exercise on both clouds. Azure phases teach the *differences* and the *enterprise control plane*.

## Hands-on labs

- [ ] **Optional section review.** Review the lab outcomes and identify any checks that could support the FinanceTracker work.

These are paper and whiteboard labs. Being able to do them without a console is the point.

1. **Composite availability.** Compute the availability of: ALB → 2 app instances in 2 AZs → single-AZ database; then with a Multi-AZ database. Explain where the nines went.
2. **Find the single points of failure** in three diagrams (a classic VM + DB, a Kubernetes app with one NAT gateway, a queue-based system with one consumer). Name the failure, the blast radius and the fix, with its cost.
3. **Queue semantics.** Use a paper example of a retried synthetic job to compare duplicate delivery with an idempotent consumer. Revisit queues if an actual asynchronous requirement appears.
4. **Caching trade-offs.** Use `GET /dashboard/summary` to reason about latency, freshness, and invalidation before considering a cache.
5. **RTO/RPO worksheet.** Start with FinanceTracker’s PostgreSQL data and include backup storage, Terraform state, and logs as those components enter scope. Record recovery goals and strategies as inputs to M12.
6. **Estimate a delivery.** Estimate effort and monthly cost for "Runway v1 on AWS" (M04–M09) as a range with stated assumptions. You will compare with actuals — this practises the JD's "guide Project Managers … according to agreed costs and timescales".

## Project implementation

- [ ] **Optional section review.** Compare the proposed implementation with the FinanceTracker components in scope.

- `docs/solution-designs/SDD-001-runway-v1.md` — use the [design template](../appendix/A2-documentation-standards.md) to document availability, RTO/RPO, latency, security, costs, and the Compose baseline: browser → frontend/proxy → FastAPI → PostgreSQL.
- `docs/architecture/logical-architecture.md` with a diagram of dashboard reads, transaction writes, and deployment or restore paths.
- `docs/adr/ADR-002-aws-first-azure-second.md`.
- `docs/estimates/runway-v1-estimate.md` — ranges and assumptions.
- Document what measured conditions would justify a cache, queue, or managed database later.

## Engineering problems to hit deliberately

- [ ] **Optional section review.** Review the listed failure symptoms and the signals that could distinguish their causes.

| Problem | How to cause it | What you should learn |
|---|---|---|
| Hidden single point of failure | One NAT, one consumer, one DB | Redundancy is per tier, not per diagram |
| Duplicate processing | Kill consumer mid-message | At-least-once → idempotent consumers |
| Cache stampede | Hot key expires under load | Caches can *cause* database outages |
| Composite SLA illusion | Multiply component SLAs | Serial dependencies lose nines |
| Estimate as a single number | Give "3 weeks" | Estimates are ranges with assumptions |

## Troubleshooting exercises

- [ ] **Optional section review.** Walk through the diagnostic steps for a relevant example using the evidence described.

- **"A user sees duplicate synthetic transactions after a retry."** Compare the request and database evidence in an isolated test. Identify which write operations are safe to retry.
- **"Every hour on the hour the database CPU spikes and the API slows down."** Cause: synchronised TTL expiry of hot keys. Prove it from timing correlation before you touch the cache code.

## Runway deliverables

- [ ] **Optional section review.** Identify which example artifacts are useful references for the FinanceTracker deliverables.

- `docs/solution-designs/SDD-001-runway-v1.md`
- `docs/architecture/logical-architecture.md` with diagram and three request paths
- `docs/adr/ADR-002-aws-first-azure-second.md` — rejected options argued at greater length than the decision
- `docs/continuity/rto-rpo-worksheet.md`
- `docs/estimates/runway-v1-estimate.md`
- Recorded criteria for introducing cache or asynchronous processing if needed

## Runway completion criteria

- [ ] **Optional section review.** Compare the example criteria with the verification evidence required for the FinanceTracker tasks.

- Draw Runway's logical architecture from memory and trace a write request through every hop, naming the failure mode at each.
- Compute composite availability for two variants and explain the difference in one sentence.
- Explain backup vs replication with a concrete data-loss scenario.
- Explain retry and duplicate-write risks using the actual FinanceTracker API contract.
- Present SDD-001 in ten minutes to someone (or a recording) and answer "what did you reject and why?" for three decisions.

## Mentor checkpoints

- [ ] **Optional section review.** Review the prompts and capture any questions relevant to the current work.

- **Design review (the important one):** bring SDD-001 before writing ADR-002. Expect: "Which NFR drives the most cost?", "What happens when the database is unavailable for five minutes?", "Why is this not over-engineered for a lab?"
- **Estimate review:** the mentor will challenge assumptions, not numbers. Keep the estimate — you will compare it with actuals at M09.
- **The failure I'll inject after you think you're done:** a change in requirements (a tighter RPO) that invalidates one of your decisions. You will update the SDD, not start again.

## Resources

- [ ] **Optional section review.** Consult a listed resource for a concept or task in this milestone.

- AWS Well-Architected Framework — read the Reliability pillar ("Design principles", "Workload architecture", "Failure management") and the Cost Optimization pillar's design principles.
- Azure Well-Architected Framework — the Reliability checklist (compare the vocabulary with AWS's; the ideas are the same).
- Michael Nygard, *Release It!* (2nd ed.) — ch. 4 (Stability Antipatterns) and ch. 5 (Stability Patterns).
- Martin Kleppmann, *Designing Data-Intensive Applications* — ch. 1 (reliability, scalability, maintainability) and ch. 5 (replication).

## Estimate vs actual

- [ ] **Optional section review.** Review the estimate and compare it with measured effort or cost when available.

| | Hours | Cost |
|---|---|---|
| Planned | 20 | $0 |
| Actual | | |
| Variance note | | |
