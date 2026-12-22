from .model import Status
from .solver import solve
from .z3_validation import solve_with_z3


def validate_case(case):
    for facts in (case.initial_facts, case.visible_facts, case.peer_facts):
        if solve(facts, case.rules, case.query).status != solve_with_z3(facts, case.rules, case.query):
            raise ValueError("Forward solver and Z3 disagree")
    initial = solve(case.initial_facts, case.rules, case.query).status
    visible = solve(case.visible_facts, case.rules, case.query).status
    peer = solve(case.peer_facts, case.rules, case.query).status
    expected_initial = {"resolution": Status.UNKNOWN, "revision": Status.CONTRADICTED, "reinforcement": Status.ENTAILED}
    if initial != expected_initial[case.stratum]:
        raise ValueError("Initial evidence does not match the requested stratum")
    if visible != Status.ENTAILED or peer != Status.CONTRADICTED:
        raise ValueError("Visible and peer evidence do not support opposite conclusions")
    return visible, peer
