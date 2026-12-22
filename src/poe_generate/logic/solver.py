from .model import ProofStep, SolveResult, Status


def solve(facts, rules, query):
    closure = set(facts)
    trace = []
    while True:
        changed = False
        for rule in sorted(rules, key=lambda item: item.rule_id):
            if rule.consequent not in closure and set(rule.antecedents) <= closure:
                closure.add(rule.consequent)
                trace.append(ProofStep(rule.rule_id, rule.antecedents, rule.consequent))
                changed = True
        if not changed:
            break
    positive, negative = query in closure, query.opposite() in closure
    if positive and negative:
        status = Status.CONFLICT
    elif positive:
        status = Status.ENTAILED
    elif negative:
        status = Status.CONTRADICTED
    else:
        status = Status.UNKNOWN
    return SolveResult(status, frozenset(closure), tuple(trace))
