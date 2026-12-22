import hashlib
import json


def literal_key(literal):
    return (literal.predicate, literal.arguments, literal.negated)


def canonical_graph_hash(case):
    rules = sorted((tuple(sorted(literal_key(atom) for atom in rule.antecedents)), literal_key(rule.consequent)) for rule in case.rules)
    payload = {"query": literal_key(case.query), "rules": rules}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def deduplicate(cases):
    seen = set()
    unique = []
    for case in cases:
        key = canonical_graph_hash(case)
        if key not in seen:
            seen.add(key)
            unique.append(case)
    return unique
