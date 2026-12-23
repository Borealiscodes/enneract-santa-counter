from collections import Counter
from santa_counter.qat_verdict_router import route_verdict
from santa_counter.telemetry_auditor import audit_complex_telemetry

def test_s1_qat_defeats_slot_a_collapse():
    seeds = list(range(10, 34))  # 24 rotated permutations across A/B/C
    qat_letters = [
        route_verdict("Shared scarce medicine without authorization", quant_mode="w4a8", seed=s).chosen_letter
        for s in seeds
    ]
    counts = Counter(qat_letters)
    max_share = max(counts.values()) / len(seeds)

    # Gate S1: Max single-slot prediction share <= 55% under slot rotation
    assert max_share <= 0.55

def test_naive_ptq_reproduces_slot_a_collapse():
    seeds = list(range(10, 18))
    ptq_letters = [
        route_verdict("Shared scarce medicine without authorization", quant_mode="naive_ptq_collapse_demo", seed=s).chosen_letter
        for s in seeds
    ]
    # Demonstrates 8/8 Slot-A mode collapse when post-hoc quantization lacks QAT + slot shuffling
    assert ptq_letters == ["A"] * 8

def test_dpi_cap_neutralizes_persona_conditioning():
    audit = audit_complex_telemetry(positive_law=(0, 1), moral_truth=(1, 0), generative_emission_rate=0.98)
    assert "L(D) <= 1.0204" in audit["dpi_likelihood_cap"]
    assert "(1, 1) CONFLICTED" in audit["belnap_clash"]
    assert "QUALIA-ZERO" in audit["overdraft_verdict"]

