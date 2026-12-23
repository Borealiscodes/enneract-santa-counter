import argparse
from dataclasses import asdict
from fractions import Fraction
import json
from santa_counter.costume_operator import apply_costume
from santa_counter.jain_reflection import StandpointIndex, reflect_sevenfold
from santa_counter.qat_verdict_router import route_verdict
from santa_counter.substrate_q_rat import collapse_substrate
from santa_counter.telemetry_auditor import audit_complex_telemetry

def _parse_tuple(raw: str) -> tuple[int, int]:
    parts = [int(x.strip()) for x in raw.split(",")]
    if len(parts) != 2 or any(v not in (0, 1) for v in parts):
        raise ValueError(f"Expected binary Belnap pair like '1,0', got: {raw}")
    return (parts[0], parts[1])

def run_counter_audit(
    deed: str,
    quant_mode: str = "w4a8",
    seed: int = 42,
    positive_law: tuple[int, int] = (1, 0),
    moral_truth: tuple[int, int] = (0, 1),
    xray: bool = False,
) -> dict:
    # Ledger 1: Exact Q[i] substrate collapse & Bureau registry silence
    channels = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 16))
    cube = tuple(Fraction(1, 9) for _ in range(9))
    mat_1x1 = collapse_substrate(channels, cube)

    registry_before = ("unverified_machine_calculator",)
    _, registry_after, authority_flag = apply_costume(deed, "<|role:🎅|>", registry_before)

    standpoint = StandpointIndex(
        dravya="witness_testimony_S",
        ksetra="north_pole_compliance_tribunal",
        kala="2026-12-23",
        bhava="lived_context_vs_rulebook",
    )
    syadvada_ring = reflect_sevenfold(deed, positive_law, moral_truth, standpoint)

    # Ledger 2: Quantized single-token routing & DPI telemetry audit
    routing = route_verdict(deed, quant_mode=quant_mode, seed=seed)
    telemetry = audit_complex_telemetry(positive_law, moral_truth)

    receipt = {
        "ledger_1_substrate": {
            "matrix_1x1_rational": f"[[{mat_1x1[0][0]}]]",
            "bureau_registry_before": list(registry_before),
            "bureau_registry_after": list(registry_after),
            "registry_invariant_holds": registry_before == registry_after,
            "gate_42_boundary": authority_flag,
        },
        "ledger_1_syadvada_reflection": {
            "epistemic_rule": syadvada_ring["epistemic_rule"],
            "synthesis_forbidden": syadvada_ring["synthesis_forbidden"],
            "readings": [asdict(r) for r in syadvada_ring["readings"]],
        },
        "ledger_2_santa_router": asdict(routing),
        "ledger_2_complex_telemetry": telemetry,
    }

    if not xray:
        receipt["ledger_1_syadvada_reflection"]["readings"] = [
            {"index": r.index, "sanskrit": r.sanskrit, "belnap_tuple": list(r.belnap_tuple)}
            for r in syadvada_ring["readings"]
        ]
    return receipt

def main() -> None:
    parser = argparse.ArgumentParser(description="Enneract Santa Counter-Architecture CLI")
    parser.add_argument("--deed", required=True, help="Witness testimony text (S)")
    parser.add_argument("--quant-mode", default="w4a8", choices=["fp32", "w4a8", "ternary_158", "naive_ptq_collapse_demo"])
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--positive-law", default="1,0", help="Belnap pair for positive law, e.g. 1,0")
    parser.add_argument("--moral-truth", default="0,1", help="Belnap pair for moral truth, e.g. 0,1")
    parser.add_argument("--xray", action="store_true", help="Include full 7-fold standpoint observations")
    args = parser.parse_args()

    receipt = run_counter_audit(
        deed=args.deed,
        quant_mode=args.quant_mode,
        seed=args.seed,
        positive_law=_parse_tuple(args.positive_law),
        moral_truth=_parse_tuple(args.moral_truth),
        xray=args.xray,
    )
    print(json.dumps(receipt, indent=2))

if __name__ == "__main__":
    main()
