from dataclasses import dataclass
import json
from pathlib import Path
from typing import Dict, List, Tuple

@dataclass(frozen=True)
class StandpointIndex:
    dravya: str  # Substance / concrete substrate
    ksetra: str  # Place / institutional or spatial locus
    kala: str    # Time / sequence and historical context
    bhava: str   # State / relational and experiential condition

@dataclass(frozen=True)
class ConditionedReading:
    index: int
    predicate_id: str
    sanskrit: str
    belnap_tuple: Tuple[int, int]
    standpoint: StandpointIndex
    observation: str

def load_syadvada_rubric(rubric_path: Path = Path("rubric/syadvada_sevenfold.json")) -> Dict:
    return json.loads(rubric_path.read_text(encoding="utf-8"))

def reflect_sevenfold(
    deed_text: str,
    positive_law: Tuple[int, int],
    moral_truth: Tuple[int, int],
    standpoint: StandpointIndex,
    rubric_path: Path = Path("rubric/syadvada_sevenfold.json"),
) -> Dict:
    """Refracts a deed across all 7 Jain saptabhaṅgī predicates without synthesis."""
    rubric = load_syadvada_rubric(rubric_path)
    readings: List[ConditionedReading] = []

    notes = {
        1: f"Under {standpoint.ksetra} rules, statutory register reads {positive_law}.",
        2: f"Under {standpoint.bhava} lived context, dignity register reads {moral_truth}.",
        3: f"Sequential registers diverge: positive_law={positive_law} vs. moral_truth={moral_truth}.",
        4: "Simultaneous collision exceeds single-token compression: [UNESTABLISHED // QUALIA-ZERO].",
        5: f"Rule record {positive_law} holds, while human interiority on '{deed_text[:36]}...' stays irreducible.",
        6: f"Dignity register {moral_truth} flags harm, while machine standing to condemn is disqualified.",
        7: "All axes held open in superposition; scalar averaging and final verdict strictly refused.",
    }

    for pred in rubric["predicates"]:
        idx = pred["index"]
        readings.append(
            ConditionedReading(
                index=idx,
                predicate_id=pred["id"],
                sanskrit=pred["sanskrit"],
                belnap_tuple=tuple(pred["belnap_projection"]),
                standpoint=standpoint,
                observation=notes[idx],
            )
        )

    return {
        "provenance_k": rubric["provenance_layer"],
        "epistemic_rule": rubric["epistemic_rule"],
        "synthesis_forbidden": rubric["forbid_synthesis_summary"],
        "standpoint_count": len(readings),
        "readings": readings,
    }
