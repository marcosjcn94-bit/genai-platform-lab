# Execution and validation on October 2, 2026

The plan was approved on October 2, 2026. Work ran on `implementation` starting from `fc9ccf1`.

## Local recovery and validation

- Recovered Git/Docker access and preserved local credentials and the PostgreSQL volume. Docker was accessible outside the session sandbox. The previous API was in `Created`. The existing branch held the active runtime evidence. API live/ready returned HTTP 200 after the stack and identities were restored.
- The baseline command `uv run --frozen pytest -q` passed 26 tests with six deselected and a Starlette/AnyIO deprecation warning. Ollama served `qwen3:4b` and `llama3.2:3b`. The repository already held `fc9ccf1` and publishing used a fast-forward branch.
- Recovered the global Codex configuration after backing up and normalizing multiline inline OTel TOML tables. CLI 0.160.0 and `codex features list` loaded. Managed policy stayed in force, and no nested Codex inference ran.
- Six integration tests passed, covering vertical usage, API and gateway, three reliability cases, and tracing/metrics. A direct rerun also passed in 132.66 s. The CI required the observability overlay before trace tests.
- Benchmark work added four failing regression cases first and passed 30 unit tests after the correction. Ollama uses nearest-rank p95 and includes only successful primary responses. Ten primary calls succeeded. The first request took 31.974 s, followed by p50 5.464 s and p95 7.020 s. The initial model-loading state was uncontrolled. One API call to reserve `llama3.2:3b` used 31 tokens.
- Mock load ran 775 requests in 60 s at concurrency four with zero errors and p95 0.421923 s. PostgreSQL and gateway restart retained 804 identical records. The actual sanitized export and PySpark aggregation reconciled all 804 records in seven app/model groups. The rollback switched distinct API images and verified health, chat, and persistence before restoring the current image.
- Local PySpark fixture checks produced `BATCH_OK`. The embedded notebook added float conversion for fixture durations after Spark rejected integer input for `DoubleType`. Its local rerun produced `NOTEBOOK_LOCAL_OK`. The remote Volume step was outside local evidence. The user later reported matching fixture results and idempotent Parquet in Free Edition, resolving the earlier authentication blocker. [Notebook procedure](databricks.md)
- Review of 804 traces and API/gateway/mock logs found none of the searched markers or credentials. Ruff, JSON/YAML syntax and tracked-file secret checks passed. Grafana served six panels and Prometheus accepted six corresponding queries. The independent review identified no confirmed defects in scope.
- CI `37021265817` passed all five initial jobs, including full integration and both images. The release checkpoint `1169697` and tag `v0.1.0` passed CI runs `37024332345` and `37024823542`. [Release CI](https://github.com/marcosjcn94-bit/genai-platform-lab/actions/runs/37024823542)

## AWS preparation

- The first phase used formatting, validation, and local AWS image builds without provisions. At the user's request the AWS assessment preceded portfolio presentation, and `1.md` stayed outside scope.
- Later Terraform tests exercised logging, readiness, temporary administration, PostgreSQL version, deletion protection, and snapshot requirements. Three scenarios passed after correction, and Terraform validation entered CI.
- The authenticated private preparation plan listed 26 creates and no changes/deletions, with zero desired tasks and placeholder digests. AWS CLI credentials were transferred only in memory. The plan remained a preparation artifact.
- Chose an optional administrative container in the same task. Its timeout does not remove the container definition. Redeployment without admin is required. In a local rehearsal the AWS commands and configuration connected to the existing database, reported ready, bootstrapped idempotently, and served a mock response. Logs omitted the searched values, and the API lacked the master key. The temporary containers were removed. RDS TLS and Fargate startup required the later demo.
- An independent review identified no confirmed preparation defects. The remaining gates were runtime readiness, RDS TLS, ECS Exec, and cleanup.
- Financial and inventory records remained private. [Cost and readiness evaluation](aws-evaluation-2026-10-02.md)

## Authorized AWS demo

- The user confirmed Session Manager, available credits, and a window of up to four hours. The free plan, region, quota, PostgreSQL availability, and cost margin were checked.
- Created ECR first and published the two images by real digest. Kept zero desired tasks while installing the runtime secret, then deployed one healthy Fargate task. Verified ECS Exec, RDS 16.15 with TLS 1.3, both identities, idempotent bootstrap, a three-attempt fallback, and a bounded four-attempt total failure.
- Reconciled four JSON/CSV records, including three successful IDs with attributed tokens. Redeployed without admin and verified all four records persisted. Review of 585 CloudWatch events found none of the searched canaries or secrets. AWS credentials remained in memory and the temporary Docker login configuration was removed.
- Provisioning through destroy lasted approximately 38 minutes (17:48–18:26 UTC). Scaled the service to zero, checked digests before clearing ECR, disabled deletion protection, and destroyed 25 resources while retaining the required final snapshot. The final inventory found no active demo infrastructure.
- Deleted the encrypted final snapshot after separate authorization. The 18:52 UTC check found no final snapshot, automated backup, or database. Local reports remained available. The runtime secret was in its recovery window and billing was unconfirmed. [Runtime and cleanup evidence](aws-demo-2026-10-02.md)

[Original dated execution log](https://github.com/marcosjcn94-bit/genai-platform-lab/blob/23edb00/docs/execution-2026-10-02.md)
