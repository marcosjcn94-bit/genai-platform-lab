# Implementation log

This log records dated implementation and verification observations. Later changes may supersede statements about open work.

## October 1, 2026

- Initialized Git on `implementation` from the initial plan and project rules. Global Python was 3.13 and the project chose isolated Python 3.12 through uv. Docker CLI was installed, and the engine was initially inaccessible.
- The vertical integration passed idempotent key setup and denied client administration. A synthetic response recorded 12 tokens and zero spend. The persisted `api_key` hash was checked against the SHA-256 of the key. `/key/info` did not return the secret itself.
- FastAPI derived the two identities, enforced the request schema and payload limit, and forwarded distinct keys. The usage report applied pagination, deduplication, and UTC intervals. The initial suite passed 26 unit tests.
- Gateway retries, fallback, and deadlines used separate aliases so counters could identify each scenario. Observability services and gateway readiness responded, then Docker pipe access blocked the final API retest. The next day's check resolved the interruption.
- Added independent CI phases for lint/format, unit, Compose integration, and builds. Local load and Ollama measurements were deferred until the API recovered.
- PySpark 3.5.5 passed Decimal, null, deduplication, totals, and repeatable Parquet checks. Databricks remote execution was deferred.
- Terraform 1.13.3 and AWS provider 6.14.1 passed formatting, backendless init, and validate following checksum verification. Cloud provisioning remained outside that day's scope.

## October 2, 2026

- Docker allowed authorized access and showed the API waiting in `Created`. Build/start, health checks, and bootstrap recovered the local stack. `docker compose ps --all` is the proper flag.
- Backed up global Codex settings and normalized multiline OTel inline tables for TOML 1.0. Explicit Git root detection and `codex features list` passed. Managed policy remained a separate constraint.
- 30 unit and six integration tests passed. Four regression cases guided the correction to nearest-rank Ollama p95 and success filtering. The mock run recorded 775 requests in 60 s at concurrency four, zero errors, and 422 ms p95. Ten primary calls succeeded, and the reserve responded separately.
- 804 records survived restart and rollback. Seven Parquet groups reconciled with the sanitized usage export. The embedded notebook fixture converts duration integers to float before Spark `DoubleType` construction. The user later reported both Databricks success markers after a local run had covered only transformation cells.
- GitHub run `37021265817` passed all five jobs. Commit `1169697` and tag `v0.1.0` passed their CI. Review of 804 traces, runtime logs, and 324 versions of files across seven inspected commits found none of the screened local secret values.
- Historical instruction excluded `1.md` from the work. AWS financial, identity, quota, and inventory records were kept in ignored private artifacts. Regional public price data and the Decimal formula gave USD 0.764761 for four hours plus reserves.
- Preparation corrected the ECS logging command, introduced a temporary admin container, pinned PostgreSQL 16.15, tied readiness to database connectivity, and specified deletion protection and unique final snapshots. Three mocked Terraform tests passed. The private plan used 26 proposed creates, zero changes/deletions, zero tasks, and placeholder digests. The AWS provider used temporary in-memory credentials. A local image test confirmed API and DB readiness, idempotent bootstrap, the mock call, and selected canaries.
- After authorization, the AWS demonstration lasted about 38 minutes. Images were published by real digest. The healthy Fargate task used PostgreSQL 16.15 over TLS 1.3 and demonstrated application isolation, idempotent bootstrap, bounded fallback, and four persistent usage records. Screening 585 CloudWatch events found no configured canaries or runtime secrets.
- Teardown removed 25 Terraform resources, confirmed empty state, and verified the AWS inventory. The snapshot was created and later deleted with separate authorization. A check at 18:52 UTC confirmed zero demo snapshots, automatic backups, and databases. Local reports were retained. The runtime secret entered seven-day recovery and billed cost was unconfirmed.
- ECR login required an isolated temporary Docker authentication configuration on Windows. It was removed after push. CloudWatch CLI output needed UTF-8. A helper SDK was installed only under `.tools/`.

## October 14, 2026 — Renovate pilot

- The pilot pinned `renovatebot/github-action` v46.3.8 to `f0f41e5f2e706165f6814b1d0f0d0e319de7d1d9` and used a weekly/manual workflow, `GITHUB_TOKEN`, no auto-merge, and five concurrent PRs with 30-minute timeout. PRs #2–#4 corrected permissions and target setup.
- Run `38572984880` succeeded in 2m35s, found 45 dependencies in nine files, and opened Spark #5, Grafana #6, and Dashboard #7. The generated PRs required manual approvals for Actions.
- GovERP run `38575101716` (1m17s) opened #8 and #9. Regulatory Copilot `38575100537` (1m06s) and the private pilot `38575102577` (1m10s) opened no updates. The runs reported missing vulnerability-alert permission. GovERP kept Dependabot for uv/npm/GitHub Actions and Renovate for Compose.
- AIRWAY PR #1 retained its original R research-image dependency mismatch at this checkpoint. Other checks were successful. The five repositories enabled GitHub-token PR creation/approval with default token permissions read-only.
- The private template's GitHub Actions permission requires repository-specific setup. Temporary rollout folders used 33.74 MiB in 602 files and the pilot checkout 0.26 MiB in 78 files. The workflows persisted no artifacts or caches.

[Original log](https://github.com/marcosjcn94-bit/genai-platform-lab/blob/23edb00/MEMORIA.md) · [Execution and validation](docs/execution-2026-10-02.md)
