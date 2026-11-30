# AWS evaluation on October 2, 2026

The pre-deployment review found that the design suited a temporary internal mock demonstration. It took place before authorization or provisioning. The later execution is documented separately. [AWS demonstration and cleanup](aws-demo-2026-10-02.md)

## Technical scope

- The design declares regional resources in `us-east-2`. The private local preflight holds financial status, account identity, quotas, and inventory.
- ECS, ECR, RDS, VPC, CloudWatch, and Secrets Manager appear in the AWS service catalog for the free experience. Usage charges and resource creation permissions depend on the execution context. [Supported services](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html)
- Terraform formatting and validation passed. Both local images were Linux/amd64. This review preceded authenticated planning, apply, image publication, and creation of secrets.

## Public prices and estimates

The following Ohio on-demand prices were recorded on October 2, 2026. The versioned estimate records September–October catalog dates, SKUs, formulas, and sources. The price API endpoint in `us-east-1` is used for data retrieval. [Price and calculation record](aws-costs-2026-10-02.json)

| Component | Price used |
| --- | ---: |
| Fargate Linux/x86 vCPU | USD 0.04048/vCPU-hour |
| Fargate memory | USD 0.004445/GiB-hour |
| RDS PostgreSQL db.t4g.micro single AZ | USD 0.016/hour |
| RDS gp3 | USD 0.115/GB-month |
| Task public IPv4 | USD 0.005/hour |
| Private ECR | USD 0.10/GB-month |
| Secrets Manager | USD 0.40/secret-month + USD 0.000005/call |
| Standard log ingestion and storage | USD 0.50/GB + USD 0.03/GB-month |
| Billable PostgreSQL snapshot | USD 0.095/GB-month |
| Extra T4g CPU | USD 0.075/vCPU-hour |

The model uses one task (one vCPU and 3 GiB), one RDS instance with 20 GB, two secrets, and 2 GB of ECR storage. Each run reserves 0.1 GB of logs, 1,000 secret reads, 1 GB of inter-AZ transfer at USD 0.02 combined, 1 GB of internet egress at USD 0.09, and one additional vCPU-hour. It includes 72 hours of residual snapshot (20 GB), ECR (2 GB), and logs (0.1 GB). ECR bills compressed storage, so 2 GB is an assumption. The reserves are planning quantities.

| Active duration | Estimate with reserves |
| --- | ---: |
| 2 hours | USD 0.61 |
| 4 hours | USD 0.76 |
| 24 hours | USD 2.35 |
| 730 hours | USD 58.36 |

Decimal arithmetic used `0.04048 + 3 × 0.004445 + 0.016 + 0.005` for the hourly base and `20 × 0.115 + 2 × 0.10 + 2 × 0.40` for monthly recurring costs, prorated over a 730-hour month. The JSON lists additional reserves. The monthly case assumes the same small synthetic workload. Credits, allowances, taxes, and currency conversion are excluded. Creation and deletion delays, retries, or retained resources can raise the amount. AWS states that Secrets Manager skips charges during the recovery window after deletion is scheduled.

[Regional ECS](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonECS/current/us-east-2/index.json) · [RDS](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonRDS/current/us-east-2/index.json) · [ECR](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonECR/current/us-east-2/index.json) · [Secrets Manager](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSSecretsManager/current/us-east-2/index.json) · [CloudWatch](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/us-east-2/index.json) · [IPv4](https://aws.amazon.com/vpc/pricing/) · [Inter-AZ transfer](https://aws.amazon.com/blogs/architecture/exploring-data-transfer-costs-for-aws-managed-databases/) · [Internet transfer](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/us-east-2/index.json) · [Secret deletion](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_delete-secret.html)

## Initial findings and preparation

1. **Logs.** The ECS command in `main.tf` omitted the image's `--log_config /config/logging.json` argument. Preserve sanitized logging and verify canaries before CloudWatch. [ECS command precedence](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/create-task-definition.html)
2. **Administration.** Add a temporary bootstrap/export process with its master key isolated from the application, arguments, logs, and state.
3. **Database.** Pin an available PostgreSQL 16 release and validate migrations and TLS. The initial version left `engine_version` unset.
4. **ECS Exec.** Session Manager was missing from the inspected paths. Verify installation and execution permissions. [ECS Exec requirements](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-exec.html)
5. **Health.** Verify API readiness and database-backed availability. The initial gateway liveness check alone covered only process health.
6. **Cleanup.** Resolve RDS deletion protection, mandatory final snapshot, unique snapshot naming, and ECR `force_delete=false` in an explicit sequence. Setting desired tasks to zero leaves database and storage costs possible.

Later preparation addressed logging, administration, PostgreSQL version, readiness, and cleanup. Three mocked Terraform tests passed and were added to CI. The optional admin container shares the task, starts disabled, and is removed by redeployment after use. Its one-hour process deadline applies only to the process. PostgreSQL was pinned to 16.15 and the final snapshot received a required unique `run_id`.

The private authenticated preparation plan proposed 26 creates, zero changes or deletions, zero desired tasks, and placeholder digests. It was retained for review. The official Session Manager installer signature was verified before confirming installation separately. Preparing the local AWS images demonstrated database and API readiness, idempotent bootstrap, a mock call, no searched canary or credential values in logs, and no master key in the API. The temporary containers were removed. RDS TLS, CloudWatch, operator permissions, and Fargate startup required the later authorized demo.

## Proposed execution

The review proposed up to four hours of synthetic use and a USD 2 credit reserve. The estimate depends on duration and updated financial checks. Before authorization, verify the service region, remaining valid credits, and spending limit. Review the sanitized plan together with create, verification, backup, and cleanup steps.

Keep the service at zero tasks while preparing images and secrets. Start one internal mock task and verify health, both identities, usage attribution, and fallback. Export sanitized evidence and tear down the service, RDS, and network while checking retained resources. The cloud scope uses ECS Exec, one task, and one database. Public API, ALB, NAT, Ollama, and the Grafana/Jaeger stack stay in the local demonstration scope. [AWS runbook](aws-runbook.md)
