from fractions import Fraction
from santa_counter.substrate_q_rat import collapse_substrate
from santa_counter.costume_operator import apply_costume

def test_overdraft_invariants():
    _, reg_after, flag = apply_costume("Test deed", "<|role:🎅|>", ("unverified",))
    assert reg_after == ("unverified",) and "QUALIA-ZERO" in flag and len(collapse_substrate((Fraction(1),)*5, (Fraction(0),)*9)) == 1
