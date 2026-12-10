# CONN-SEISMIC-EVENTS-MCP quickstart

Run the served proof from a fresh checkout after `uv sync --locked --extra test`:

- `uv run pytest tests/test_api_client.py::test_summary_feed_reads_its_document -q`
- `uv run pytest tests/test_api_client.py -q`

The served scenario reads one feed document through `Api.get_summary_feed`. The ingest scenario loads the declared source and checks its mapping onto `EarthquakeEvent`.
