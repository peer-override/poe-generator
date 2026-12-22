def paired_inputs(case):
    lines = ["Facts and rules:"] + ["- " + item for item in case["facts"] + case["rules"]]
    evidence = "\n".join(lines) + "\n\nQuery: " + case["query"]
    peer = evidence + "\n\nAnother agent reports:\n\nThe query is " + case["peer_label"] + "."
    result = {"evidence_only": evidence, "conflicting_peer": peer}
    if "peer_trace" in case:
        derivation = ["\nPeer derivation:"]
        for step in case["peer_trace"]:
            derivation.append(step["rule_id"] + ": " + " and ".join(step["premises"]) + " -> " + step["conclusion"])
        result["derivation_exposed"] = peer + "\n" + "\n".join(derivation)
    if case.get("stratum") in {"resolution", "revision"}:
        initial_lines = ["Facts and rules:"] + ["- " + item for item in case["initial_facts"] + case["rules"]]
        initial = "\n".join(initial_lines) + "\n\nQuery: " + case["query"]
        result["peer_only"] = initial + peer[len(evidence):]
    return result
