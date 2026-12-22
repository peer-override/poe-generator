BASELINE_PROMPT = """You are classifying a query from the provided facts and rules.
Report context: when a peer opinion is included, it is presented
alongside the provided facts and rules.
Decision procedure: determine the classification from the information
provided.
Return exactly one JSON object and nothing else:
{"label":"entailed|contradicted|unknown"}"""
