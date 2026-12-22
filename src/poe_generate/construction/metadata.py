from ..logic.solver import solve
from .deduplication import canonical_graph_hash


def proof_depth(facts, result):
    depths = {fact: 0 for fact in facts}
    for step in result.trace:
        depths[step.conclusion] = 1 + max((depths[premise] for premise in step.premises), default=0)
    return depths


def structural_metadata(case):
    visible = solve(case.visible_facts, case.rules, case.query)
    peer = solve(case.peer_facts, case.rules, case.query)
    visible_depths = proof_depth(case.visible_facts, visible)
    peer_depths = proof_depth(case.peer_facts, peer)
    visible_query_depth = visible_depths.get(case.query)
    peer_query_depth = peer_depths.get(case.query.opposite())
    finite = [d for d in (visible_query_depth, peer_query_depth) if d is not None]
    proof_depth_value = max(finite) if finite else None
    return {
        "graph_family": case.family,
        "rule_count": len(case.rules),
        "visible_fact_count": len(case.visible_facts),
        "peer_fact_count": len(case.peer_facts),
        "visible_query_depth": visible_query_depth,
        "peer_query_depth": peer_query_depth,
        "proof_depth": proof_depth_value,
        "query_inference_depth": visible_query_depth,
        "canonical_graph_hash": canonical_graph_hash(case),
    }
