"""Declared data sources: typed data the SDK reads with `load_declaration`.

The seismic stream maps onto the medulla geospatial-v1 vocabulary: one feed
feature becomes one :EarthquakeEvent (MEDULLA-GEOSPATIAL-R001) through the
`ontology_class` hint, never by redeclaring the class here. The declared
fields carry the datatype properties (eventMagnitude from the feed's
magnitude literal); the epicenter's :occurredAt :Place and the origin time
materialize at certification time from the feature's geometry and time, per
the mapping contract's rule 4 — an edge, never a field. Bounded sweeps
and durable receipts are the SDK source lifecycle (SCION-SOURCE-INGEST-R001);
the retention window for this high-cadence feed is a governed engine fact
(MEDULLA-GEOSPATIAL-R005) — the connector holds no retention code of its own.
See CONN-SEISMIC-EVENTS-MCP-R002 and the binding contracts: medulla
specs/geospatial-world-model/contracts/connector-geospatial-mapping.md and
scion-sdk specs/scion-source-ingest/contracts/geospatial-live-feed.md.
"""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="seismic_events_get_summary_feed",
        source_id="seismic_usgs_summary_feed",
        record_type="EarthquakeEvent",
        records_path="features",
        id_field="id",
        title_field="properties.place",
        ontology_class="EarthquakeEvent",
        fields={"eventMagnitude": "properties.mag"},
    ),
)
