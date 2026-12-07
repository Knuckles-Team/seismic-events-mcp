"""What the seismic surface declares: tool use, links, data locations and roles.

The SDK serves these as the `ontology://` contracts resource and answers "how
do I do task X" from them. Every tool is called by a step and named by a link.
The location holds the medulla geospatial-v1 class the stream maps onto
(:EarthquakeEvent, MEDULLA-GEOSPATIAL-R001); the connector's own ontology
declares only its sync-lifecycle bookkeeping (CONN-SEISMIC-EVENTS-MCP-R003).
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "read-seismic-feed",
        (
            ToolStep(
                "seismic_events_get_summary_feed",
                params=("feed",),
                result=("id", "properties", "geometry"),
                refusals=(
                    Refusal(
                        "UNKNOWN_FEED",
                        "the feed name is outside the USGS summary-feed character set",
                    ),
                ),
            ),
        ),
    ),
)
LINKS = (
    SurfaceLink(
        "read-seismic-feed",
        tools=("seismic_events_get_summary_feed",),
        prompts=("seismic-events-operator", "seismic-events-steward"),
        skills=("seismic-events-operations",),
    ),
)
LOCATIONS = (
    DataLocation(
        "seismic_usgs_summary_feed",
        ("EarthquakeEvent",),
        "SEISMIC_EVENTS_BASE_URL",
        "seismic_events_get_summary_feed",
        federation_key="id",
    ),
)
ROLES = (BusinessRole("steward", tasks=("read-seismic-feed",)),)
