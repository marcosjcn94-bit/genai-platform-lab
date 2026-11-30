# Version 1 contracts

## HTTP

`POST /v1/chat/completions` requires a bearer credential, an allowed `model` alias, and 1–20 `messages` with a nonempty text `content` and a role of `system`, `user`, or `assistant`. The optional `max_tokens` ranges from 1 to 256 and defaults to 128. The body limit is 32768 bytes. The API rejects unknown fields, streaming, client-supplied `app_id`, provider selection, arbitrary headers, and retry settings.

The response contains `id`, `object`, `created`, the serving `model`, `choices`, and gateway `usage`. Errors contain `error.code`, a safe `error.message`, and a server-generated `error.request_id`. `GET /health/live` reports API liveness. `GET /health/ready` checks the gateway and database without generating inference. `/metrics` requires a dedicated internal credential.

## Identity and administration

The synthetic applications `app-a` and `app-b` have distinct credentials and virtual keys. The master key is confined to the gateway and administration process. Bootstrap is deterministic and idempotent. A network or authentication error stops the operation before it creates a replacement key. Reports derive application identity from the persisted key.

## Usage export

The JSON object contains `schema_version=1`, `coverage`, `extracted_at`, `start`, `end`, `events`, and `aggregates`. The source is `/spend/logs/v2`. Fetch the half-open UTC interval `[start, end)`, paginate until an empty page, and deduplicate on `request_id`. Report a source failure as unavailable.

Events contain `record_id`, `timestamp`, `application`, `model`, nullable `status`, `prompt_tokens`, `completion_tokens`, `total_tokens`, `duration_ms`, and nullable decimal-string `spend`. Preserve missing values as null. Discard content, credentials, and raw metadata. Aggregates indicate how many cost, error, token, and latency values are known. The same PySpark job consumes both the synthetic fixture and sanitized export.
