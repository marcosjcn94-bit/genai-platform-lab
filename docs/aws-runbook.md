# AWS demonstration runbook

On October 2, 2026, the authorized demonstration ended with 25 Terraform resources removed. The user separately authorized deletion of the final snapshot. The runtime secret entered a seven-day recovery window. The steps below describe a new execution with its own authorization. [Runtime and cleanup evidence](aws-demo-2026-10-02.md) · [Pre-deployment evaluation](aws-evaluation-2026-10-02.md)

The project uses `us-east-2`, one mock-backed Fargate task, internal ECS Exec access, and a private single-AZ RDS instance. Its subnet group spans two availability zones. The task role has only the required SSM Messages channels. The execution role covers ECR, logs, and the specified secret. SSM channel and ECR authorization permissions require service-level wildcards. ECS Exec requires a writable filesystem, Session Manager, and operator permissions. CloudTrail records the administrative call. Session contents are outside this log configuration. The deployment has no NAT gateway or load balancer.

## Financial and execution authorization

Before apply, resource creation, paid-plan activation, image publication, or populating runtime secrets, confirm the concrete execution scope, plan, remaining credits and their validity, spending limit, region, permitted services, and cost estimate. Specific authorization covers deletion of a retained snapshot. Local tests and documentation can be prepared independently.

Find the region in AWS Settings > View all projects > Overview > Additional Info > Region. Check the free or paid plan and balance under Billing. Estimate Fargate at one vCPU and 3 GB, RDS db.t4g.micro with 20 GB gp3 and backups, hourly public IPv4, ECR storage, both runtime and RDS Secrets Manager entries, CloudWatch ingestion and storage, outbound traffic, and retained snapshots. Verify the intended duration and current prices.

The old private preparation plan listed 26 creates, zero changes and deletions, zero desired tasks, and placeholder digests. Regenerate and review a concrete plan after authorization. Service permissions are verified during the authorized execution.

## Local preparation

```powershell
.tools/terraform/terraform.exe -chdir=infra/terraform fmt -check -recursive
.tools/terraform/terraform.exe -chdir=infra/terraform validate
.tools/terraform/terraform.exe -chdir=infra/terraform test -no-color
& "$env:ProgramFiles/Amazon/SessionManagerPlugin/bin/session-manager-plugin.exe" --version
```

Terraform tests use a mocked provider, including test blocks with `command=apply`. The Session Manager plugin requires an administrator installation. In the recorded environment AWS provider 6.14.1 did not directly recognize the `aws login` session. Use temporary credentials in memory or a separate `credential_process` profile. Keep plans, state, tfvars, account identifiers, and private logs out of Git, and avoid writing or printing exported credentials. [Session Manager installation](https://docs.aws.amazon.com/systems-manager/latest/userguide/install-plugin-windows.html) · [AWS CLI sign-in](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html)

## Authorized deployment sequence

1. Resolve outstanding checks and review the plan, expected costs, and destruction time. Keep `desired_count=0` initially. RDS and storage may accrue costs after creation.
2. Create the authorized resources. Build the application with the root Dockerfile and the gateway with `docker build -f litellm/Dockerfile.aws -t <tag> .`. Publish both to ECR and record their digests. The AWS gateway image includes mock network configuration and sanitized instrumentation.
3. Outside Terraform, populate the runtime JSON secret with `DATABASE_URL` with TLS required, `LITELLM_MASTER_KEY`, `APP_A_TOKEN`, `APP_B_TOKEN`, `APP_A_GATEWAY_KEY`, `APP_B_GATEWAY_KEY`, and `METRICS_TOKEN`. RDS manages its own password. Keep credentials out of Git, terminals, and logs.
4. Set the real digests, `desired_count=1`, and `enable_admin=true`. Review the plan, apply within the authorization, and wait for database-backed gateway and API readiness. The database version is PostgreSQL 16.15. Confirm regional availability on the day of deployment.
5. Run the temporary internal bootstrap. The admin process expires after one hour, and the task definition still references the secret until a redeployment with `enable_admin=false`. Wait for the old task to stop and verify the admin container is gone. The API never receives the master key.
6. Verify health and two synthetic calls via ECS Exec. Enable admin for a temporary export and redeploy to disable it afterward. Keep secrets out of command arguments and session content. Example for an authorized run:

   ```powershell
   $taskArn = aws ecs list-tasks --profile marcosjcn94 --region us-east-2 --cluster genai-platform-lab --service-name genai-platform-lab --query 'taskArns[0]' --output text
   aws ecs execute-command --profile marcosjcn94 --region us-east-2 --cluster genai-platform-lab --task $taskArn --container admin --interactive --command 'python -m scripts.bootstrap'
   aws ecs execute-command --profile marcosjcn94 --region us-east-2 --cluster genai-platform-lab --task $taskArn --container admin --interactive --command 'python -m scripts.report --start 2026-10-02T00:00:00Z --end 2026-10-03T00:00:00Z --output /tmp/usage'
   ```

   Use the run's UTC interval and allow for asynchronous spend persistence. Retrieve JSON and CSV from `/tmp` before stopping the task and store them in ignored local artifacts. The gateway retains the master key for its own service operation.
7. Monitor costs and export sanitized evidence before teardown. Take an approved backup and set `deletion_protection=false` before authorized destruction. Keep the mandatory final snapshot and use a unique 6–20 lowercase alphanumeric `run_id` throughout. Verify ECR digests before clearing the repositories. Destroy approved resources and check for retained snapshots, secrets in recovery, logs, images, and interfaces. A retained snapshot accrues storage charges and requires separate deletion authorization.

The lab demonstrates one database and one task. Production capacity and high availability are outside the design.
