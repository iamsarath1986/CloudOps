# 26-week DevOps and AWS study plan

**Planning start** 1 December 2026 (Asia/Dubai). **Week 1** 7 December 2026. **Week 26 ends** 6 June 2027. Shift the weekly dates together if the first full week starts later.

The six-month target is junior DevOps, cloud support, Linux/application support, infrastructure support, or build/release work. Baseline is about one year of professional IT experience, some exposure to deployments and Linux, and AI-assisted programming. Start by demonstrating the skills below from a shell or editor. Use FinanceTracker as the single project. Its existing Vue, FastAPI, PostgreSQL, and Compose stack leaves more time for learning to build, debug, release, and recover it. [Project scope](05-production-project-proposal.md#six-month-portfolio--financetracker)

## How to use the plan

Plan for **14 hours per week** (364 hours across 26 weeks), including **11 hours for DevOps, the project, and job preparation** and up to **3 hours of optional Python self-study**. The independent Python blocks are self-study prompts. Weekly pass checks and checkpoints assess DevOps work, including verification of existing application tests and deployment tooling. The 12–15 hour range gives 312–390 hours. Aim for about 70% hands-on work, including debugging and verification. Read only the part of each resource needed for the task.

| Day | Default block | Hours |
|---|---|---:|
| Monday | Study the concept and predict the behavior you will check | 1.5 |
| Tuesday | Try the first exercise and capture outputs | 1.5 |
| Wednesday | Rest | 0 |
| Thursday | Optional Python self-study or extra DevOps practice | 1.5 |
| Friday | Troubleshooting, notes, or job prep starting in Week 9 | 1.5 |
| Saturday | Build the FinanceTracker increment | 4 |
| Sunday | Verify and document the work or interview practice (2.5 h), then optional Python or DevOps practice (1.5 h) | 4 |

Start important work unaided for 25–40 minutes, using official docs and local help. Write what you expected, what happened, and what you tried. Then ask AI for one hint or a review. Reimplement or rerun the key part and explain it without AI. Record where you needed help. If you only have **8–10 hours**, prioritize that week's fallback. Mark a week complete only when its pass check and independent explanation are verified. Carry an unmet check into the next week. The time boxes and counts below are targets. [Progress tracker](STATUS.md)

### Week 0

*1–6 December 2026 · setup*

- [x] Locate the CloudOps and FinanceTracker checkouts. Use an Ubuntu shell or a disposable Linux VM, a separate lab directory, and a scratch Git branch. Verify `git --version`, `python3 --version`, `docker compose version`, and `curl --version`. Note which tools and permissions are available. [Setup evidence](STATUS.md#weekly-evidence-log)
- [x] Check that you can sign in to GitHub with MFA. Confirm which repositories may be shared. Use ignored local environment files and synthetic samples. Read the existing FinanceTracker repository instructions and the development and production Compose definitions. [Setup evidence](STATUS.md#weekly-evidence-log) · [GitHub account security](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)
- [ ] Record the AWS account-access owner, proposed region, spending limit, and notification recipient. List unknowns for Week 11. Before the first cloud lab, verify MFA, the disposition of the AWS credential finding, and budget-alert delivery. Use an approved account and temporary credentials. [AWS IAM practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [x] Attempt a navigation and Git baseline on your own before asking for hints. Navigate to an app file, explain one port mapping, and show a scratch Git diff. Record what worked and where you needed a hint. Open or link the existing M00 evidence to avoid duplicate verification. [Ubuntu terminal guide](https://ubuntu.com/tutorials/command-line-for-beginners) · [M00 evidence](STATUS.md#completed-tasks)

**Setup pass check.** Record the local tools and isolated workspace, relevant access or sharing limits, open AWS decisions, and baseline results in `STATUS.md`. Resolve cloud prerequisites before launching resources.

## Checkpoints

| By the end of | Pass evidence |
|---|---|
| [Week 4](#week-4) · 3 January | Sign in to a Linux lab VM over SSH, inspect a systemd service and its logs, explain the browser-to-API DNS/TCP/HTTP path, and run your own Bash health check with correct success and failure exit codes. |
| [Week 8](#week-8) · 31 January | Show the existing backend test and migration results and rebuild FinanceTracker in an isolated Compose project. Show a working proxy request and data surviving a container restart in its test volume. |
| [Week 12](#week-12) · 28 February | Show a passing CI run, a published image digest, and an approved EC2 deployment reached by a browser or HTTPS probe. A missing AWS or DNS prerequisite leaves that part open. Start applications this week or earlier. |
| [Week 17](#week-17) · 4 April | Reproduce the approved AWS baseline from Terraform, deploy a known digest, receive an alert, and recover the app and synthetic data to an isolated target. Record measured rollback and restore times. |
| [Week 21](#week-21) · 2 May | On a local kind cluster, deploy the app, verify service discovery and probes, change replica count, roll forward and back, and diagnose a disposable Pod or Service fault from events or logs. |
| [Week 26](#week-26) · 6 June | Demonstrate the full project, diagnose a Linux or Kubernetes issue without AI, explain release and recovery decisions, present three case reports labeled by environment, and show a targeted application tracker with actual activity. |

Two short weeks in a row call for a simpler project increment. Keep Linux, Git, Compose, CI, AWS access and security, Terraform, and the smallest verified release and restore. Drop extra services, a second registry, dashboards beyond one useful view, and advanced Kubernetes configuration first. If AWS approval is delayed, continue CI, plan review where possible, and local Compose and kind. Record cloud checks as pending and reserve Week 22 or 23 to verify them once access is ready.

Azure, managed Kubernetes, service meshes, complex microservices, advanced Kubernetes administration, paid certifications, and advanced algorithms are later options. Reassess FDE or backend interest at Week 13 using your project experience and application feedback. Keep the AWS and DevOps plan as the main path for this period. [Career preparation](appendix/A3-portfolio-and-interview.md#six-month-job-preparation)

## Weekly schedule

### Week 1

*7 Dec 2026 – 13 Dec 2026 · M00 · M01*

Get comfortable finding files and reading command output in Linux. Support engineers use this when locating configuration, logs, and the code behind a service.

- **DevOps, project, and career (11 h).** Monday (1.5 h), use `pwd`, `ls -la`, `cd`, `find`, and `rg` in the lab directory. Tuesday (1.5 h), create, copy, move, and inspect sample files there. Friday (1.5 h), use `head`, `tail`, pipes, and redirection on a synthetic log. Saturday (4 h), find FinanceTracker’s Compose files, `backend/app/main.py`, and the frontend proxy config. Check the running frontend port with `docker compose ps`, then try `curl --fail --max-time 5 http://127.0.0.1:5173/api/health` if it is still mapped to `5173`. Sunday (2.5 h), sketch the request path and start an evidence note.
- **Independent Python (3 h).** Thursday and Sunday (1.5 h each), write a function that counts matching strings in an in-memory list of five sample log lines. Print the result and run one assertion without AI.
- **Output and pass check.** Record sanitized shell output and a one-paragraph request-path explanation. Independently locate the three config/code files, use shell filters to count matching lines in the sample log, and show the expected status and body from the frontend’s health proxy.
- **8–10 h fallback.** Find the three files, practice inspecting one synthetic log, and repeat the health check. Defer the longer shell drills.
- **Explain without AI.** What changes when you use a relative path, and why does a request to the frontend’s `/api/health` reach FastAPI?
- **Resources** [Ubuntu command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners) · [Python tutorial](https://docs.python.org/3/tutorial/)

### Week 2

*14 Dec 2026 – 20 Dec 2026 · M01*

Operate a Linux service and know which process is listening. This is common work in Linux support and cloud operations.

- **DevOps, project, and career (11 h).** Learn users, groups, ownership, `chmod`, apt package metadata, and SSH keys (2 h). On a disposable Ubuntu VM, sign in as a non-root user with a key, inspect `ps`, `systemctl status`, and `journalctl`, and serve a local page with Nginx (7 h). Record one service start, its listening address, and a relevant log line (2 h).
- **Independent Python (3 h).** Write `can_read_mode` from scratch to classify a few synthetic permission strings. Refactor the rules into a function, and assert the expected outputs for allowed and denied samples.
- **Output and pass check.** Save an SSH, service, journal, and HTTP transcript. Show a key-based login and a `curl` HTTP 200 from the VM’s Nginx listener. Explain the file permission required to read the sample page.
- **8–10 h fallback.** Use one disposable VM, one user, and the default local Nginx page. Defer writing a custom service unit.
- **Explain without AI.** How do UID, file permissions, a systemd unit, a process, and a bound port relate?
- **Resources** [Ubuntu OpenSSH](https://ubuntu.com/server/docs/how-to/security/openssh-server/) · [Ubuntu users](https://ubuntu.com/server/docs/how-to/security/user-management/) · [systemd journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) · [Nginx beginner’s guide](https://nginx.org/en/docs/beginners_guide.html)

### Week 3

*21 Dec 2026 – 27 Dec 2026 · M01*

Distinguish DNS, routing, TCP, TLS, and HTTP symptoms. First-line troubleshooting starts by finding the hop that failed.

- **DevOps, project, and career (11 h).** Draw the local path and work one CIDR containment example (2 h). From host and container viewpoints, use `dig`, `ip route`, `ss`, and bounded `curl` on the intended FinanceTracker path. Compare a successful health request with a request to a known unused local port. Inspect the lab VM’s firewall rules (7 h). Save the sanitized first troubleshooting case and review three role descriptions (2 h).
- **Independent Python (3 h).** Use `urllib.request` with a timeout to read a public or local health endpoint. Catch a connection failure and keep network I/O separate from formatting. Test the formatter with fixed sample values.
- **Output and pass check.** Save a short DNS/TCP/HTTP diagnostic table with commands, vantage points, and results. Correctly classify the successful HTTP response and the unused-port result, and show whether two sample subnets overlap.
- **8–10 h fallback.** Trace the local frontend and one unused port. Work one CIDR example and save both results.
- **Explain without AI.** What does a resolved hostname prove? How would you distinguish connection failure from an HTTP 403?
- **Resources** [MDN HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) · [Ubuntu firewall guide](https://ubuntu.com/server/docs/how-to/security/firewalls/) · [BIND dig reference](https://bind9.readthedocs.io/en/latest/manpages.html#dig-dns-lookup-utility) · [ss manual](https://man7.org/linux/man-pages/man8/ss.8.html)

### Week 4

*28 Dec 2026 – 3 Jan 2027 · M01 · M02*

Automate a repeatable operational check with Git history that a teammate can review.

- **DevOps, project, and career (11 h).** Review branches, diffs, quoting, exit codes, and `.gitignore` (2 h). Write the first Bash version of `net-triage.sh` with a URL argument, a deadline, a readable result, and nonzero failure status. Commit on a scratch branch and review a local diff or draft PR (7 h). Verify the Week 4 gate and summarize the roles sampled this month (2 h).
- **Independent Python (3 h).** Read synthetic health results from JSON, use a dictionary to group outcomes, and add functions for success/failure counts. Assert the result for normal and empty input.
- **Output and pass check.** Show two Bash invocations against the running proxy and an unused local port with exit codes `0` and nonzero respectively. Show the script in a clean Git diff and the Week 4 evidence. Broader M01 triage stages remain available in the milestone.
- **8–10 h fallback.** Ship the Bash HTTP check, two saved exit-code results, and a readable commit. Defer extra flags and output formatting.
- **Explain without AI.** Why quote arguments, use a timeout, and return a nonzero exit code? How does an ignored file differ from a tracked file?
- **Resources** [Bash manual](https://man7.org/linux/man-pages/man1/bash.1.html) · [Pro Git recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) · [Python I/O](https://docs.python.org/3/tutorial/inputoutput.html)

### Week 5

*4 Jan 2027 – 10 Jan 2027 · M02*

Read existing service behavior and automate a small part of log review. This develops scripts you can maintain under pressure.

- **DevOps, project, and career (11 h).** Review how request logs separate route, status, and timing from personal data (2 h). Make a synthetic log fixture resembling sanitized FinanceTracker health traffic. Use shell tools to count requests by HTTP status class. Document a reproducible invocation and redact any example from real logs (7 h). Record one diagnostic question the script answers and review its scope (2 h).
- **Independent Python (3 h).** Write an independent log parser with functions, a dictionary by status class, file I/O, and exception handling for malformed input. Exercise a good file, a malformed line, and a missing file.
- **Output and pass check.** Show the expected counts on a synthetic fixture and a nonzero exit status with a readable message for a missing file.
- **8–10 h fallback.** Use a simple three-field fixture and demonstrate the missing-file case. Defer report formatting.
- **Explain without AI.** When should malformed data be skipped, and when should a CLI return an error?
- **Resources** [Python I/O](https://docs.python.org/3/tutorial/inputoutput.html) · [Python tutorial on errors](https://docs.python.org/3/tutorial/errors.html) · [pytest quickstart](https://docs.pytest.org/en/stable/getting-started.html)

### Week 6

*11 Jan 2027 – 17 Jan 2027 · M00 · M02*

Run the existing FastAPI tests and make database initialization reproducible. This connects application knowledge with deployment and CI.

- **DevOps, project, and career (11 h).** Review FinanceTracker’s fixture and FastAPI startup path (2 h). Create a disposable PostgreSQL instance with separate network and volume, explicit test-only configuration, and matching test credentials. Confirm the target before importing the app. Run Alembic to head and the backend suite, then inspect any test isolation or fixture failures (7 h). Record database isolation and actual results (2 h).
- **Independent Python (3 h).** In the existing app’s approved test branch, write a small read-only `/version` endpoint using a test version value and a pytest assertion. Use a virtual environment and dependencies compatible with the repo. If app edits are deferred, independently write a health-route test and explain how you would add release metadata.
- **Output and pass check.** Record `alembic upgrade head`, `alembic current` matching the expected head, and the existing suite’s pytest result. Keep the M00 box open if the existing suite or migration remains unverified.
- **8–10 h fallback.** Verify isolation and migration to head, then run a relevant test file and preserve the rest as pending.
- **Explain without AI.** Why must `DATABASE_URL` be set before import, and why can a request dependency override leave startup using a different connection?
- **Resources** [Python venv](https://docs.python.org/3/library/venv.html) · [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/) · [Alembic tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html)

### Week 7

*18 Jan 2027 – 24 Jan 2027 · M06*

Understand images, containers, build context, environment settings, and logs. These are the basics of diagnosing containerized workloads.

- **DevOps, project, and career (11 h).** Read the existing Dockerfiles and identify the build base and runtime entrypoint (2 h). Build the existing FastAPI image and production frontend image, run a temporary backend against the Week 6 database, and inspect its logs and effective configuration without printing secrets (7 h). Record the build inputs, image identifiers, and smoke results (2 h).
- **Independent Python (3 h).** Extend your health client to accept a base URL and timeout, parse response JSON, and return distinct success and failure outcomes. Add tests using a canned HTTP response.
- **Output and pass check.** Show a backend image ID, an isolated container startup, and a successful health smoke request. Explain which values are built into the image and which arrive at container start.
- **8–10 h fallback.** Build and inspect the backend image and prove one smoke request. Defer the frontend build to Week 8.
- **Explain without AI.** What is the difference between an image, a running container, a build argument, and a runtime environment variable?
- **Resources** [Docker learning guides](https://docs.docker.com/learn/) · [Python urllib](https://docs.python.org/3/library/urllib.request.html)

### Week 8

*25 Jan 2027 – 31 Jan 2027 · M01 · M06*

Reproduce the multi-container deployment and verify the boundary between browser, proxy, API, and database.

- **DevOps, project, and career (11 h).** Review Compose networks, DNS names, port mapping, and named volumes (2 h). Launch a separate FinanceTracker lab project with synthetic data, separate ports and volumes, and the existing Caddy proxy. Test `/api/health`, inspect service discovery, restart the test database container, and verify a synthetic fixture remains (7 h). Record the Week 8 evidence and assign observed production-baseline gaps to their repositories and later milestones (2 h).
- **Independent Python (3 h).** Read synthetic `docker compose ps` JSON or a fixture representing its output. Validate expected service names and report a missing or unhealthy service with a test.
- **Output and pass check.** Record the isolated project name, a browser/proxy HTTP 200, an internal backend or database connection check, and evidence that the disposable PostgreSQL volume retained its fixture over the restart.
- **8–10 h fallback.** Verify a separate Compose project, the proxy route, and the named test volume. Defer extra reverse-proxy experiments.
- **Explain without AI.** Why does `localhost` inside the backend differ from the host’s `localhost`, and how does a volume outlive a container?
- **Resources** [Docker Compose](https://docs.docker.com/compose/) · [Docker volumes](https://docs.docker.com/engine/storage/volumes/) · [Caddy reverse proxy](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy)

### Week 9

*1 Feb 2027 – 7 Feb 2027 · M00 · M07*

Make changes testable on every PR and get comfortable explaining a pipeline in an interview.

- **DevOps, project, and career (11 h).** Read GitHub Actions jobs, steps, triggers, and runner isolation (2 h). Add a FinanceTracker PR workflow that installs dependencies, starts an isolated PostgreSQL service with test-only configuration, and runs the checks that passed locally (7 h). Review a run and practice explaining one Linux or CI scenario aloud (2 h).
- **Independent Python (3 h).** Write a small command that formats pytest exit results and emits a useful error line. Test success, test failure, and an unexpected code with fixed inputs.
- **Output and pass check.** Link one completed workflow run and its checked-out commit. Identify the test database setup and verify what merge controls are configured before checking M00’s CI task.
- **8–10 h fallback.** Get one PR-triggered backend test workflow running. Defer frontend checks and optional lint integration.
- **Explain without AI.** What is the difference between a failed workflow, a required check, and a branch rule?
- **Resources** [GitHub Actions quickstart](https://docs.github.com/en/actions/get-started/quickstart) · [pytest quickstart](https://docs.pytest.org/en/stable/getting-started.html)

### Week 10

*8 Feb 2027 – 14 Feb 2027 · M06 · M07*

Publish a traceable image and learn why a release should refer to its digest. Build and release roles routinely work with registries and reusable artifacts.

- **DevOps, project, and career (11 h).** Choose one approved registry and review permissions, tags, and digest pinning (2 h). Build the backend and frontend after passing CI, tag by commit, and publish with workflow-scoped credentials. Pull one image by digest and run a smoke check (7 h). Record the run, image digest, and a mock answer about rollout safety (2 h).
- **Independent Python (3 h).** Write and test a digest-format validator and a small release manifest serializer using only synthetic values. Include invalid-input behavior.
- **Output and pass check.** Link a successful workflow and record image digests tied to the Git commit. Demonstrate that pulling the recorded digest returns the same artifact.
- **8–10 h fallback.** Publish and verify the backend image digest, and keep the frontend image pipeline as the next pending task.
- **Explain without AI.** What can change when an image tag is reused, and what does a digest pin?
- **Resources** [GitHub publishing Docker images](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images) · [Amazon ECR overview](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html)

### Week 11

*15 Feb 2027 – 21 Feb 2027 · M03 · M04*

Learn AWS access and networking before launching anything. Junior operators need to explain what a route and a security group each control.

- **DevOps, project, and career (11 h).** Verify the approved AWS account, exact Free plan expiration and remaining credits, MFA, short-lived access, region, budget alerts, and the credential finding’s status (2 h). Map one VPC, subnet, route, security group, EC2 role, and private S3 storage for a $0 out-of-pocket lab using eligible services. Practice safe read-only CLI identity and resource inventory queries. If approved, prepare the minimal short-lived network and one lab instance (7 h). Review cost and record the plan and ownership (2 h).
- **Independent Python (3 h).** Process a sanitized, saved AWS CLI JSON inventory without cloud credentials. Extract only fields required for a cost or ownership review, and handle missing tags.
- **Output and pass check.** Record safe access and budget evidence and a diagram that matches the intended network and app ports. Show the allowed browser and management paths and how PostgreSQL stays private. Leave cloud checks pending if approvals are unavailable.
- **8–10 h fallback.** Complete the cost and access preflight, one read-only CLI check if approved, and the minimum network diagram. Launch the host in Week 12.
- **Explain without AI.** Why do routes, security groups, and IAM solve different problems? Where does a browser request enter the VPC?
- **Resources** [AWS IAM practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · [Amazon VPC overview](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html) · [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) · [Amazon S3 overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)

### Week 12

*22 Feb 2027 – 28 Feb 2027 · M04 · M06 · M07*

Deploy the existing application to one approved EC2 host and start applying. This produces the first external release story for interviews.

- **DevOps, project, and career (11 h).** Confirm MFA, budget alert delivery, network exposure, DNS/TLS, and the synthetic-data decision before deployment (2 h). Install or verify the runtime, deploy the existing Compose stack with an approved image or build, use Session Manager or constrained SSH, and verify the browser path and persistence (7 h). Capture a sanitized smoke result and begin targeted applications (2 h).
- **Independent Python (3 h).** Extend the health client to read the target from an argument or environment variable, tolerate slow responses within a deadline, and validate the expected JSON body. Add a mock for a failed response.
- **Output and pass check.** Show a successful browser or HTTPS probe through the approved EC2 edge, the application response and port boundary, and the Week 12 CI/image evidence. Record the lab window and applications separately. If DNS or AWS access is pending, capture the local equivalent and leave that gate pending.
- **8–10 h fallback.** Use the approved minimal host and one external smoke check, and submit at least one well-matched application if available. Defer extra infrastructure and UI polish.
- **Explain without AI.** Which ports are published, who can reach them, and how would you tell a DNS problem from a reverse-proxy or database problem?
- **Resources** [EC2 getting started](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EC2_GetStarted.html) · [AWS Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html) · [Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https)

### Week 13

*1 Mar 2027 – 7 Mar 2027 · M05*

Make a reviewable infrastructure change in Terraform. IaC roles value accurate plan reading and the ability to reason about replacements.

- **DevOps, project, and career (11 h).** Learn providers, HCL, inputs, outputs, state, and the `init`/`plan`/`apply`/`destroy` lifecycle (2 h). Build a local fixture or an approved disposable lab resource separate from the FinanceTracker deployment. Review the plan, apply it if approved, observe state, and review a narrowly scoped cleanup plan before removing the disposable resource (7 h). Review application feedback and do the Week 13 FDE interest check (2 h).
- **Independent Python (3 h).** Write a parser for a small sanitized Terraform plan JSON fixture. Report create/change/delete counts and return a distinct exit code for an unexpected delete.
- **Output and pass check.** Save `terraform validate` and a reviewed plan showing the expected action, plus apply/cleanup evidence if using an approved resource. Identify a deletion or replacement in a sample plan and explain how it affects the resource.
- **8–10 h fallback.** Use a local Terraform resource and a compliant plan. Defer an AWS apply until the cost and access window is available.
- **Explain without AI.** What is Terraform state, and why can a seemingly small configuration edit require resource replacement?
- **Resources** [HashiCorp Terraform AWS tutorials](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) · [Python tutorial](https://docs.python.org/3/tutorial/)

### Week 14

*8 Mar 2027 – 14 Mar 2027 · M05*

Describe AWS networking and compute as Terraform code. This makes infrastructure reviewable and repeatable.

- **DevOps, project, and career (11 h).** Read the provider, dependency graph, and plan syntax (2 h). Model the minimal VPC, subnet, route, security group, and one approved EC2 host. Use verified host initialization and protect the existing FinanceTracker resources from replacement. Apply only an approved import or disposable lab plan (7 h). Save a sanitized plan review and record time/cost (2 h).
- **Independent Python (3 h).** Use `ipaddress` to validate sample subnet containment and overlap. Write independent tests for one valid design and one rejected design.
- **Output and pass check.** `terraform validate` passes and the plan matches the intended network and EC2 exposure. If an approved lab apply runs, check the expected routes, service health, and follow-up plan. Identify any unapplied operation clearly.
- **8–10 h fallback.** Model the VPC, one subnet, and security group. Stop at a reviewed plan if the lab window is unavailable.
- **Explain without AI.** How do Terraform references create dependencies, and which additions or replacements do you expect this plan to make?
- **Resources** [Terraform AWS tutorials](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) · [Terraform import](https://developer.hashicorp.com/terraform/language/import) · [EC2 instance initialization](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html)

### Week 15

*15 Mar 2027 – 21 Mar 2027 · M05*

Know how to make state safe and explain what belongs in a reusable Terraform module.

- **DevOps, project, and career (11 h).** Review inputs, outputs, state sensitivity, and locking (2 h). Extract one useful module or clearly named root. Use a private versioned encrypted S3 state backend with an agreed state key, locking, and least-privilege access once approved. Verify migration/import and check for drift using the lab state location (7 h). Write short setup and recovery instructions (2 h).
- **Independent Python (3 h).** Read and validate a sanitized JSON export of Terraform outputs. Make missing output names and unexpected types visible in tests. Keep files containing state and credentials out of your parser fixtures.
- **Output and pass check.** Show a successful `terraform init` and state access with the scoped role, evidence that locking is configured and tested on a separate state key, and a checked follow-up plan. Demonstrate that local state and environment files are ignored.
- **8–10 h fallback.** Extract one small reusable resource group and review the remote-state configuration. Record remote backend verification as pending.
- **Explain without AI.** What would happen if two users applied at once, and why can a state file contain sensitive data?
- **Resources** [Terraform S3 backend and locking](https://developer.hashicorp.com/terraform/language/backend/s3) · [Developing Terraform modules](https://developer.hashicorp.com/terraform/language/modules/develop)

### Week 16

*22 Mar 2027 – 28 Mar 2027 · M06 · M07*

Release the same container artifact through a repeatable pipeline with an approval and rollback path.

- **DevOps, project, and career (11 h).** Review scoped deployment roles, repository/environment trust, and the migration policy (2 h). Use GitHub Actions OIDC and one protected deployment environment. Deploy an approved digest to the lab host, verify the full path, then restore the previous compatible digest and rerun the smoke check (7 h). Link the workflow, change record, and measured rollback time (2 h).
- **Independent Python (3 h).** Write a release verification function that compares the approved and deployed digests. Add independent tests for match, mismatch, and missing evidence.
- **Output and pass check.** The workflow uses a short-lived role, reports the deployed digest, and produces a passing application smoke check. Record successful rollback and why the prior image is compatible with the database schema.
- **8–10 h fallback.** Automate the smoke check and test digest rollback in local Compose. Keep AWS deployment automation pending if account controls are unavailable.
- **Explain without AI.** Why use a protected environment and a digest? When does an image rollback require a separate database recovery decision?
- **Resources** [GitHub Actions OIDC in AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) · [GitHub publishing Docker images](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images)

### Week 17

*29 Mar 2027 – 4 Apr 2027 · M04 · M10 · M11 · M12*

Receive a signal, diagnose the symptom, and prove data is recoverable. These are everyday cloud operations skills.

- **DevOps, project, and career (11 h).** Choose a useful availability or host alarm and log retention for the lab (2 h). Send a test notification to the approved recipient and trace a normal or simulated symptom using sanitized logs. Store an encrypted synthetic PostgreSQL backup off the host and restore it into an isolated target. Verify the app and fixture, then record the time to recover and age of the restored data (7 h). Record the Week 17 gate and case report (2 h).
- **Independent Python (3 h).** Summarize a synthetic alarm or recovery event file into a timeline. Use typed timestamps, check malformed entries, and write tests for measured durations.
- **Output and pass check.** Capture alarm delivery, one diagnostic conclusion, and a restored synthetic record through the recovered app. Link measured recovery and rollback times and the verified Terraform/pipeline evidence.
- **8–10 h fallback.** Prove the isolated restore and one test notification if possible. Keep additional dashboard work and any unavailable alarm check pending.
- **Explain without AI.** What is the difference between an alarm, a symptom, and a root cause? How do RTO and RPO differ?
- **Resources** [CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) · [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup-dump.html) · [AWS recovery verification](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel_backing_up_data_periodic_recovery_testing_data.html)

### Week 18

*5 Apr 2027 – 11 Apr 2027 · M08*

Recognize how Kubernetes reconciles a Deployment and how to inspect it through kubectl.

- **DevOps, project, and career (11 h).** Review the control plane, kubeconfig context, Pods, and Deployments (2 h). Create a local kind cluster, verify the context, load the known FinanceTracker backend image, and use an isolated PostgreSQL instance with network access from the Pod. Deploy the backend and smoke-test `/health` through port-forward (7 h). Save manifests and evidence (2 h).
- **Independent Python (3 h).** Write a function to summarize Pod phases from a synthetic `kubectl get pods -o json` fixture. Add tests for missing fields, a Ready Pod, and a Pending Pod.
- **Output and pass check.** Confirm the context is local, record backend Pod and rollout status, and get an HTTP 200 through the port-forward with the disposable database in use.
- **8–10 h fallback.** Deploy the backend and its disposable database and show the health request. Defer the frontend deployment.
- **Explain without AI.** What does a Deployment manage that a lone Pod does not, and why verify kubeconfig context before applying a manifest?
- **Resources** [kind quick start](https://kind.sigs.k8s.io/docs/user/quick-start/) · [Kubernetes basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/)

### Week 19

*12 Apr 2027 – 18 Apr 2027 · M08*

Wire Kubernetes Services, DNS, namespaces, and app configuration. This is where many workload connectivity problems show up.

- **DevOps, project, and career (11 h).** Review Service selectors, cluster DNS, ConfigMaps, and Secrets (2 h). Create a FinanceTracker lab namespace and configure frontend/backend Services and the disposable database connection. Keep test secrets outside Git. Use port-forward to verify the frontend proxy and check Service endpoints and DNS inside the namespace (7 h). Save a routing and configuration note (2 h).
- **Independent Python (3 h).** Validate sanitized Service and Pod labels from JSON fixtures. Test matching labels, missing labels, and an empty selector as separate cases.
- **Output and pass check.** `kubectl get endpointslices` shows the expected backends, service DNS resolves from the applicable Pod, and `/api/health` returns 200 through the frontend path.
- **8–10 h fallback.** Prove one internal Service and the backend’s database path. Keep frontend and explicit namespace review pending if needed.
- **Explain without AI.** What must match for a Service to reach a Pod, and how are a ConfigMap and a Secret used differently?
- **Resources** [Kubernetes basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/) · [Kubernetes configuration](https://kubernetes.io/docs/concepts/configuration/)

### Week 20

*19 Apr 2027 – 25 Apr 2027 · M01 · M08*

Control rollout, scaling, and common resource settings in local Kubernetes.

- **DevOps, project, and career (11 h).** Review desired replica counts, Deployments, resource requests, and startup, liveness, and readiness probes (2 h). Use `/health` for liveness and verify a database-aware readiness check for the lab deployment. Apply resource requests, scale replicas, roll to a second known image and back (7 h). Record rollout status, health results, and revision IDs (2 h).
- **Independent Python (3 h).** Parse a fixture of rollout history and revision records. Return the currently approved revision and test what happens when a revision has no recorded digest.
- **Output and pass check.** Show requests, applicable probes, a Ready replica-count change, a successful rollout, a rollback, and a working service path after rollback.
- **8–10 h fallback.** Verify liveness/readiness and one rollout in the local namespace. Carry the scale and rollback evidence forward if you cannot finish.
- **Explain without AI.** How would a failing readiness probe affect traffic, and how does that differ from liveness? What does a CPU request affect?
- **Resources** [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [Kubernetes probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)

### Week 21

*26 Apr 2027 – 2 May 2027 · M08*

Diagnose a common Kubernetes problem from evidence and explain storage and permissions at a junior level.

- **DevOps, project, and career (11 h).** Review events, `describe`, logs, RBAC, and persistent volumes (2 h). In a disposable namespace, observe a controlled Service selector mismatch or a bad image reference. Diagnose it, restore the manifest, and verify service health. Inspect PVC binding and test one least-privilege permission with `kubectl auth can-i` (7 h). Save the case report and check the Week 21 gate (2 h).
- **Independent Python (3 h).** Group synthetic Kubernetes event records by reason and first/last timestamp. Unit-test ordering, duplicates, and missing timestamps.
- **Output and pass check.** Show the symptom, the `kubectl` evidence that explained it, the manifest change, and the recovered path. Demonstrate one RBAC check, a PVC inspection, and the Week 21 deployment evidence.
- **8–10 h fallback.** Resolve one controlled Pod or Service issue from events, logs, and manifest evidence. Inspect the PVC and one RBAC result before closing.
- **Explain without AI.** When do you look at events, logs, or Endpoints? What survives deletion of a Pod, and what permission should the app have?
- **Resources** [Kubernetes application debugging](https://kubernetes.io/docs/tasks/debug/debug-application/) · [Kubernetes persistent volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) · [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)

### Week 22

*3 May 2027 – 9 May 2027 · M04 · M05 · M06 · M07*

Demonstrate the release chain from Git through CI and Terraform to the running FinanceTracker deployment.

- **DevOps, project, and career (11 h).** List required inputs, current gaps, and the expected commit and image digest (2 h). Reproduce the approved lab from the recorded infrastructure baseline, route the change through CI, and verify frontend, API, and disposable PostgreSQL behavior. Keep the kind deployment as a separate demo path (7 h). Capture evidence and update the portfolio architecture diagram (2 h).
- **Independent Python (3 h).** Independently rebuild the smoke checker or log parser from a blank file. Read official docs if needed, then compare it with the earlier script and run the tests.
- **Output and pass check.** Link the commit, CI run, reviewed Terraform plan, deployed image digest, and a successful end-to-end smoke check. An unavailable AWS environment remains an explicit blocker for the cloud portion.
- **8–10 h fallback.** Verify the release chain in local Compose and clean up evidence links. Reserve the next approved time window for any cloud checks.
- **Explain without AI.** How does a reviewed Git commit become the image running on EC2, and which artifacts let you prove the chain?
- **Resources** [Terraform AWS tutorials](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) · [GitHub Actions quickstart](https://docs.github.com/en/actions/get-started/quickstart)

### Week 23

*10 May 2027 – 16 May 2027 · M05 · M12*

Prove that setup and recovery instructions work from a clean environment.

- **DevOps, project, and career (11 h).** Review the runbook for prerequisites, reproduction, rollback, restore, and acceptance steps (2 h). Follow it from a clean workspace or ask a reviewer to trace it. Rebuild the agreed lab target when approved, restore a synthetic backup, and verify normal app use (7 h). Fix unclear steps and record measured recovery evidence (2 h).
- **Independent Python (3 h).** Write a small loader for the runbook’s backup verification manifest. Validate required metadata and compare a known fixture checksum without accessing personal data.
- **Output and pass check.** A clean run produces a usable deployment and passes a synthetic-data recovery check. Record time to first working request, elapsed restore time, and any missing steps the runbook needed.
- **8–10 h fallback.** Follow the local setup and isolated restore from scratch and capture blockers for the approved AWS rebuild.
- **Explain without AI.** Which inputs must exist before you start a recovery, and what evidence shows the data and app are usable afterward?
- **Resources** [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup-dump.html) · [AWS periodic recovery testing](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel_backing_up_data_periodic_recovery_testing_data.html)

### Week 24

*17 May 2027 – 23 May 2027 · M04 · M10 · M11 · M12*

Review the security, cost, and operational evidence a teammate would need to trust the project.

- **DevOps, project, and career (11 h).** Check scoped roles, published ports, Git history handling, backup access, budget alerts, and remaining AWS resources (2 h). Verify that notes and demo outputs contain synthetic data and no secrets. Finish three incident-style reports from actual findings or the Weeks 3, 17, and 21 isolated exercises. Perform only approved cleanup after checking retention (7 h). Review the current bill or lab inventory and update the runbook (2 h).
- **Independent Python (3 h).** Parse a synthetic cloud inventory and flag an unattached volume or unowned lab resource without performing deletion. Test unknown and in-use resources.
- **Output and pass check.** Show three labeled case reports with symptom, evidence, resolution, and follow-up. Publish a sanitized summary of the security and cost checks and record any resource intentionally retained.
- **8–10 h fallback.** Review credentials, exposure, and idle cost first. Consolidate the case notes with existing evidence and keep unfinished reports open.
- **Explain without AI.** What still costs money after EC2 is stopped, and how can a report distinguish a real production incident from a lab exercise?
- **Resources** [AWS IAM practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) · [EC2 stop and start](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html)

### Week 25

*24 May 2027 – 30 May 2027 · Portfolio · interviews*

Make the work easy to review and explain honestly in a hiring screen.

- **DevOps, project, and career (11 h).** Read the current portfolio copy against the job postings logged so far (2 h). Prepare a focused README, architecture diagram, two evidence-based CV bullets, and short stories for release, debugging, and recovery. Run a timed technical mock and submit targeted applications (7 h). Review where your answers lacked evidence and fix one gap (2 h).
- **Independent Python (3 h).** In a fresh file, solve a small operations task from your own interview list such as grouping HTTP errors from a log. Narrate the choices, add a test, and record the time and help used.
- **Output and pass check.** The portfolio walkthrough links to reproducible evidence, two CV bullets match it, and a mock interview and application-review notes are recorded.
- **8–10 h fallback.** Finish the README, two CV bullets, and one technical mock or application. Move optional portfolio polish out of the week.
- **Explain without AI.** Explain the project in 90 seconds and give a two-minute example of a release, verified rollback, or investigation.
- **Resources** [GitHub README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) · [Portfolio and job preparation](appendix/A3-portfolio-and-interview.md#six-month-job-preparation)

### Week 26

*31 May 2027 – 6 Jun 2027 · Readiness review*

Show that you can operate and explain the system independently and keep the job-search process moving.

- **DevOps, project, and career (11 h).** Review the six checkpoint results and choose the missing proof most likely to affect interviews (2 h). Reproduce a release or isolated restore from the runbook, take a timed Linux or Kubernetes troubleshooting assessment, and run a mock interview focused on gaps from real screening (7 h). Update evidence, applications, and the next month’s top priority from observed feedback (2 h).
- **Independent Python (3 h).** Write a small health or fixture-analysis tool without AI. Include arguments, failure handling, and tests, then explain the code and one debugging choice before requesting review.
- **Output and pass check.** Demonstrate the project, show the evidence from the independent troubleshooting exercise, and present the release and recovery checks behind your claims. Record practice and application activity plus the next skills gap to address.
- **8–10 h fallback.** Finish one end-to-end verification, one short troubleshooting exercise, and an application review. Keep the exact incomplete gate visible.
- **Explain without AI.** What would you check after a deploy raises HTTP 5xx? When would you roll back, when would you restore, and how would you explain the trade-off?
- **Resources** [Kubernetes troubleshooting](https://kubernetes.io/docs/tasks/debug/debug-application/) · [AWS recovery verification](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel_backing_up_data_periodic_recovery_testing_data.html) · [Job preparation](appendix/A3-portfolio-and-interview.md#six-month-job-preparation)
