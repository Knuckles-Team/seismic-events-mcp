"""Tests of the seismic client logic and its declarations. SDK behavior is tested by the SDK plugin."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.exceptions import RefusalError

from seismic_events_mcp.api_client import Api
from seismic_events_mcp.connector_contracts import LOCATIONS
from seismic_events_mcp.connector_sources import SOURCES

PKG = Path(__file__).resolve().parents[1] / "seismic_events_mcp"


def _source_entries(sources: tuple[dict[str, Any], ...]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for declaration in sources:
        for value in declaration.values():
            if isinstance(value, list):
                entries.extend(entry for entry in value if isinstance(entry, dict))
    return entries


# spec: CONN-SEISMIC-EVENTS-MCP-R001
@pytest.mark.spec("CONN-SEISMIC-EVENTS-MCP-R001")
def test_summary_feed_reads_its_document() -> None:
    http = MagicMock()
    api = Api(http)

    api.get_summary_feed("all_day")

    http.get.assert_called_once_with("/earthquakes/feed/v1.0/summary/all_day.geojson")


# spec: CONN-SEISMIC-EVENTS-MCP-R001
@pytest.mark.spec("CONN-SEISMIC-EVENTS-MCP-R001")
@pytest.mark.parametrize(
    "feed",
    [
        "../etc/passwd",
        "all day",
        "",
        "all/day",
        ".hidden",
        "feed?x=1",
        "feed#frag",
        "all_day\n",
    ],
)
def test_a_feed_name_outside_the_usgs_character_set_refuses(feed: str) -> None:
    with pytest.raises(RefusalError) as caught:
        Api(MagicMock()).get_summary_feed(feed)
    assert caught.value.reason == "UNKNOWN_FEED"


# spec: CONN-SEISMIC-EVENTS-MCP-R002
@pytest.mark.spec("CONN-SEISMIC-EVENTS-MCP-R002")
def test_the_declared_source_maps_onto_the_geospatial_event_class() -> None:
    (entry,) = _source_entries(SOURCES)

    assert entry["record_type"] == "EarthquakeEvent"
    assert entry["records_path"] == "features"
    assert entry["id_field"] == "id"
    assert entry["title_field"] == "properties.place"
    assert entry["tool"] == "seismic_events_get_summary_feed"
    assert entry["mapping"]["ontology_class"] == "EarthquakeEvent"
    assert entry["mapping"]["fields"] == {"eventMagnitude": "properties.mag"}


# spec: CONN-SEISMIC-EVENTS-MCP-R003
@pytest.mark.spec("CONN-SEISMIC-EVENTS-MCP-R003")
def test_the_ontology_declares_only_sync_bookkeeping() -> None:
    body = (PKG / "ontology" / "seismic-events.ttl").read_text(encoding="utf-8")

    assert ":SeismicSyncRun a owl:Class" in body
    assert "rdfs:subClassOf core:Event" in body
    for domain_class in (
        ":EarthquakeEvent a",
        ":Aircraft a",
        ":Fix a",
        ":Track a",
        ":Person a",
    ):
        assert domain_class not in body, f"the connector redeclares {domain_class}"


# spec: CONN-SEISMIC-EVENTS-MCP-R004
@pytest.mark.spec("CONN-SEISMIC-EVENTS-MCP-R004")
def test_the_connector_never_tracks_a_person() -> None:
    for entry in _source_entries(SOURCES):
        assert "person" not in entry["record_type"].lower()
        assert "person" not in entry["mapping"]["ontology_class"].lower()
    for location in LOCATIONS:
        assert all("person" not in held.lower() for held in location.holds)
    body = (PKG / "ontology" / "seismic-events.ttl").read_text(encoding="utf-8")
    assert ":Person" not in body
