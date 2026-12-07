# seismic-events-mcp

MCP connector for the USGS seismic feeds. The SDK serves everything over MCP:
tools, prompts, skills, ontology resources and the data-source declaration
(`connector://resources`).

    pip install seismic-events-mcp
    seismic-events-mcp --transport stdio

Settings: `SEISMIC_EVENTS_BASE_URL` — the USGS Earthquake Hazards Program feed
base (e.g. `https://earthquake.usgs.gov`). The feeds are public documents: no
token is required.

Each feed feature becomes one `EarthquakeEvent` fact of the medulla
geospatial-v1 vocabulary through the declared source mapping — the connector
never redeclares a domain class, models events only (never people), and
leaves bounded sweeps, durable receipts and the retention window to the SDK
and the engine. See `specs/seismic-events-mcp/`.
