# CONN-SEISMIC-EVENTS-MCP — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-SEISMIC-EVENTS-MCP-R001` | `tests/test_api_client.py::test_summary_feed_reads_its_document` |
| T-002 | `CONN-SEISMIC-EVENTS-MCP-R001` | `tests/test_api_client.py::test_a_feed_name_outside_the_usgs_character_set_refuses` |
| T-003 | `CONN-SEISMIC-EVENTS-MCP-R002` | `tests/test_api_client.py::test_the_declared_source_maps_onto_the_geospatial_event_class` |
| T-004 | `CONN-SEISMIC-EVENTS-MCP-R003` | `tests/test_api_client.py::test_the_ontology_declares_only_sync_bookkeeping` |
| T-005 | `CONN-SEISMIC-EVENTS-MCP-R004` | `tests/test_api_client.py::test_the_connector_never_tracks_a_person` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.
