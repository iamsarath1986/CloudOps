# DevOps learning status

Updated 2026-12-31 (Asia/Dubai).

- **Milestones complete** 0 of 23
- **FinanceTracker tasks** 2 verified, 119 pending
- **Optional section reviews** 0 of 276 checked

## Next steps

1. Continue [Week 2](WEEKLY_STUDY_PLAN.md#week-2) in the disposable `cloudops-week2` guest by checking `systemctl show --property=MainPID nginx.service` and `sudo ss -ltnp 'sport = :80'`. Match the service's main PID to the socket's process list and identify the listening address.
2. Before the [Week 11 AWS lab](WEEKLY_STUDY_PLAN.md#week-11), confirm the exact Free plan expiry and remaining credit balance, plus the account owner, region, and budget alert recipient. Keep the scheduled labs on a $0 out-of-pocket target and capture cloud evidence by Week 17 on 4 April. Estimate any optional EKS and Bedrock capstone costs separately.
3. Keep the [M00 audit](milestones/M00-foundations.md#financetracker-tasks) open. Its two verified tasks support Week 1. The isolated startup, tests, and migrations are scheduled for Week 6. The CI verification is scheduled for Week 9.

For Python self-study, resume with the [Python for DevOps guide](python/README.md#next-exercise). It records the verified disk checker and how to continue from another machine.

## Weekly progress

**Current focus** Week 2 public-key SSH login and Nginx's running state are verified on the disposable Ubuntu guest. The main PID and listening address are next. The Week 0 AWS setup details remain open. [Weekly plan](WEEKLY_STUDY_PLAN.md)

Check a week when its pass check and independent explanation are verified. Record each week’s status, hours if shared, the diagnosed problem or blocker, and links to the evidence. Python skills practice is optional self-study. Record the checkpoint result at Weeks 4, 8, 12, 17, 21, and 26. The milestone totals below count verified technical tasks.

- [ ] [Week 0](WEEKLY_STUDY_PLAN.md#week-0) · Setup in progress
- [x] [Week 1](WEEKLY_STUDY_PLAN.md#week-1) · Linux shell and FinanceTracker request path verified
- [ ] [Week 2](WEEKLY_STUDY_PLAN.md#week-2) · Users, services, and SSH in progress
- [ ] [Week 3](WEEKLY_STUDY_PLAN.md#week-3) · Network diagnosis
- [ ] [Week 4](WEEKLY_STUDY_PLAN.md#week-4) · Bash and Git
- [ ] [Week 5](WEEKLY_STUDY_PLAN.md#week-5) · Log analysis and automation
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
- **2026-12-07 · Week 1 file-handling practice.** The learner’s scratch directory listing showed the original `notes.txt` and the renamed `file-practice/notes-review.txt`. A read-only `cmp` check verified identical contents. The intermediate `notes-copy.txt` was absent. The next practice uses `head` and `tail` on a synthetic service log.
- **2026-12-07 · Week 1 log practice.** In the scratch repository, the learner showed the first and last two lines of a five-line synthetic log with `head` and `tail`, counted one match with `rg` piped to `wc -l`, and showed that the saved `errors.log` contained the timeout entry. A read-only comparison verified that `errors.log` contains exactly the matching line. Next is the FinanceTracker request path.
- **2026-12-07 · Week 1 FinanceTracker proxy check.** The learner located the Vite proxy configuration and the Compose target `http://backend:8000`. Their host request to `http://127.0.0.1:5173/api/health` returned `HTTP/1.1 200 OK` and `{"status":"ok"}`. A separate `docker compose ps` check in FinanceTracker confirmed frontend port `5173` and backend mapping `8001` to `8000`. The independent request-path explanation is next.
- **2026-12-08 · Week 1 guided request-path walkthrough.** The learner identified host port `5173` and the Compose service `backend`, then identified `/health` after distinguishing the URL path from the Python file that defines the route. The unaided summary and Python practice are open.
- **2026-12-08 · Capstone budget preference.** The learner is open to paying for separately itemized charges for an optional advanced capstone. Price cluster hours, worker compute and storage, Bedrock usage, and the chosen network services before scheduling that lab. The capstone budget is open. [EKS pricing](https://aws.amazon.com/eks/pricing/) · [Bedrock pricing](https://aws.amazon.com/bedrock/pricing/)
- **2026-12-08 · Week 1 request-path note.** The learner saved `file-practice/request-path.txt` in the scratch repository. The note identified the frontend on port `5173`, Vite’s path rewrite, and `http://backend:8000` as the target for `/health`. The earlier `curl` result provides the response evidence. The five-line synthetic log has one `ERROR` match and is ready for the independent Python check.
- **2026-12-08 · Assessment scope and Week 1 completion.** The learner asked to skip Python skills assessments. The Week 0 navigation and Git baseline is verified by the earlier port-mapping explanation and staged diff in the scratch repository. Week 0 remains open for AWS details. Week 1 passed using the learner’s shell output, the one matching line in the synthetic log, the FinanceTracker HTTP 200 response, and the request-path explanation in the scratch repository. The next exercise is Linux file permissions.
- **2026-12-08 · Week 2 started with file permissions.** In the scratch repository, the learner supplied `ls -l` output for `file-practice/service.log` showing mode `-rw-rw-r--` and owner and group `user`. They correctly explained that the owner and group can read and write and that others can only read. Next, practice changing permissions on a disposable copy.
- **2026-12-08 · Week 2 controlled permission exercise.** In the scratch repository, the learner ran `chmod 644 permissions-demo.log` and showed the copy as `-rw-r--r--` and the original `service.log` as `-rw-rw-r--`. A read-only `stat` confirmed modes `644` and `664` respectively, with both files owned by `user:user`. A read-only `cmp` confirmed identical contents. Next, inspect the current shell user's UID and group membership.
- **2026-12-08 · Week 2 observed user and group identity.** The learner reported UID `1000`, primary GID `1000`, and membership in group `1000` from `id`. They correctly matched that group to the scratch file. A read-only `stat` in the scratch repository confirmed `service.log` has owner `user` with UID `1000` and group `user` with GID `1000`. Next, inspect the current shell process with `ps`.
- **2026-12-08 · Week 2 observed shell process.** The learner's `ps -p "$$" -o pid,ppid,user,comm` output from the scratch directory on Ubuntu showed `bash` at PID `164204`, parent PID `155159`, running as `user`. Next, identify the parent process and PID 1 on that Ubuntu system.
- **2026-12-08 · Week 2 observed parent process and init.** The learner ran `ps -p "$PPID,1" -o pid,ppid,user,comm` from the scratch directory. Their Ubuntu output showed `systemd` at PID `1` running as `root`, and the shell's parent at PID `155159` running as `user` with the displayed command name `gnome-terminal-`. Next, inspect an existing systemd service with `systemctl status`.
- **2026-12-08 · Week 2 observed process ancestry.** From the scratch directory on Ubuntu, the learner ran `ps -p "$PPID,4816,1" -o pid,ppid,user,comm`. Matching each `PPID` to a `PID` in this and the previous output verified the chain from Bash (`164204`) to GNOME Terminal (`155159`), the user-level `systemd` (`4816`), and the system-level `systemd` running as root (`1`).
- **2026-12-09 · Week 2 observed service status.** On the learner's Ubuntu system, `systemctl status --no-pager --lines=0 systemd-journald.service` showed `active (running)` with main PID `429`. Next, use `journalctl` to inspect entries for the same unit.
- **2026-12-09 · Week 2 observed service log.** The learner shared a `journalctl` entry from their Ubuntu system at `Nov 16 08:33:16`. It showed that journald received a runtime journal flush request. The entry's PID `429` matched the main PID from the service status check. Next, inspect package metadata for Nginx and OpenSSH.
- **2026-12-09 · Week 2 observed APT metadata.** The learner's `apt-cache policy nginx openssh-server` output on Ubuntu showed `Installed: (none)` for both packages. The local cache listed candidates `1.24.0-2ubuntu7.21` for Nginx and `1:9.6p1-3ubuntu13.20` for OpenSSH Server from Ubuntu's Noble updates and security repositories. Next, check the local VM inventory for the disposable service lab.
- **2026-12-09 · Week 2 observed local VM inventory.** The learner's read-only `virsh` listing on Ubuntu showed one running guest, `centos10`. The SSH and Nginx exercise calls for a disposable Ubuntu guest. Next, identify the active storage pools and networks for a separate guest.
- **2026-12-09 · Week 2 observed libvirt storage and network inventory.** The learner's read-only `virsh` output showed active storage pools `boot`, `Downloads`, and `images`, plus the active, persistent `default` network. Next, prepare the SSH public key for the lab. Pool capacity and network forwarding mode still need verification before guest creation.
- **2026-12-09 · Week 2 controlled SSH key preparation.** The learner shared the SHA-256 fingerprint for the dedicated Ed25519 public key labeled `cloudops-week2`. A read-only fingerprint check of the public key file matched the learner's output. Key-based login remains pending until the lab guest is running.
- **2026-12-09 · Week 2 observed VM storage and NAT configuration.** The learner's read-only libvirt checks reported `550.09 GiB` available in the `images` pool and `<forward mode='nat'>` for the `default` network. Next, verify the Ubuntu 24.04 LTS amd64 cloud image against the published checksum before import. [Official checksum manifest](https://cloud-images.ubuntu.com/releases/noble/release/SHA256SUMS)
- **2026-12-09 · Week 2 controlled image verification.** The learner's SHA-256 check for `ubuntu-24.04-server-cloudimg-amd64.img` returned `OK`. A second local check against the downloaded Canonical manifest matched, and `qemu-img info` confirmed a QCOW2 disk. Next, boot a separate copy in the local libvirt lab. [Official checksum manifest](https://cloud-images.ubuntu.com/releases/noble/release/SHA256SUMS)
- **2026-12-09 · Week 2 controlled Ubuntu guest creation.** The learner reported that `virt-install` completed domain creation for the disposable lab. It displayed an advisory about using the generic OS profile. Guest state, DHCP lease, and public-key SSH login still need verification.
- **2026-12-09 · Week 2 observed guest state and address.** The learner's read-only libvirt checks showed `cloudops-week2` as `running` and reported an IPv4 DHCP lease of `192.168.122.60/24`. Next, test SSH as the non-root `ubuntu` user with the dedicated key.
- **2026-12-09 · Week 2 verified SSH login.** The learner used the dedicated key and public-key authentication to connect from the Ubuntu host to the disposable guest. SSH saved the guest's Ed25519 host key on first connection. The remote `id` command returned `uid=1000(ubuntu)`, and `hostname` returned `cloudops-week2`. Next, install and inspect Nginx on the guest.
- **2026-12-09 · Week 2 observed Nginx service start.** In the disposable Ubuntu lab, the learner's `systemctl status nginx.service` output showed `active (running)` since `13:07:55 UTC`. Next, verify the main PID and listening socket.
- **2026-12-30 · Optional Python practice.** The learner wrote a [disk usage classifier](python/disk_check.py). In CloudOps, a direct run with the saved value of 90 printed `CRITICAL`. Checks with sample values confirmed `OK` at 0 and 79, `WARNING` at 80 and 89, and `CRITICAL` at 90 and 100. The next exercise is to move the conditions into a function that returns the status.
- **2026-12-30 · Optional Python function practice.** The learner moved the classification into `classify_disk_usage` in [disk_check.py](python/disk_check.py). The script printed the expected four results, and direct function calls in CloudOps verified the returned strings at 0, 79, 80, 89, 90, and 100. The next exercise is to classify the root filesystem using the used and total bytes from `shutil.disk_usage`.
- **2026-12-30 · Optional Python filesystem practice.** In CloudOps, [disk_check.py](python/disk_check.py) calculated 42.59% usage for the root filesystem, which matched a separate check using filesystem metadata. The script printed `OK`. Controlled inputs verified both thresholds and returned `WARNING` for 170 used out of 200 (85%). The next exercise is to include the measured percentage in the output.
- **2026-12-30 · Optional Python string formatting practice.** In CloudOps, [disk_check.py](python/disk_check.py) printed `OK | / | 42.6%`. Controlled inputs confirmed that 79.96% and 89.96% display as 80.0% and 90.0% while retaining their respective `OK` and `WARNING` statuses. The next exercise is to report each status through a process exit code.
- **2026-12-30 · Optional Python exit code practice.** In CloudOps, [disk_check.py](python/disk_check.py) exited with codes 0, 1, 1, and 2 for controlled inputs of 79%, 80%, 89%, and 90%. The live run and all controlled runs printed nothing. Each branch calls `sys.exit()` before the classifier returns or the caller prints the status. The next step is to return the status, print the result, and then exit with the corresponding code.
- **2026-12-30 · Optional Python exit code follow-up.** The classifier in [disk_check.py](python/disk_check.py) now returns a status, and the caller prints it before exiting. In CloudOps, a live run printed `OK` and exited with 0. Controlled runs verified `OK` and 0 at 79%, `WARNING` and 1 at 80% and 89%, and `CRITICAL` and 2 at 90%. The current output contains only the status. The earlier path and percentage display can be restored in the print call.
- **2026-12-30 · Optional Python disk checker verification.** The learner restored the formatted output in [disk_check.py](python/disk_check.py). A live CloudOps run printed `OK | / | 42.6%` and exited with 0. Controlled runs verified the full output and exit codes 0, 1, and 2 at and just below both thresholds, including values whose displayed percentages round up.
- **2026-12-30 · Optional Python command-line argument practice.** In CloudOps, live and controlled checks confirmed that [disk_check.py](python/disk_check.py) queries `/` by default and `/tmp` when supplied as an argument. Controlled runs with `/tmp` returned the expected status and exit codes 0, 1, and 2. The output still labels the measurement as `/` because the print call uses a literal path. The follow-up is to display the same path passed to `disk_usage()`.
- **2026-12-30 · Optional Python path display verification.** The learner updated [disk_check.py](python/disk_check.py) to print the selected path. Live CloudOps runs displayed `OK | / | 42.6%` and `OK | /tmp | 1.0%`, both with exit code 0. Controlled runs confirmed that the printed path matches the path passed to `disk_usage()` and verified exit codes 0, 1, and 2 at and just below the thresholds.
- **2026-12-30 · Optional Python study guide.** Added a [portable guide](python/README.md) with the disk checker checkpoint and commands for resuming on another Ubuntu machine. The next practice task is handling a missing path with a dedicated error message and exit code 3.
- **2026-12-31 · Optional Python exception handling attempt.** In CloudOps, [disk_check.py](python/disk_check.py) caught `FileNotFoundError` and sent the expected message to standard error. The missing-path run exited with 1 because `sys.exit()` received a string. Live checks of `/` and `/tmp` and controlled checks of codes 0, 1, and 2 passed. The [exercise](python/README.md#missing-path-exercise) stayed open for exit code 3.
- **2026-12-31 · Optional Python exception handling follow-up.** A missing-path run in CloudOps printed the expected message and exited with 3. The message went to standard output, and standard error was empty. Live paths and controlled threshold checks passed. The [exercise](python/README.md#missing-path-exercise) stayed open for the standard error check.
- **2026-12-31 · Optional Python exception handling verified.** In CloudOps, the [missing-path exercise](python/README.md#missing-path-exercise) passed with the expected message on standard error, empty standard output, and exit code 3. Live runs checked `/` and `/tmp`. Controlled runs at 79%, 80%, 89%, and 90% verified exit codes 0, 1, 1, and 2. The [next exercise](python/README.md#next-exercise) is to write repeatable threshold tests.

## Milestones

| Milestone | Status | Completed tasks | Pending tasks |
|---|---|---:|---:|
| [M00 — Prerequisite audit](milestones/M00-foundations.md#financetracker-tasks) | In progress | 2 | 3 |
| [M01 — Linux and networking](milestones/M01-linux-networking.md#financetracker-tasks) | In progress | 0 | 9 |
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

