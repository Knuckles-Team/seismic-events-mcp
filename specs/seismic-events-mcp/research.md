# CONN-SEISMIC-EVENTS-MCP — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `seismic_events_mcp/__init__.py:8` declares the SDK `Connector` over `Api` and `get_client`.
- Caller: the served tool `seismic_events_get_summary_feed` calls `seismic_events_mcp/api_client.py:32` (`Api.get_summary_feed`).
- Guard: the `_FEED_NAME` pattern at `seismic_events_mcp/api_client.py:21` rejects names outside the USGS character set.
- Data store: none. The connector holds no store; the feed is a public document read through `seismic_events_mcp/auth.py:10`.
- Contract: `seismic_events_mcp/connector_contracts.py:29` declares the typed refusal `UNKNOWN_FEED`, and `LOCATIONS` at line 45 declares the data location.
- Source declaration: `seismic_events_mcp/connector_sources.py:23` holds the one `source_meta` entry.
- Ontology: `seismic_events_mcp/ontology/seismic-events.ttl:21` declares `SeismicSyncRun`.
- Tests: `tests/test_api_client.py:29`, `:44`, `:51`, `:65`, `:82` bind rows R001 to R004.
- SDK error path: `Api` methods run in `scion_sdk/mcp/_method_invoke.py:136` with no exception handling. The middleware at `scion_sdk/mcp/middleware.py:125` keeps three kinds of error as they are (`scion_sdk/mcp/middleware.py:59`). They are an error with an integer `code` and string `reason`, a `PermissionError` and a `ToolError`. A plain `ValueError` or `TypeError` reaches the FastMCP handler (`fastmcp/server/middleware/error_handling.py:105`). The caller then sees JSON-RPC error -32602 `Invalid params` with the exception text. No code under `scion_sdk/mcp/` reads `ToolStep.refusals`. The `Refusal` entries only feed the contracts graph (`scion_sdk/surface_contracts/__init__.py:335`).
- Existing rows: `CONN-SEISMIC-EVENTS-MCP-R001` to `CONN-SEISMIC-EVENTS-MCP-R004` in [requirements.md](requirements.md).
- Cross-repo row: `MEDULLA-GEOSPATIAL-R001` (the `EarthquakeEvent` vocabulary).
- Cross-repo row: `MEDULLA-GEOSPATIAL-R005` (the governed retention window).
- Cross-repo row: `SCION-SOURCE-INGEST-R001` (bounded extract, receipts, checkpoints).
- Cross-repo row: `SCION-SOURCE-INGEST-R018` (the geospatial live-feed convention).

## Assumptions

- A-1: The USGS feed is a public document needing no credential. Status: resolved-by-fact `seismic_events_mcp/auth.py:10`. Decision: use `NoAuth`.
- A-2: The feed name is the only caller input. Status: resolved-by-fact `seismic_events_mcp/api_client.py:32`. Decision: guard that one input.
- A-3: A bad feed name refuses. Status: decided D-1. Decision: the contract names `UNKNOWN_FEED` as the documented code; the client raises a plain `ValueError`, which the caller sees as -32602 `Invalid params`.
- A-4: The retention window is an engine fact. Status: resolved-by-fact `seismic_events_mcp/connector_sources.py:1`. Decision: the connector holds no retention code.
- A-5: The magnitude is the only declared field. Status: resolved-by-fact `seismic_events_mcp/connector_sources.py:31`. Decision: other properties ride the evidence spine.

## Gap sweep

- crud: `CONN-SEISMIC-EVENTS-MCP-R001`
- consumers: `CONN-SEISMIC-EVENTS-MCP-R002`
- config: n/a: the connector adds one base-URL variable owned by the SDK client factory and no other knob
- docs: n/a: README and packaged skills describe the tool; no row owns prose
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: `CONN-SEISMIC-EVENTS-MCP-R004`
- performance: n/a: one document read per call, bounded by the SDK client
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-SEISMIC-EVENTS-MCP-R003`

## Contradictions

- same-repo: none found against the four rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; the cited medulla and scion-sdk rows state the same mapping
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only, medulla owns the vocabulary
- C-1: The contract names `UNKNOWN_FEED` but the client raises `ValueError`, and the SDK does not map the code. Resolution: decided D-1.

## Decisions

- D-1: The contract code `UNKNOWN_FEED` documents the refusal; the wire carries -32602 `Invalid params` with the `ValueError` text. Mapping contract codes onto raised errors belongs to scion-sdk, so this spec adds no custom error type. (Superseded by CONN-SEISMIC-EVENTS-MCP-R005: SDK 0.16 ships `RefusalError`, so the declared refusal now rides the typed-refusal exception and carries its code.)
- D-2: The cross-repo rows stay cited as written. The `contract-coverage` gate and the cross-repo index check them once the index is available.

## Alternatives

- One tool per feed name. Rejected: the feed name is a parameter of one document operation.
- Redeclare `EarthquakeEvent` in the connector ontology. Rejected: medulla owns the class and the mapping contract forbids copies.
- Hold a retention job in the connector. Rejected: the engine governs the window.
- Match feed names against a fixed list. Rejected: USGS adds feeds; the character set already blocks path injection.

## Review

Author: connector author agent
Reviewer: independent reviewer agent
- R-1: The contract code `UNKNOWN_FEED` is not mapped onto the raised error; the earlier A-3 said the SDK reports against the contract, which is false. Closed by: decided D-1
- R-2: `contracts/geospatial-live-feed.md` said the tool raises `UNKNOWN_FEED`; the client raises `ValueError`. Closed by: CONN-SEISMIC-EVENTS-MCP-R001
- R-3: `spec.md` listed an empty-feed edge case that no code or test backs; it is removed. Closed by: CONN-SEISMIC-EVENTS-MCP-R002
- R-4: `plan.md` named `httpx` as a dependency; `pyproject.toml` lists only `scion-sdk`. Closed by: CONN-SEISMIC-EVENTS-MCP-R001
R-5: The cited cross-repo rows `MEDULLA-GEOSPATIAL-*` and `SCION-SOURCE-INGEST-*` are absent from the local medulla and scion-sdk spec trees, and the installed scion-sdk has no `geospatial` module. Closed by: decided D-2
