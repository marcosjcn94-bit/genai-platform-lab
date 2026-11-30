# GenAI Platform Lab
## Reproducible routing, usage attribution, and observability

**Marcos Júlio Cabral Netto**

The lab tested whether a small LiteLLM-based platform could attribute model use to authenticated applications, apply bounded fallback, and reconcile usage through a downstream batch workflow. A deterministic mock run handled 775 requests at concurrency four in 60 seconds with no observed request errors and p95 latency of 421.923 ms. The recorded release validation was completed on October 2, 2026.

## Method

FastAPI authenticates each application and selects a distinct LiteLLM virtual key. LiteLLM handles routing, timeouts, retries, and fallback. The usage report reads paginated LiteLLM spend records in a half-open UTC window and derives application identity from the persisted key. PySpark aggregates the sanitized export or the synthetic fixture into daily Parquet output. Prometheus and Grafana display operational metrics, and OpenTelemetry propagates traces to Jaeger.

The tests exercised application isolation, success and error responses, fallback, and request deadlines with the mock provider. A separate Ollama run used `qwen3:4b` for ten sequential primary calls. A local rollback exercise switched between two API images and checked health, chat, and persisted usage. Terraform was checked with a mocked provider before a separately authorized, temporary AWS demonstration. [Contracts](docs/contracts.md) · [Execution record](docs/execution-2026-10-02.md)

## Results

| Validation | Recorded outcome |
| --- | --- |
| Automated validation | 30 unit and six integration tests passed in the recorded run. CI also checked lint, formatting, Terraform, and image builds. |
| Local mock load | 775 requests in 60 seconds, concurrency four, zero observed errors, p95 of 421.923 ms. |
| Local Ollama | Ten primary calls without failures. The first call took 31.974 s, and the following nine had p50 of 5.464 s and p95 of 7.020 s. |
| Persistence and batch | 804 records survived the restart and API rollback exercise. The PySpark output reconciled with the usage report across seven groups. |
| Telemetry review | Checked 804 traces and application logs for the recorded secrets and canaries. None of the searched values was found. |
| Databricks Free Edition | The user reported matching fixture results and idempotent Parquet reruns. |
| Temporary AWS demo | Verified a healthy Fargate task with the mock provider, RDS PostgreSQL over TLS 1.3, both application identities, bounded fallback, and four persisted usage records. The deployment window lasted about 38 minutes. |

[AWS evidence and cleanup](docs/aws-demo-2026-10-02.md) · [Databricks procedure and evidence](docs/databricks.md) · [Release CI](https://github.com/marcosjcn94-bit/genai-platform-lab/actions/runs/37024823542)

## Interpretation and limits

These measurements apply to the recorded local hardware, small synthetic workload, and chosen models. The first Ollama call had an uncontrolled initial model-loading state. The mock run used Windows 11 on an Intel Core i7-1255U with 12 threads and 15.7 GiB RAM. Its p50 was 286 ms and its maximum latency was 1.902 s. The load result gives an observed latency distribution for that mock scenario. Production capacity and service-level objectives remain unmeasured. The telemetry inspection covered specific secrets and canaries. A comprehensive security assessment was outside the exercise.

The Databricks result was reported by the user and covers the embedded fixture and its Parquet output. The AWS demo used an internal mock endpoint, one Fargate task, and one private database. The teardown removed 25 Terraform resources, and the final snapshot was deleted with separate authorization. Actual infrastructure charges were still unconfirmed in the execution record. The cost estimate and the zero mock-provider spend describe different quantities. [Databricks evidence](docs/databricks.md) · [AWS cost assumptions](docs/aws-evaluation-2026-10-02.md)
