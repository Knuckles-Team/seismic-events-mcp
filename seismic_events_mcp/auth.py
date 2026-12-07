"""The one place the seismic client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import Api

# The USGS seismic feeds are public documents: no outbound authentication.
# Auth scheme, TLS profile, delegation, retries and credential rotation are
# SDK components.
_http = client_factory(
    url_env="SEISMIC_EVENTS_BASE_URL",
    auth=NoAuth(),
    tls="seismic-events",
    delegation=False,
)


def get_client() -> Api:
    """Return the seismic client over the SDK-governed HTTP client."""
    return Api(_http())
