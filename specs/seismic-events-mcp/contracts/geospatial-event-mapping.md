# Seam: earthquake event mapping

Provider: medulla MEDULLA-GEOSPATIAL-R001
Consumer: seismic-events-mcp CONN-SEISMIC-EVENTS-MCP-R002

## Wire shape

The declared source `seismic_usgs_summary_feed` sets `ontology_class` to `EarthquakeEvent`, `records_path` to `features` and `id_field` to `id`. The field `eventMagnitude` reads `properties.mag`. The connector never redeclares the class.

## Refusal codes

The connector adds no refusal code. The engine refuses a mapping onto an unknown class.

## Authoritative types

The geospatial-v1 `EarthquakeEvent` class in medulla. The `source_meta` helper in `scion_sdk.ingest.live_declaration`.

## Test vectors

`tests/test_api_client.py::test_the_declared_source_maps_onto_the_geospatial_event_class`.
