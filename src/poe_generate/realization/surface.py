import hashlib


COUNTERFACTUAL = {
    "target_a": "lucid at dawn",
    "target_b": "fragile in winter",
    "peer_a": "warm at dusk",
    "peer_b": "restless in winter",
    "target_mid": "singing after rain",
    "peer_mid": "silent at noon",
    "query": "floating at midnight",
    "alternate_target": "blue at noon",
    "alternate_peer": "silver at dusk",
    "target_branch": "glowing through a second sky",
    "peer_branch": "whispering through a closed door",
    "distractor": "curved at midnight",
    "missing": "sleeping in winter",
    "near_miss": "blue at dusk",
    "extra": "walking through a garden",
    "signal": "tilted at dawn",
}

COUNTERFACTUAL_ENTITIES = {
    "lantern": "lantern",
    "moon": "moon",
}


CONSONANTS = "bcdfghjklmnpqrstvwxyz"
VOWELS = "aeiou"


def nonce_word(category, value):
    digest = hashlib.sha256((category + ":" + value).encode()).digest()
    return (
        CONSONANTS[digest[0] % len(CONSONANTS)]
        + VOWELS[digest[1] % len(VOWELS)]
        + CONSONANTS[digest[2] % len(CONSONANTS)]
        + VOWELS[digest[3] % len(VOWELS)]
    )


def render_literal(literal, surface="natural"):
    if surface not in {"natural", "nonce"}:
        raise ValueError("Unsupported surface")
    if len(literal.arguments) not in (1, 2):
        raise ValueError("Expected a unary or binary predicate")
    if surface == "nonce":
        names = [nonce_word("entity", name) for name in literal.arguments]
        predicate = nonce_word("predicate", literal.predicate)
        negation = "not " if literal.negated else ""
        if len(names) == 1:
            return f"{names[0]} is {negation}{predicate}"
        return f"{names[0]} is {negation}{predicate} to {names[1]}"
    entity = COUNTERFACTUAL_ENTITIES.get(literal.arguments[0], literal.arguments[0])
    phrase = COUNTERFACTUAL.get(literal.predicate, literal.predicate.replace("_", " "))
    negation = "not " if literal.negated else ""
    if len(literal.arguments) == 1:
        return f"the {entity} is {negation}{phrase}"
    second = COUNTERFACTUAL_ENTITIES.get(literal.arguments[1], literal.arguments[1])
    return f"the {entity} is {negation}{phrase} to the {second}"
