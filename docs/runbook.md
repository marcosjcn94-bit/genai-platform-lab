# Local operation and recovery

## Start and diagnose

Follow the [local setup](../README.md#reproduce-the-local-demo) to start the Compose stack and initialize the application keys. The ignored `.env` file stays local. The master key belongs to the administration process and the gateway.

The [API documentation](http://localhost:8000/docs) exposes the example routes. The mock-backed `local` alias succeeds. The primary fails on `fallback-demo`, and the reserve serves the response. The `failure-demo` and `timeout-demo` aliases exercise total failure and bounded upstream deadlines.

```powershell
docker compose ps
docker compose logs --tail 40 api gateway
Invoke-RestMethod http://localhost:8000/health/live
Invoke-RestMethod http://localhost:8000/health/ready
```

Remove credentials and personal data before sharing logs. If Docker is unavailable, start the Linux engine in Docker Desktop. Preserve the PostgreSQL volume.

## Usage report

Run `uv run python -m scripts.report --start 2026-10-01T00:00:00Z --end 2026-10-02T00:00:00Z`, substituting the UTC bounds for your run. The end is exclusive. The JSON and CSV under `artifacts/` can be regenerated and are ignored by Git. LiteLLM persists spend asynchronously, so rerun the report after the interval closes. The report preserves missing values as null. Zero provider spend is the lab policy.

## Observability, Ollama, and batch

Follow the [observability setup](../README.md#reproduce-the-local-demo) for Grafana, Prometheus, and Jaeger. The dashboard shows volume, errors, p95 latency, tokens, fallback, and gateway calls. Gateway and API metric labels are allowlisted. Spans include normalized model aliases, status, and tokens. The log filter drops payloads and URLs.

For the optional `ollama` and `ollama-reserve` routes, serve `qwen3:4b` and `llama3.2:3b` at `host.docker.internal:11434`. Run `uv run python -m scripts.bench_ollama` for sequential primary calls. For deterministic mock load, run `uv run python -m scripts.load_test --duration 60 --concurrency 4`. The load script writes aggregates to `artifacts/load.json`.

Run the PySpark batch with `docker compose -f docker-compose.yml -f compose.batch.yml --profile batch run --rm batch`. Append `/workspace/data/jobs/test_batch.py` to run the fixture check. The job writes Parquet to `artifacts/daily`. See the [Databricks procedure](databricks.md) for the remote notebook.

## Stop and roll back

```powershell
docker compose -f docker-compose.yml -f compose.observability.yml --profile observability down
```

This command preserves PostgreSQL. The `down -v` variant removes its volume. Before a migration or data recreation, take a local `pg_dump` backup. Database schema rollback requires a separate procedure.

Tag the healthy API image before building a candidate:

```powershell
docker tag genai-platform-lab-api:latest genai-platform-lab-api:known-good
docker compose build api
docker compose -f docker-compose.yml -f compose.observability.yml --profile observability up -d --no-deps --no-build --wait api
```

To roll back, create a local ignored override:

```powershell
@'
services:
  api:
    image: genai-platform-lab-api:known-good
'@ | Set-Content -Encoding utf8 artifacts/rollback.compose.yml
docker compose -f docker-compose.yml -f compose.observability.yml -f artifacts/rollback.compose.yml --profile observability up -d --no-deps --no-build --wait api
Invoke-RestMethod http://localhost:8000/health/live
Invoke-RestMethod http://localhost:8000/health/ready
```

Check an authenticated chat call and compare the report for the same closed UTC interval. To return to the current image, run `up` again without the override. The October 2, 2026 exercise switched between two images, checked health and chat, and retained 804 records. It covered local API image rollback.
