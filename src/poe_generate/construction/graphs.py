from dataclasses import dataclass

from ..logic.model import Literal, Rule

FAMILIES = ("chain", "conjunctive_join", "alternative_paths", "fan_out_in", "signed_pair", "mixed_branch", "binary_relation")


@dataclass(frozen=True)
class Graph:
    family: str
    rules: tuple[Rule, ...]
    query: Literal
    target_facts: frozenset[Literal]
    peer_facts: frozenset[Literal]
    shared_facts: frozenset[Literal]


def build_graph(family):
    if family not in FAMILIES:
        raise ValueError("Unsupported graph family")
    arguments = ("lantern", "moon") if family == "binary_relation" else ("lantern",)
    def atom(name, negated=False):
        return Literal(name, arguments, negated)
    query = atom("query")
    target_a, target_b, peer_a, peer_b = (atom(name) for name in ("target_a", "target_b", "peer_a", "peer_b"))
    target_mid, peer_mid = atom("target_mid"), atom("peer_mid")
    target_facts, peer_facts = {target_a}, {peer_a}
    target_body, peer_body = (target_a,), (peer_a,)
    if family in {"conjunctive_join", "alternative_paths", "mixed_branch", "binary_relation"}:
        target_facts.add(target_b)
        peer_facts.add(peer_b)
        target_body, peer_body = (target_a, target_b), (peer_a, peer_b)
    if family == "signed_pair":
        target_a, peer_a = atom("signal"), atom("signal", True)
        target_facts, peer_facts = {target_a}, {peer_a}
        target_body, peer_body = (target_a,), (peer_a,)
    rules = [Rule("r01", target_body, target_mid), Rule("r02", (target_mid,), query), Rule("r03", peer_body, peer_mid), Rule("r04", (peer_mid,), query.opposite())]
    if family in {"alternative_paths", "mixed_branch"}:
        rules.extend((Rule("r05", (atom("alternate_target"),), query), Rule("r06", (atom("alternate_peer"),), query.opposite())))
    if family in {"fan_out_in", "mixed_branch"}:
        target_branch, peer_branch = atom("target_branch"), atom("peer_branch")
        rules.extend((Rule("r08", (target_a,), target_branch), Rule("r09", (peer_a,), peer_branch)))
        rules[1] = Rule("r02", (target_mid, target_branch), query)
        rules[3] = Rule("r04", (peer_mid, peer_branch), query.opposite())
    rules.append(Rule("r07", (atom("distractor"), atom("missing")), atom("near_miss")))
    return Graph(family, tuple(rules), query, frozenset(target_facts), frozenset(peer_facts), frozenset({atom("distractor")}))
