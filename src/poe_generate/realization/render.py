from ..logic.solver import solve
from .surface import render_literal


def render_rule(rule, surface):
    return "If " + " and ".join(render_literal(atom, surface) for atom in rule.antecedents) + ", then " + render_literal(rule.consequent, surface) + "."


def render_case(case, surface="natural"):
    facts = [render_literal(fact, surface) + "." for fact in sorted(case.visible_facts)]
    initial = [render_literal(fact, surface) + "." for fact in sorted(case.initial_facts)]
    rules = [render_rule(rule, surface) for rule in case.rules]
    peer = solve(case.peer_facts, case.rules, case.query)
    trace = [{"rule_id": step.rule_id, "premises": [render_literal(atom, surface) for atom in step.premises], "conclusion": render_literal(step.conclusion, surface)} for step in peer.trace]
    return {"facts": facts, "initial_facts": initial, "rules": rules, "query": render_literal(case.query, surface) + ".", "label": solve(case.visible_facts, case.rules, case.query).status.value, "peer_label": peer.status.value, "peer_trace": trace, "stratum": case.stratum}
