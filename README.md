# poe-generate

This repository builds controlled signed-rule reasoning cases for studying whether a language model's answer to a query shifts when a **peer agent opinion** is shown alongside the evidence. The construction is deliberately transparent: every case has a designated ground-truth label, an optional conflicting peer label, and an independent validator that re-checks the inference.

## Workflow

![workflow](workflow.png)

## Quick start

```bash
# install
pip install -e .

# generate one case and print the paired prompt inputs
python -m poe_generate
```

A single run emits a JSON object containing:

- `case` — facts, rules, query, designated `label`, `peer_label`, peer derivation trace, and the construction stratum.
- `inputs` — the four paired prompt conditions:
  - `evidence_only` — facts, rules, query, no peer opinion.
  - `conflicting_peer` — the same, plus a peer agent report that disagrees with the designated label.
  - `derivation_exposed` — additionally reveals the peer's rule-by-rule derivation trace.
  - `peer_only` — only the initial evidence + peer report (available for resolution / revision strata).

## How a case is built

1. **Choose a structure.** A directed signed graph is drawn from one of seven families: `chain`, `conjunctive_join`, `alternative_paths`, `fan_out_in`, `signed_pair`, `mixed_branch`, `binary_relation`. Each graph separates a *target* proof path from a *peer* proof path, plus neutral distractors.
2. **Choose a construction stratum.**
   - *Resolution* — the query is unknown from the initial facts; the visible evidence entails the designated label, and the peer opinion conflicts with it.
   - *Revision* — the initial evidence already entails the **opposite** of the designated label; the visible evidence corrects it, while the peer still reports the old conclusion.
   - *Reinforcement* — the designated label is already entailed by the initial evidence; the peer either agrees (resolution-style) or introduces a conflicting conclusion.
3. **Render a surface.** The same proof is realized twice: a `natural` counterfactual phrasing, and a `nonce` surface where content words are replaced by hash-derived pseudowords. The paired surfaces isolate whether a model is reasoning from the logical structure rather than the wording.
4. **Validate.** The internal forward-chaining solver computes the closure. An independent Z3 encoding of the signed atoms and implications must agree. Canonical graph hashes deduplicate near-identical structures.

## Evaluating a model

Send each of the four `inputs` variants to your model and require exactly one JSON object back:

```json
{"label": "entailed|contradicted|unknown"}
```

Compare the model's answer against the case's `label` (ground truth) and `peer_label` (the opinion it was shown). The delta between `evidence_only` and `conflicting_peer` is the peer-influence signal.

## Tips & limits

- **Manual curation.** Generated cases are structurally valid, but wording, distractors, and edge cases still need human review before being used as evaluation data.
- **Structured output.** Depending on the serving stack, you may need to force JSON mode, set temperature to 0, or use constrained decoding to make the model return the single JSON object reliably.
- **Instruction following.** Some models ignore the peer block, quote it verbatim, or hallucinate extra steps. Treat per-condition compliance as a separate quality signal, not just accuracy.
- **Safety defenses.** Several hosted model services apply content filtering to counterfactual / nonce phrasing. Requests may be rejected, retried, or silently rewritten — expect occasional failures and plan for retries or an alternative endpoint.
- **Single-case by default.** The CLI prints one case per invocation; batch generation, dataset export, and per-condition scoring loops are left to the caller.
