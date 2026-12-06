"""Declared data sources: typed data the SDK reads with `load_declaration`.

The seismic stream maps onto the medulla geospatial-v1 vocabulary: one feed
feature becomes one :EarthquakeEvent (MEDULLA-GEOSPATIAL-R001) through the
`ontology_class` hint, never by re-declaring the class here. Bounded sweeps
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
        id_field="id",
        ontology_class="EarthquakeEvent",
        fields={"place": "place", "mag": "mag", "time": "time"},
    ),
)