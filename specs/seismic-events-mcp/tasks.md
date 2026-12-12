# CONN-SEISMIC-EVENTS-MCP — Tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. One task per requirement row.

- [x] T001 [US1] CONN-SEISMIC-EVENTS-MCP-R001 One tool per feed operation, with the feed-name character-set guard.
- [x] T002 [US2] CONN-SEISMIC-EVENTS-MCP-R002 The declared source maps onto the geospatial EarthquakeEvent class.
- [x] T003 [US2] CONN-SEISMIC-EVENTS-MCP-R003 The ontology declares lifecycle bookkeeping only.
- [x] T004 [US3] CONN-SEISMIC-EVENTS-MCP-R004 The ethics boundary: events, never people.
- [x] T005 [US1] CONN-SEISMIC-EVENTS-MCP-R005 Serve the scion-sdk 0.16 line: move the pin, relock, and bind the test.
- [ ] T006 [US1] CONN-SEISMIC-EVENTS-MCP-R006 Execute the consolidation merge when the consolidation lane runs it: move the tools and classes to stratigraph-connector, RETIRE every row of this connector with pointers to the stratigraph-connector rows, re-point consumers in the same change, and add `tests/test_merge_retirement.py::test_connector_is_retired_with_pointers` (planned).
