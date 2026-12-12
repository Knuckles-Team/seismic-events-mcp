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

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-SEISMIC-EVENTS-MCP-R001` | `CONN-SEISMIC-EVENTS-MCP-R001` (a name outside the character set refuses) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one read returns one document | n/a: the read is idempotent | n/a: the SDK client owns the timeout | n/a: the feed is a public document read with no credential | n/a: the tool holds no stored data |
| `CONN-SEISMIC-EVENTS-MCP-R002` | `CONN-SEISMIC-EVENTS-MCP-R001` (the source tool refuses a bad feed name) | `CONN-SEISMIC-EVENTS-MCP-R001` (the source reads through the feed tool) | n/a: the SDK source lifecycle owns sweeps | n/a: the SDK source lifecycle owns receipts and checkpoints | n/a: the SDK source lifecycle owns replay | n/a: the SDK source lifecycle bounds each sweep | n/a: the source reads a public feed | n/a: the declaration is static data and the engine owns retention |
| `CONN-SEISMIC-EVENTS-MCP-R003` | n/a: the ontology file takes no input | `CONN-SEISMIC-EVENTS-MCP-R002` (the domain class comes from the source hint) | n/a: the ontology file is static | n/a: the ontology file loads whole | n/a: the ontology file is static | n/a: no I/O beyond a file read | n/a: the ontology holds no credential or data | `CONN-SEISMIC-EVENTS-MCP-R003` (a domain class in this file fails the test) |
| `CONN-SEISMIC-EVENTS-MCP-R004` | `CONN-SEISMIC-EVENTS-MCP-R004` (a person class in a declaration fails the test) | n/a: the check reads local declarations | n/a: the check is static | n/a: the check reads local declarations | n/a: the check is a pure read | n/a: no I/O beyond file reads | `CONN-SEISMIC-EVENTS-MCP-R004` (no person subject exists to authorize) | `CONN-SEISMIC-EVENTS-MCP-R002` (a changed mapping reruns the same check) |
| `CONN-SEISMIC-EVENTS-MCP-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-SEISMIC-EVENTS-MCP-R005` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-SEISMIC-EVENTS-MCP-R006` | n/a: the merge change validates the stratigraph-connector build before any surface moves | n/a: the merge input is the consolidation decision and this connector's committed surface; a missing source refuses the merge before any surface changes | n/a: the merge is a single build-time cutover; no runtime state | `CONN-SEISMIC-EVENTS-MCP-R006` (a partially moved surface is never served; the cutover is all-or-nothing and the suite must stay green) | `CONN-SEISMIC-EVENTS-MCP-R006` (the cutover is deterministic: same inputs, same moved surface) | n/a: no runtime limit; the merge budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth moves with the tools | `CONN-SEISMIC-EVENTS-MCP-R006` (a superseding consolidation decision re-points the merge and re-proves the row) |

## Row test entries

- `CONN-SEISMIC-EVENTS-MCP-R005`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-SEISMIC-EVENTS-MCP-R006`: `tests/test_merge_retirement.py::test_connector_is_retired_with_pointers` (planned; the merge change adds the test): after the merge change, every row of this connector is RETIRED with a pointer to a stratigraph-connector row, and no consumer references the retired surface.
