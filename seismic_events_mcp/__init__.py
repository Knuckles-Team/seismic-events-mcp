"""MCP connector for the USGS seismic feeds."""

from scion_sdk.connector import Connector

from .api_client import Api
from .auth import get_client

connector = Connector(
    api=Api,
    get_client=get_client,
    instructions=(
        "Operate the USGS seismic feeds. Read the summary feeds; the catalog "
        "is a public document — never invent an event the feed does not report."
    ),
)
