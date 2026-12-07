# CONN-SEISMIC-EVENTS-MCP — Plan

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
