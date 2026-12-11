"""The USGS seismic-feed operations. The SDK serves one MCP tool per public method.

The USGS Earthquake Hazards Program serves its live earthquake catalog as
GeoJSON summary feed documents (earthquake.usgs.gov/earthquakes/feed/v1.0/
summary/): one public document operation, parameterised by the feed name.
The feed is a public document — read-only, no authentication, no write path.
Each feed feature becomes one :EarthquakeEvent fact of the medulla
geospatial-v1 vocabulary through the declared source mapping
(:mod:`seismic_events_mcp.connector_sources`); the connector never
redeclares a domain class (CONN-SEISMIC-EVENTS-MCP-R002/R003).
"""

from __future__ import annotations

import re
from typing import Any

from scion_sdk.exceptions import RefusalError

# A USGS summary feed name: alphanumerics with dots, plus, underscore and
# hyphen (all_day, significant_month, 4.5_day). The character set is the
# path-injection guard: nothing outside it reaches the URL.
_FEED_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9.+_-]*")

SUMMARY_FEED_PATH = "/earthquakes/feed/v1.0/summary/{feed}.geojson"


class Api:
    """One method per USGS seismic-feed API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def get_summary_feed(self, feed: str) -> dict[str, Any]:
        """GET /earthquakes/feed/v1.0/summary/{feed}.geojson: read one USGS summary feed document.

        `feed` names a USGS summary feed (for example all_day, all_week,
        significant_month, 4.5_day). Read-only: the catalog is a public
        document; a name outside the USGS character set refuses.
        """
        if not _FEED_NAME.fullmatch(feed):
            raise RefusalError(
                "UNKNOWN_FEED", f"feed {feed!r} is not a USGS summary feed name"
            )
        return self._http.get(SUMMARY_FEED_PATH.format(feed=feed)).json()
