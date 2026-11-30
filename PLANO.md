# Original implementation plan

Planning checkpoint updated October 1, 2026. This document records intended work. Measured outcomes are in the [project status](ANDAMENTO.md) and [report](REPORT.md).

## Scope

Deliver a reproducible local GenAI platform with LiteLLM, per-application identity, attributed usage, bounded fallback, observability, and declarative cloud infrastructure. LiteLLM provides routing and owns usage persistence in PostgreSQL. A narrow FastAPI adapter authenticates the caller. The project avoids a second usage ledger and keeps vector search outside scope. The original plan targeted a platform engineering role. The exact job posting was unavailable.

Use local Ollama or a deterministic mock by default. The planning machine had 16 GB RAM, Intel Iris Xe graphics, and `qwen3:4b`, `llama3.2:3b`, and several Qwen 2.5 models. Plan the primary and reserve around the first two models. Docker Desktop was installed, and its daemon was initially stopped.

## Implementation decisions

- **Identity and metering.** Assign a distinct LiteLLM virtual key to each example application. Validate identity at the API boundary and choose the corresponding internal key on the server. Keep the master key on the gateway and administrative side. Query paginated spend records, attribute by persisted key, and identify estimated prices separately from recorded spend. Confirm attribution with a single vertical request first. [Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) · [Usage tracking](https://docs.litellm.ai/docs/proxy/cost_tracking)
- **Reliability.** Keep finite timeouts, retries, fallback, and backoff under LiteLLM. Limit payload and tokens. Simulate a failed primary and count attempts. Use safe 4xx, 502, and 504 errors and separate liveness from readiness without inference in either check. [Routing](https://docs.litellm.ai/docs/routing)
- **Observability.** Use Prometheus, Grafana, and local Jaeger with OpenTelemetry. Propagate `traceparent` and restrict emitted attributes. Omit secret, personal, prompt, and response data. Keep user, application, and key identifiers out of metric labels. Use operational route/model dimensions and confirm metric names from a running lab. [LiteLLM telemetry](https://docs.litellm.ai/docs/proxy/logging) · [Jaeger](https://www.jaegertracing.io/docs/2.21/getting-started/)
- **Batch and Databricks.** Read a synthetic fixture or sanitized LiteLLM export, aggregate by day/application/model, and compare token, spend, latency, and error totals. Store Parquet and exercise idempotence. Evaluate remote Free Edition separately after local validation. [Free Edition limits](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)
- **AWS.** Declare a minimum internal mock demo in Terraform for `us-east-2`. Use static checks by default. A temporary deployment requires separate concrete authorization, current pricing and credits, permitted services, and a defined cleanup window. Its mock workload covers a subset of the local Ollama/observability demo.
- **Tools.** Start with Docker Compose, pytest, Ruff, Terraform CLI, and GitHub Actions. Use a bounded load script suited to the available local tools. Consult primary docs or Context7 as needed. Keep lint and formatting checks explicit, and consider pre-commit only if the local cycle benefits. Keep handwritten modules small and record architectural decisions and implementation notes.

## Delivery phases

| Phase | Evidence | Dependency |
| --- | --- | --- |
| Foundation | Git, project instructions, ADR, execution log, contracts, dependency pins, Docker/Ollama preflight | Establish interfaces first |
| Vertical slice | PostgreSQL/LiteLLM, local and mock routes, one virtual key, and one attributed request | Confirm cost-free metering |
| Core platform | Second identity, authenticated API, UTC usage report, fallback, and safe errors | One owner for shared routing and metering contracts |
| Observability and CI | Prometheus/Grafana/Jaeger/OTel, mocked fixtures, independent lint, tests, and image-build jobs | Begin after the vertical contract |
| Local demo | Ollama, restart persistence, bounded load, release and rollback commands | Record runtime observations |
| PySpark | Deterministic aggregation, fixture reconciliation, and Parquet | Export schema stable |
| Terraform | Region, IAM, database, networking, estimates, cleanup and mock checks | Can proceed alongside batch |
| Databricks | Evaluate free quota, execute embedded fixture where permitted, compare with local Spark | User signs in if required |
| Handoff | README with Windows setup, short demo, evidence, CI, runbook, and limits | After integration |

## Validation contract

- Verify two isolated application identities and reject missing/invalid credentials, spoofed identity, unknown models, out-of-range payloads, and unsupported options.
- Confirm bounded fallback/retry attempts, returned serving model, timeout behavior, and safe messages. Ensure probes never trigger inference.
- Reconcile application-level token and spend records with LiteLLM/PostgreSQL. Restart and roll back the API while preserving records.
- Inspect traces and logs for configured canaries, prompt content, credentials, and personal data. Verify low-cardinality metrics.
- Run independent CI stages and short local mock/Ollama workloads. Record scenario, machine, command, p95, and error rate. Production SLOs require different measurements.
- Reconcile fixture and sanitized export in PySpark. Check remote Databricks separately if accessible.
- Run Terraform formatting, backendless initialization, and validation. An authorized authenticated plan has its own gate. [Terraform validate](https://developer.hashicorp.com/terraform/cli/commands/validate)

## AWS tooling and cost limits

The project region is `us-east-2`. Agent Toolkit commands use the toolkit service region `us-east-1`. Verify AWS CLI v2 and `uv` from official installers, preserve existing config, and use the selected profile `marcosjcn94`. At the planning checkpoint neither executable was available in PATH and installers were unreachable.

1. Set the selected profile region with `aws configure set region us-east-2 --profile marcosjcn94`. Use `aws login --region us-east-2 --profile marcosjcn94` and complete browser authentication. Keep credentials, account identifiers, and login URLs private.
2. Check `aws sts get-caller-identity --profile marcosjcn94` without storing full identifiers. The guide recorded 12-hour credentials with renewal for up to 90 days. Verify current terms before reuse.
3. If Toolkit is needed, run its interactive setup with `aws configure agent-toolkit --yes --region us-east-1 --profile marcosjcn94`. Back up global Codex config first. Reconcile any existing `aws-mcp` profile and add only `AWS_MCP_PROXY_PROFILES=marcosjcn94` when needed. Verify skills with `aws agent-toolkit list-available-skills --region us-east-1 --profile marcosjcn94` in the authenticated setup.
4. Verify the free plan, current credit balance and validity, allowed services, prices, and spending limit. Terraform formatting and validation create no infrastructure. If approved, run for the authorized duration, monitor usage, destroy approved resources, and verify residual cost/inventory.

[Official Toolkit setup](https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/refs/heads/main/setup-instructions/setup.md) · [AWS regional rules](https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/refs/heads/main/rules/aws-starter-rules.md) · [Free experience services](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html)

The original Portuguese planning record, including the initial candidate tree and workflow notes, remains available at the pre-translation commit. [Original plan](https://github.com/marcosjcn94-bit/genai-platform-lab/blob/23edb00/PLANO.md)
