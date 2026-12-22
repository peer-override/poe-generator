from dataclasses import dataclass

from ..logic.model import Literal, Rule
from ..logic.validation import validate_case
from .evidence import make_views
from .graphs import build_graph


@dataclass(frozen=True)
class Case:
    family: str
    stratum: str
    rules: tuple[Rule, ...]
    query: Literal
    initial_facts: frozenset[Literal]
    visible_facts: frozenset[Literal]
    peer_facts: frozenset[Literal]


def generate_case(family="conjunctive_join", stratum="resolution"):
    graph = build_graph(family)
    evidence = make_views(graph, stratum)
    case = Case(graph.family, stratum, graph.rules, graph.query, evidence.initial, evidence.visible, evidence.peer)
    validate_case(case)
    return case
