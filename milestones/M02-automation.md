# Milestone M02 — Python, Bash and PowerShell Automation

*Phase 02 · ~2 weeks · Months ~2–2.6 · Prerequisites: M00, M01 · Unlocks: M03, and every tool you will write for the platform*

## FinanceTracker tasks

- [ ] Package a reusable Python operational tool with documented installation, help, and exit codes. Verify it runs from a clean environment.
- [ ] Implement an API client with timeouts, pagination, bounded retries with jitter, and a retry budget. Test successful pagination and retry limits with fixtures.
- [ ] Build a Bash wrapper for a recurring FinanceTracker check and verify that it reports which step failed with a nonzero exit status.
- [ ] Build a small PowerShell inventory or validation command and verify structured output and error handling.
- [ ] Run the relevant lints and focused tests in CI and record the workflow result.

## Why this phase exists

- [ ] **Optional section review.** Identify the FinanceTracker goal this phase supports.

The JD asks for *"automation/scripting experience using Python, Bash, PowerShell"* and *"automation solutions"*. You already write Python services well; this phase is about a different craft — **tools that other engineers and pipelines depend on**, that must fail loudly and safely at 3 a.m. It is short because you have a head start. It sits here because from M04 onwards you will script the cloud, and a script that silently half-succeeds against a cloud API is how incidents start.

PowerShell is named in the JD and signals a Microsoft-heavy enterprise. The target is **read, modify and write small tools fluently** — not mastery.

## Concepts to learn

- [ ] **Optional section review.** Connect the concepts needed for this phase to a FinanceTracker task.

- **Scripts vs tools.** When a script needs tests, packaging, a `--help`, versioning and a changelog. Rule of thumb: the second person who runs it, or the first pipeline.
- **Bash safety:** `set -euo pipefail` and its sharp edges (pipelines, `|| true`, subshells), quoting, `trap` for cleanup, exit codes as an API, `shellcheck`.
- **Idempotency:** running twice produces the same result. Check-then-act vs desired-state. Why this is Terraform's core idea too.
- **Python tooling:** `argparse`/`typer` CLIs, `logging` with structured output, `pyproject.toml` packaging, `uv` or `pipx` install, type hints, pytest with fakes for external calls.
- **Calling cloud-style APIs correctly:** pagination, throttling (HTTP 429 / `ThrottlingException`), retries with **exponential backoff and full jitter**, timeouts on every call, partial failure reporting. You will meet AWS's `botocore` retry modes in M04.
- **Dry-run and confirmation patterns** for destructive tools. `--dry-run` default for anything that deletes.
- **PowerShell model:** objects not text in the pipeline, `Get-Member`, `Where-Object`/`Select-Object`, modules, `-WhatIf`/`-Confirm`, error handling with `try/catch` and `$ErrorActionPreference`. PowerShell 7 runs on Linux.
- **Secrets in scripts:** never in arguments (visible in `ps`), never in logs; read from environment or a secret store.

## Architecture decisions in this phase

- [ ] **Optional section review.** Review the options and trade-offs that apply to FinanceTracker’s architecture.

Minor, recorded in the tooling README rather than as a numbered ADR:
- **Problem:** Which language for which tool?
- **Options:** everything in Bash; everything in Python; split by purpose.
- **Decision:** Bash for thin glue and diagnostic scripts that must run anywhere (`net-triage.sh`, `inject-fault.sh`); Python for anything with API calls, pagination, retries or data; PowerShell for one Windows/Azure-flavoured admin tool in M13 and read-fluency now.
- **Trade-offs:** two-and-a-half languages to maintain; justified by the JD and by using each where it is strongest.

## Hands-on labs

- [ ] **Optional section review.** Review the lab outcomes and identify any checks that could support the FinanceTracker work.

1. **Break `set -e`.** Write a Bash script where a failing command inside a pipeline or `if` is silently ignored. Fix it. *Proves: you know the edges of the safety net.*
2. **Bounded retries.** Use a mocked HTTP transport to verify how often a FinanceTracker read-only smoke check retries a transient response before stopping.
3. **Pagination.** Use `GET /transactions?skip=0&limit=100` as the contract for offset-pagination tests with synthetic response fixtures.
4. **Idempotent tool.** A script that creates a directory structure, user and systemd unit — safe to run ten times. Prove by running it ten times.
5. **PowerShell objects.** Rewrite a small Bash log-parsing pipeline in PowerShell 7 using objects rather than `awk`. Note what became easier and what became harder.
6. **Shellcheck and ruff in CI.** Add both to the existing CI workflow; fix every warning or justify each suppression in a comment.

## Project implementation

- [ ] **Optional section review.** Compare the proposed implementation with the FinanceTracker components in scope.

- `platform/scripts/runway-tools/` — a Python package (`pyproject.toml`, `typer` CLI, tests) with:
  - A read-only FinanceTracker inventory command using a selected protected list endpoint. Test pagination against synthetic responses.
  - `runway-tools smoke --base-url` — a smoke test that exits non-zero with a clear message; the pipeline in M07 will call it.
  - A shared `http` helper with timeouts, backoff with jitter and a retry budget — every later tool uses it.
- `platform/scripts/net-triage.sh` can supply DNS, route, TCP, and HTTP diagnostics when a smoke check fails.
- `platform/scripts/pwsh/Runway.Tools/` — a PowerShell module skeleton with one function (`Get-RunwayHealth` calling `/readyz` across endpoints, returning objects).
- CI: `shellcheck`, `ruff`, `mypy` and tests for the tools package.

## Engineering problems to hit deliberately

- [ ] **Optional section review.** Review the listed failure symptoms and the signals that could distinguish their causes.

| Problem | How to cause it | What you should learn |
|---|---|---|
| Silent partial failure | Loop over items, ignore one error | Tools must report partial success explicitly |
| Retry amplification | Immediate retries at scale | Backoff, jitter, retry budgets |
| Secret leaked via `ps` | Pass token as CLI argument | Environment or stdin, never argv |
| Destructive script run twice | Non-idempotent create/delete | Desired-state thinking |
| Hung script in CI | No timeout on an HTTP call | Every network call needs a deadline |

## Troubleshooting exercises

- [ ] **Optional section review.** Walk through the diagnostic steps for a relevant example using the evidence described.

- **"The nightly seeding job reports success but half the data is missing."** Cause: an exception swallowed inside a loop plus an early pagination exit. Find it from logs alone, then fix the tool so this failure is impossible to miss.
- **"A read-only monitoring check sends a burst of calls after transient errors."** Review its retry budget and test it with a mocked HTTP transport.

## Runway deliverables

- [ ] **Optional section review.** Identify which example artifacts are useful references for the FinanceTracker deliverables.

- `platform/scripts/runway-tools/` package with tests, installable with one command
- Shared HTTP helper with timeout, backoff + jitter, retry budget, and tests for each
- Repeatable read-only FinanceTracker checks with bounded retries
- `platform/scripts/pwsh/Runway.Tools/` with one working, `-WhatIf`-aware function
- CI running shellcheck, ruff, mypy, pytest

## Runway completion criteria

- [ ] **Optional section review.** Compare the example criteria with the verification evidence required for the FinanceTracker tasks.

- Your retry helper, under 50% injected failure, keeps upstream request rate within 2× baseline (measured), where naive retry exceeded 5×.
- Every tool exits non-zero on any partial failure and prints which items failed.
- Explain `set -euo pipefail` and two situations where it does *not* stop the script.
- Read an unfamiliar 50-line PowerShell script and explain what it does, including the pipeline object types.
- A failed read-only check reports the failed operation without exposing record data.

## Mentor checkpoints

- [ ] **Optional section review.** Review the prompts and capture any questions relevant to the current work.

- **Review:** bring the HTTP helper. Expect: "What is the maximum time a caller can wait in the worst case?" and "What happens if the server is down for ten minutes?"
- **The failure I'll inject after you think you're done:** an API that returns HTTP 200 with an error in the body, and one that paginates with a cursor that sometimes repeats. Your tool must not report success.

## Resources

- [ ] **Optional section review.** Consult a listed resource for a concept or task in this milestone.

- AWS Architecture Blog, "Exponential Backoff and Jitter" (Marc Brooker) — the whole post; you will cite it in M19.
- Google Shell Style Guide + ShellCheck wiki — read the wiki pages for SC2086, SC2155, SC2181.
- Python Packaging User Guide — "Packaging Python Projects"; Typer docs — "Tutorial: First Steps", "CLI Arguments", "Testing".
- *Learn PowerShell in a Month of Lunches* — ch. 6–10 (pipeline, objects, formatting, filtering) only.

## Estimate vs actual

- [ ] **Optional section review.** Review the estimate and compare it with measured effort or cost when available.

| | Hours | Cost |
|---|---|---|
| Planned | 20 | $0 |
| Actual | | |
| Variance note | | |
