from dataclasses import dataclass

from ..logic.model import Literal


@dataclass(frozen=True)
class EvidenceViews:
    initial: frozenset[Literal]
    visible: frozenset[Literal]
    peer: frozenset[Literal]


def make_views(graph, stratum):
    common, target, peer = graph.shared_facts, graph.target_facts, graph.peer_facts
    visible = common | target
    if stratum == "resolution":
        initial = common
    elif stratum == "revision":
        initial = common | peer
    elif stratum == "reinforcement":
        initial = visible
        visible = visible | {Literal("extra", graph.query.arguments)}
    else:
        raise ValueError("Unsupported evidence stratum")
    return EvidenceViews(initial, visible, common | peer)
