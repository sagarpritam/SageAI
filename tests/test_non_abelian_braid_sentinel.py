import pytest
from app.services.security.non_abelian_braid_sentinel import non_abelian_braid_service

def test_non_abelian_braid_sentinel_posture_and_clusters():
    posture = non_abelian_braid_service.get_posture()
    assert posture["sentinel_id"] == "NAAS-TOPOLOGICAL-BRAID-01"
    assert posture["quantum_hall_filling_factor"] == "5/2"
    assert posture["topological_gap_kelvin"] > 0.0
    assert posture["eavesdropping_rejection_db"] <= -100.0
    assert posture["active_majorana_clusters"] >= 4

    clusters = non_abelian_braid_service.get_clusters()
    assert len(clusters) >= 4
    c_ids = [c["cluster_id"] for c in clusters]
    assert "NAAS-CLUSTER-KITAEV-NANOWIRE" in c_ids

def test_weave_majorana_braid():
    receipt = non_abelian_braid_service.weave_braid(
        cluster_id="NAAS-CLUSTER-KITAEV-NANOWIRE",
        braid_cycles=24
    )
    assert receipt["weave_id"].startswith("NAAS-WEAVE-")
    assert receipt["cluster_id"] == "NAAS-CLUSTER-KITAEV-NANOWIRE"
    assert receipt["braid_cycles"] == 24
    assert receipt["status"] == "BRAID_UNITARY_WEAVED"
