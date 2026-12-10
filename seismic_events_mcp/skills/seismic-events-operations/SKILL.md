---
name: seismic-events-operations
skill_type: skill
domain: connector
description: >-
  Read the USGS seismic summary feeds through the connector's MCP tools. Use
  when answering questions about live earthquakes, magnitudes, places or feed
  recency.
---

# Seismic Events operations

1. Read the feed with `seismic_events_get_summary_feed`, naming the feed
   (for example `all_day`, `significant_month`, `4.5_day`).
2. Report events with their ids, magnitudes, places and the feed's time
   basis. Never invent an event the feed does not report.
3. The catalog models events, never people: no answer names a natural person
   as a subject of the data.
