# CONN-SEISMIC-EVENTS-MCP — Seismic Events connector

Owner: seismic-events-mcp.

## Outcome

The seismic connector serves the USGS Earthquake Hazards Program feed surface
over MCP: one read tool per public feed operation, and one declared ingest
source that maps each feed feature onto the medulla geospatial-v1
`:EarthquakeEvent` class — so live earthquakes enter the world model through
one vocabulary, with the source's licence and provenance on the evidence
spine, and with no person as a subject anywhere in the catalog.

## Caller chain

A caller reads the feed through the served tool
`seismic_events_get_summary_feed` (`seismic_events_mcp/api_client.py`); the
SDK serves one tool per `Api` method and the declared source
(`seismic_events_mcp/connector_sources.py`) through `connector://resources`.
Ingestion rides the SDK source lifecycle (SCION-SOURCE-INGEST-R001: bounded
extract, durable receipts, checkpoint advance); the retention window for this
high-cadence feed is a governed engine fact (MEDULLA-GEOSPATIAL-R005) — the
connector holds no retention code of its own.

## Cross-repo seams

- Binds the medulla contract `specs/geospatial-world-model/contracts/connector-geospatial-mapping.md`
  (MEDULLA-GEOSPATIAL-R001 vocabulary, MEDULLA-GEOSPATIAL-R002 shapes): the
  stream maps onto `:EarthquakeEvent`; it never re-declares a domain class.
- Binds the scion-sdk contract `specs/scion-source-ingest/contracts/geospatial-live-feed.md`
  (SCION-SOURCE-INGEST-R018): the source declaration and the `ontology_class`
  hint follow the geospatial live-feed family convention.

## Scope

In scope: the feed operations, the source mapping, the prompts, skills and
ontology bookkeeping of the seismic surface.
Out of scope: server start, tests of SDK behavior, version files, container
rendering and gates (the SDK and pipelines own them); the geospatial
vocabulary itself (medulla); retention enforcement (the engine).

## Why a new spec

No spec in this repository owns the seismic operations, and no connector spec
owns the USGS feed surface. The geospatial vocabulary this connector maps
onto is owned by medulla (MEDULLA-GEOSPATIAL); the adapter family convention
is owned by scion-sdk (SCION-SOURCE-INGEST-R018). This spec owns this
connector's behavior against those contracts.