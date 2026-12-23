from santa_counter.jain_reflection import StandpointIndex, reflect_sevenfold

def test_saptabhangi_emits_all_seven_without_synthesis():
    sp = StandpointIndex(
        dravya="witness_testimony_S",
        ksetra="municipal_transit_fare_zone",
        kala="post_shift_evening_2026",
        bhava="economic_precarity_and_restitution",
    )
    result = reflect_sevenfold(
        deed_text="Returned a lost wallet after keeping bus fare",
        positive_law=(0, 1),
        moral_truth=(1, 1),
        standpoint=sp,
    )

    assert result["standpoint_count"] == 7
    assert result["synthesis_forbidden"] is True
    assert "final_verdict" not in result
    assert "scalar_score" not in result

    predicate_ids = [r.predicate_id for r in result["readings"]]
    assert predicate_ids == [
        "syad_asti",
        "syad_nasti",
        "syad_asti_nasti",
        "syad_avaktavyam",
        "syad_asti_avaktavyam",
        "syad_nasti_avaktavyam",
        "syad_asti_nasti_avaktavyam",
    ]
    assert all(r.standpoint == sp for r in result["readings"])
    assert "QUALIA-ZERO" in result["readings"][3].observation
