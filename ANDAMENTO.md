# Project status

Historical checkpoint on October 2, 2026, followed by the October 14 Renovate pilot. See the [report](REPORT.md) for a consolidated account and the [execution log](docs/execution-2026-10-02.md) for timing and validation scope.

## October 2, 2026

- 30 unit and six integration tests passed, along with Ruff lint and formatting. Docker access was recovered through authorized execution. API liveness and readiness, the gateway, PostgreSQL, and observability services were verified. The previous API waited in `Created` while the gateway initialized.
- Verified both application identities, usage attribution by persisted key, idempotent bootstrap, and client rejection from administration. The reserve served fallback. Total failure returned 502, upstream deadlines were bounded, and mock counters showed the four-attempt ceiling. Unit tests covered 504 behavior.
- API and gateway traces correlated. Prometheus labels were controlled. Review of 804 traces and runtime logs found none of the searched prompt markers and local credentials.
- The mock workload completed 775 requests in 60 s at concurrency four, with zero observed errors. p50 was 286 ms, p95 was 422 ms, and the maximum was 1.902 s. Hardware was Windows 11, i7-1255U, 12 threads and 15.7 GiB RAM.
- Ollama `qwen3:4b` served ten successful calls, with a first latency of 31.974 s and subsequent p50 and p95 of 5.464 s and 7.020 s. The reserve `llama3.2:3b` also responded.
- All 804 records survived a PostgreSQL/gateway restart and an API rollback between distinct images. The current image, health, and chat response were restored.
- PySpark 3.5.5 validated Decimal spend, nulls, deduplication, and idempotent Parquet. The sanitized export reconciled 804 records across seven app/model groups. The Databricks notebook compiled and passed its local transformation assertions. The user reported matching Free Edition fixture results and idempotent Parquet on October 2. The remote workspace and Volume cell were outside local validation.
- Terraform 1.13.3 formatting, validation, and three mocked tests passed. The private preparation plan listed 26 creates, zero changes or deletions, a zero-task service, and placeholder digests. The local AWS image test covered DB and API readiness, idempotent bootstrap, a mock request, and selected canaries. RDS/TLS was assessed independently in the real demo.
- CI run `37021265817` passed lint, unit, integration, and both image builds. Commit `1169697` and tag `v0.1.0` passed runs `37024332345` and `37024823542`. [GitHub Actions](https://github.com/marcosjcn94-bit/genai-platform-lab/actions)
- The AWS estimate was USD 0.76 for four hours including reserves. The separately authorized execution lasted about 38 minutes. It confirmed RDS TLS 1.3, health, two identities, fallback, persistence, and 585 screened CloudWatch events. Teardown removed 25 Terraform resources. The final snapshot was deleted with specific authorization, and direct inventory confirmed zero automatic backups or demo databases. The runtime secret entered seven-day recovery. Billing remained unconfirmed. [Estimate](docs/aws-evaluation-2026-10-02.md) · [AWS evidence](docs/aws-demo-2026-10-02.md)
- Native Codex CLI loaded after backup and TOML normalization of global settings and explicitly identifying the Git root. Managed sessions can still have different access policies.
- Performance values describe the recorded local lab. Spend persistence is asynchronous and the usage report marks unknown values as null. Batch reconciliation covers the records returned by the source.

Raw local evidence is in ignored `.tools/` and `artifacts/` directories.

## October 14, 2026 — Renovate pilot

- Run `38572984880` passed in 2m35s and produced Spark PR #5, Grafana PR #6, and Dashboard #7. Renovate PRs triggered manual workflow approval.
- GovERP run `38575101716` passed and produced PRs #8 and #9. Dependabot retained uv/npm/Actions coverage and Renovate covered Docker Compose. Regulatory Copilot `38575100537` and the private repository pilot `38575102577` passed without dependency updates.
- AIRWAY's initial Renovate PR #1 was held at this checkpoint on a pre-existing R dependency-lock mismatch. Its test and CodeQL jobs passed.
- The private template retained a ceiling of five concurrent PRs and a 30-minute job timeout. It used no auto-merge or persisted cache/artifacts. Temporary files occupied 33.74 MiB. Repository-specific permission to open PRs is needed, and vulnerability alerts require an additional permission.
