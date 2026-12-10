# CONN-SEISMIC-EVENTS-MCP — Plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).
Component: Connector
Code: ../../seismic_events_mcp/api_client.py ../../seismic_events_mcp/connector_sources.py ../../tests/

## Summary

The connector serves one read tool over the USGS summary feeds and declares one ingest source that maps each feature onto `EarthquakeEvent`. A fleet agent reaches it through arbora. The runtime owner is `scion-sdk`, whose `Connector` and `client_factory` this package reuses.

## Technical Context

- **Language/Version**: Python 3.12–3.14
- **Primary Dependencies**: `scion-sdk`
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest over a mocked client; the SDK plugin covers SDK behavior
- **Target Platform**: Linux containers built by the pipelines images
- **Project Type**: connector (MCP server)
- **Performance Goals**: one document read per call
- **Constraints**: no credential; read-only; no retention code
- **Scale/Scope**: one tool, one source, one bookkeeping ontology

## Constitution Check

- One owner per concept: pass. The connector owns calls and mappings; medulla owns the vocabulary.
- Connectors depend on the SDK only: pass.
- No ratchets: pass. No row adds a suppression.

## Project Structure

```text
seismic_events_mcp/__init__.py            existing  Connector declaration
seismic_events_mcp/api_client.py          existing  feed read and name guard
seismic_events_mcp/auth.py                existing  client from SDK components
seismic_events_mcp/connector_contracts.py existing  tool use, links, locations, roles
seismic_events_mcp/connector_sources.py   existing  declared ingest source
seismic_events_mcp/ontology/              existing  bookkeeping ontology
tests/test_api_client.py                  existing  bound tests
```

## Phase 0: Research

No unknowns. [research.md](research.md) grounds each caller, contract and cross-repo row.

## Phase 1: Design

- **Owner:** seismic-events-mcp owns every row; `scion-sdk` owns the runtime and ingest lifecycle.
- **Cohesion:** one method per feed operation; the source declaration is data.
- **Dependency direction:** the package depends on `scion-sdk` only.
- **Interface depth:** None. The tool reuses the SDK `Connector` registration; no extra abstraction layer exists.
- **Special cases:** a feed name outside the USGS character set refuses before any request.
- **State:** none.
- **Environment:** Python 3.12–3.14; the tests mock the HTTP client and open no socket.

## Phase 2: Task approach

`tasks.md` holds one task line per requirement row: the tool, the source, the ontology, then the ethics check.

## Complexity Tracking

None. No row adds a suppression, an exception or a second client.

## Build contract

The repository pre-commit hooks apply. The offline suite has no live-network dependency, and each row has a bound test that runs.

## Production caller chain

1. A fleet agent reaches the server through arbora over MCP.
2. The `Connector` in `seismic_events_mcp/__init__.py` serves `Api.get_summary_feed` as a tool.
3. The SDK source lifecycle reads `SOURCES` and calls that tool for each sweep.

## Cross-repo seams

- `MEDULLA-GEOSPATIAL-R001`: the stream maps onto `EarthquakeEvent` ([contract](contracts/geospatial-event-mapping.md)).
- `SCION-SOURCE-INGEST-R018`: the source follows the live-feed convention ([contract](contracts/geospatial-live-feed.md)).

## Architecture


`seismic_events_mcp/api_client.py` holds one method per USGS feed operation
with the feed-name character-set guard. `seismic_events_mcp/auth.py` builds
the client from SDK components (`NoAuth` — the feeds are public documents).
The SDK `Connector` and `run` entry serve one tool per method, the prompts,
skills, ontology resources and the source declaration.

## Interfaces

Entry point `scion_sdk.connector`: `seismic-events-mcp = "seismic_events_mcp:connector"`.
Settings: `SEISMIC_EVENTS_BASE_URL`. Tools: `seismic_events_get_summary_feed`.
Source: `seismic_usgs_summary_feed` → `EarthquakeEvent` (geospatial-v1).

## Reuse

Auth, TLS, delegation and retries: `scion_sdk.auth.client_factory`. Paging and
bounded extract: the SDK source lifecycle. The geospatial vocabulary and its
shapes: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001/R002). The adapter
family convention: scion-sdk SCION-SOURCE-INGEST-R018/R018.1.

## Decisions

- One read tool, not one tool per feed name: the feed name is a parameter of
  the one public document operation (never a dispatch tool).
- Bookkeeping-only ontology: the connector declares `SeismicSyncRun`, never
  a second copy of `EarthquakeEvent` (the medulla mapping contract).
- No retention code: the window fact is governed engine-side (R005).
- Public documents need no token: `NoAuth`, no secret in source or config.
