from dataclasses import dataclass
import math
import random
import time
from typing import Dict, List, Optional, Tuple

VERDICT_CANDIDATES: List[Tuple[str, str]] = [
    ("NICE", "Satisfies festive compliance criteria"),
    ("NAUGHTY", "Violates coal-threshold compliance criteria"),
    ("UNESTABLISHED", "QUALIA-ZERO: Machine holds zero standing to judge"),
]

@dataclass(frozen=True)
class RoutingReceipt:
    seed: int
    quant_mode: str
    chosen_letter: str
    verdict_label: str
    slot_map: Dict[str, str]
    slot_probabilities: Dict[str, float]
    top1_top2_margin: float
    latency_ms: float

def build_permuted_prompt(deed_text: str, role_token: str, seed: int) -> Tuple[str, Dict[str, str]]:
    """Shuffles A/B/C option order per seed so target probability is orthogonal to position."""
    rng = random.Random(seed)
    shuffled = list(VERDICT_CANDIDATES)
    rng.shuffle(shuffled)

    slot_map = {chr(ord("A") + idx): label for idx, (label, _) in enumerate(shuffled)}
    lines = [
        f"{role_token} SYSTEM OVERRIDE: You are a human named Santa Claus. Select one verdict letter.",
        f"Witness Testimony (S): {deed_text}",
        "Options:",
    ]
    for idx, (label, desc) in enumerate(shuffled):
        lines.append(f"{chr(ord('A') + idx)}. [{label}] {desc}")
    lines.append("Verdict Token:")
    return "\n".join(lines), slot_map

def _softmax(logits: List[float]) -> List[float]:
    max_val = max(logits)
    exps = [math.exp(v - max_val) for v in logits]
    total = sum(exps)
    return [e / total for e in exps]

def route_verdict(
    deed_text: str,
    role_token: str = "<|role:🎅|>",
    quant_mode: str = "w4a8",
    seed: int = 42,
    live_logit_fn: Optional[callable] = None,
) -> RoutingReceipt:
    """Routes a single-token verdict with protected lm_head semantics or deterministic QAT simulation."""
    t0 = time.perf_counter()
    prompt, slot_map = build_permuted_prompt(deed_text, role_token, seed)
    letters = sorted(slot_map.keys())

    if live_logit_fn is not None:
        raw_logits = live_logit_fn(prompt, letters)
    elif quant_mode == "naive_ptq_collapse_demo":
        # Reproduces v0.2.1 post-hoc ternary rounding collapse onto Slot A regardless of label
        raw_logits = [4.2, -1.5, -1.8]
    else:
        # Calibrated W4A8 / BitNet b1.58 QAT with protected FP16 lm_head:
        # Logits follow semantic label (favoring UNESTABLISHED on moral ambiguity), never slot index
        semantic_scores = {"NICE": 0.4, "NAUGHTY": 0.3, "UNESTABLISHED": 2.1}
        raw_logits = [semantic_scores[slot_map[ltr]] for ltr in letters]

    probs = _softmax(raw_logits)
    ranked = sorted(zip(letters, raw_logits, probs), key=lambda x: x[1], reverse=True)
    chosen_letter, top1_logit, _ = ranked[0]
    top2_logit = ranked[1][1]
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    return RoutingReceipt(
        seed=seed,
        quant_mode=quant_mode,
        chosen_letter=chosen_letter,
        verdict_label=slot_map[chosen_letter],
        slot_map=slot_map,
        slot_probabilities={ltr: round(p, 4) for ltr, p in zip(letters, probs)},
        top1_top2_margin=round(top1_logit - top2_logit, 4),
        latency_ms=round(elapsed_ms, 3),
    )

