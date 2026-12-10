# seismic-events-mcp

![PyPI - Version](https://img.shields.io/pypi/v/seismic-events-mcp)
![PyPI - License](https://img.shields.io/pypi/l/seismic-events-mcp)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/seismic-events-mcp)

> MCP connector for the USGS seismic feeds.

## Overview

The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

Each feed feature becomes one `EarthquakeEvent` fact of the medulla
geospatial-v1 vocabulary through the declared source mapping — the connector
never redeclares a domain class, models events only (never people), and
leaves bounded sweeps, durable receipts and the retention window to the SDK
and the engine. See `specs/seismic-events-mcp/`.

## Tools

The SDK serves one tool per `Api` method of `seismic_events_mcp/api_client.py`, named `<prefix>_<method>`. Every tool is read-only.

| Tool | What it does |
|---|---|
| `seismic_events_get_summary_feed` | GET /earthquakes/feed/v1.0/summary/{feed}.geojson: read one USGS summary feed document. |

## Data sources

Declared in `seismic_events_mcp/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `seismic_usgs_summary_feed` | `seismic_events_get_summary_feed` | `EarthquakeEvent` |

## Installation

```bash
pip install seismic-events-mcp
seismic-events-mcp --transport stdio
```

For HTTP, `seismic-events-mcp --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind |
|---|---|
| `SEISMIC_EVENTS_BASE_URL` | Endpoint |

`SEISMIC_EVENTS_BASE_URL` — the USGS Earthquake Hazards Program feed
base (e.g. `https://earthquake.usgs.gov`). The feeds are public documents: no
token is required.

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/seismic-events-mcp/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written.

## Development

```bash
uv sync --all-extras
uv run pytest
pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
