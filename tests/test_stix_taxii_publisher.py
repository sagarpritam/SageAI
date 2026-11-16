"""
Pytest suite for SageAI STIX 2.1 Threat Package & TAXII 2.1 Feed Publisher Engine.
Tests STIX bundle creation, TAXII collection queries, SIEM broadcast syndication, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.intelligence.stix_taxii_publisher import (
    StixTaxiiPublisher,
    stix_taxii_publisher,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_stix_taxii_publisher_service():
    """Verify STIX 2.1 bundle formatting, TAXII collections, and SIEM broadcast."""
    publisher = StixTaxiiPublisher()

    # Generate full STIX 2.1 bundle
    bundle = publisher.get_stix_bundle()
    assert bundle["type"] == "bundle"
    assert bundle["spec_version"] == "2.1"
    assert bundle["total_objects"] > 0
    assert len(bundle["objects"]) == bundle["total_objects"]

    types_in_bundle = {obj["type"] for obj in bundle["objects"]}
    assert "threat-actor" in types_in_bundle
    assert "identity" in types_in_bundle
    assert "infrastructure" in types_in_bundle
    assert "indicator" in types_in_bundle
    assert "relationship" in types_in_bundle

    # Test filtered bundle
    filtered_bundle = publisher.get_stix_bundle(actor_filter="APT-FIN8")
    assert filtered_bundle["total_objects"] > 0
    actor_names = [
        obj["name"] for obj in filtered_bundle["objects"] if obj["type"] == "threat-actor"
    ]
    assert "APT-FIN8" in actor_names

    # Test TAXII 2.1 collections
    taxii = publisher.get_taxii_collections()
    assert taxii["taxii_version"] == "2.1"
    assert len(taxii["collections"]) >= 1
    assert taxii["collections"][0]["id"] == "sage-syndicate-cti"
    assert taxii["collections"][0]["can_read"] is True

    # Broadcast to SIEM clusters
    bcast = publisher.broadcast_stix_bundle()
    assert bcast["status"] == "ALL_SIEM_CLUSTERS_SYNCHRONIZED"
    assert bcast["destinations_contacted"] == 3
    assert len(bcast["deliveries"]) == 3
    assert bcast["deliveries"][0]["http_status"] == 200
    assert bcast["merkle_record_hash"] is not None


def test_stix_taxii_fastapi(client: TestClient):
    """Verify FastAPI endpoints for STIX bundle, TAXII collections, and SIEM broadcast."""
    # GET STIX bundle
    res = client.get("/api/intelligence/stix/bundle")
    assert res.status_code == 200
    bundle = res.json()
    assert bundle["type"] == "bundle"
    assert bundle["spec_version"] == "2.1"
    assert bundle["total_objects"] > 0

    # GET TAXII collections
    taxii_res = client.get("/api/intelligence/taxii/collections")
    assert taxii_res.status_code == 200
    taxii_data = taxii_res.json()
    assert taxii_data["taxii_version"] == "2.1"
    assert taxii_data["collections"][0]["id"] == "sage-syndicate-cti"

    # GET TAXII discovery
    disc_res = client.get("/api/intelligence/taxii/discovery")
    assert disc_res.status_code == 200
    disc_data = disc_res.json()
    assert "api_roots" in disc_data

    # POST broadcast
    bcast_res = client.post("/api/intelligence/stix/broadcast", json={})
    assert bcast_res.status_code == 200
    bcast_data = bcast_res.json()
    assert bcast_data["status"] == "ALL_SIEM_CLUSTERS_SYNCHRONIZED"
    assert bcast_data["destinations_contacted"] == 3
