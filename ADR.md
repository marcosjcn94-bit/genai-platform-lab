# Architecture decisions

1. **Usage and spend.** LiteLLM and PostgreSQL are the source. Exports and Parquet tables can be regenerated from the usage records.
2. **Identity.** The server derives application identity from an external credential and assigns one virtual key per application. The client cannot choose its identity, provider, or retry policy.
3. **Cost.** Local mock and Ollama are the default. The October 2, 2026 AWS demo had authorization for up to four hours and a USD 2 credit reserve. AWS regional resources were confined to `us-east-2`. The teardown created a final snapshot, which was later deleted with separate authorization. The reserve was a planning estimate.
4. **Reliability.** LiteLLM owns retries and fallback. The API forwards each call once. Integration with mock counters confirmed the four-attempt ceiling.
5. **Privacy.** Telemetry uses explicitly allowlisted attributes. Message content and credentials stay outside the application telemetry.
6. **Interfaces.** Swagger UI, Grafana, Jaeger, and the administrative report provide the demonstration interfaces.
7. **Workflow.** The original project used the `implementation` branch. The user selected a low guidance level.
8. **Benchmark.** Use nearest rank for p95. Only successful primary-model responses count in the Ollama latency sample, with the first request reported separately.
9. **Databricks.** Generate one importable notebook from the canonical job and synthetic fixture. Local Spark and remote Free Edition runs provide separate evidence.
10. **AWS evaluation.** Use a temporary internal mock demo over ECS Exec. Review the plan and resolve logging, administration, database, and cleanup requirements before provisioning.
11. **AWS preparation.** Bootstrap and export use one optional container in the same task. Redeploy after use to remove it. Keep the master key out of the API. Pin PostgreSQL 16.15, gate readiness on the database, enable deletion protection, and give the final snapshot a unique suffix. Terraform tests use a mocked provider. The private placeholder plan served preparation only.
12. **Renovate rollout.** The pilot used a SHA-pinned action on a weekly/manual schedule, limited `GITHUB_TOKEN` permissions, grouped minor/patch changes, separate major changes, and human review before merge. Four repositories received the workflow. At that checkpoint one PR was held on a pre-existing R test failure. [Historical rollout](ANDAMENTO.md#october-14-2026--renovate-pilot)

[Original architecture diagram and README](https://github.com/marcosjcn94-bit/genai-platform-lab/blob/23edb00/README.md)
