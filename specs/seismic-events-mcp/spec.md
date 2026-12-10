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
  stream maps onto `:EarthquakeEvent`; it never redeclares a domain class.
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

## User Scenarios & Testing

### User Story 1 - Read a feed (Priority: P1)

An operator reads one USGS summary feed document through the served tool.

**Acceptance Scenarios**:

1. **Given** the feed name `all_day`, **When** the tool runs, **Then** the reply is that feed's GeoJSON document.
2. **Given** a name outside the USGS character set, **When** the tool runs, **Then** it refuses before any request.

### User Story 2 - Ingest earthquakes (Priority: P1)

The SDK sweeps the declared source and lands each feature as an `EarthquakeEvent`.

**Acceptance Scenarios**:

1. **Given** the declared source, **When** the SDK loads it, **Then** each feature maps onto `EarthquakeEvent` with the magnitude field.

### User Story 3 - Events, never people (Priority: P2)

A reviewer checks that no declaration models a person.

**Acceptance Scenarios**:

1. **Given** the sources, locations and ontology, **When** the check runs, **Then** none names a person class.

### Edge Cases

- A feed name with a path separator, query or fragment refuses and sends no request.
- An empty feed name refuses.
- A feed name that starts with a dot refuses.

## Assumptions

- The feeds stay public documents that need no credential.
- The geospatial vocabulary stays owned by medulla and the sweep lifecycle by the SDK.
- The feed publishes the magnitude at `properties.mag`.
