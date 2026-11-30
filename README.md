# GenAI Platform Lab

A reproducible lab for application identity, model routing, usage attribution, and observability. FastAPI authenticates two example applications, and LiteLLM uses distinct virtual keys to attribute usage to each application. PostgreSQL stores LiteLLM usage records. A deterministic mock supports the default demo, with optional local Ollama routes.

The recorded run processed **775 mock requests in 60 seconds** at concurrency four, with **zero errors and 422 ms p95 latency**. The usage export and PySpark aggregation reconciled **804 records across seven groups**. Read the [report](REPORT.md) for the test conditions and limits.

## Reproduce the local demo

Use Windows PowerShell, Docker Desktop with Linux containers, and `uv`. Run from the repository root.

```powershell
$env:UV_PYTHON_INSTALL_DIR = "$PWD/.tools/python"
$env:UV_CACHE_DIR = "$PWD/.cache/uv"
uv python install 3.12
uv sync --frozen
uv run python -m scripts.init_env
docker compose up -d --build --wait --wait-timeout 300 db mock gateway api
docker compose --profile admin run --rm admin
```

The initializer creates local credentials in `.env` on the first run. Open [Swagger UI](http://localhost:8000/docs) to inspect the API. The local endpoints bind to loopback. The `local` alias returns a mock response with 12 tokens. The `fallback-demo` route fails over to `reserve`, while `failure-demo` and `timeout-demo` exercise error and deadline behavior.

To enable metrics, dashboards, and traces:

```powershell
uv run python -m scripts.prepare_observability
docker compose -f docker-compose.yml -f compose.observability.yml --profile observability up -d --build --wait --wait-timeout 300
```

Open [Grafana](http://localhost:3000), [Prometheus](http://localhost:9090), or [Jaeger](http://localhost:16686). Grafana credentials are in the local `.env` file. See the [local runbook](docs/runbook.md) for usage reports, health checks, shutdown, and rollback.

## Validate

```powershell
uv run ruff check app mock_provider scripts tests observability
uv run ruff format --check app mock_provider scripts tests observability
uv run pytest -q
uv run pytest -m integration -q
```

Integration tests require the running Compose stack with observability and the two initialized application keys. The [report](REPORT.md) links the observed results and [GitHub Actions](https://github.com/marcosjcn94-bit/genai-platform-lab/actions) shows subsequent runs.

## Explore the outputs

| Output | Where to start |
| --- | --- |
| Application identity, routing, and usage export | [API and data contracts](docs/contracts.md) |
| Grafana, Prometheus, Jaeger, and recovery | [Local runbook](docs/runbook.md) |
| Local PySpark and Databricks Free Edition | [Notebook workflow](docs/databricks.md) |
| Temporary AWS demonstration and cleanup | [AWS execution record](docs/aws-demo-2026-10-02.md) |
| Architectural decisions | [Decision log](ADR.md) |

## License

The [MIT License](LICENSE) covers original source code and project documentation. Datasets, images, PDFs, model weights, and third-party materials retain their applicable terms. Excluded files include `data/fixtures/usage-v1.json` and `docs/aws-costs-2026-10-02.json`.
