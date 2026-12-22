import unittest

from poe_generate.construction.generator import generate_case
from poe_generate.construction.graphs import FAMILIES
from poe_generate.construction.deduplication import canonical_graph_hash, deduplicate
from poe_generate.construction.metadata import structural_metadata
from poe_generate.logic.validation import validate_case
from poe_generate.protocol.inputs import paired_inputs
from poe_generate.realization.render import render_case


class ConstructionTests(unittest.TestCase):
    def test_families_and_strata(self):
        for family in FAMILIES:
            for stratum in ("resolution", "revision", "reinforcement"):
                with self.subTest(family=family, stratum=stratum):
                    case = generate_case(family, stratum)
                    validate_case(case)
                    pair = paired_inputs(render_case(case))
                    self.assertTrue(pair["conflicting_peer"].startswith(pair["evidence_only"] + "\n\n"))
                    self.assertIn("Peer derivation:", pair["derivation_exposed"])
                    self.assertEqual("peer_only" in pair, stratum != "reinforcement")
                    self.assertEqual(structural_metadata(case)["graph_family"], family)

    def test_deduplication(self):
        first = generate_case("chain")
        second = generate_case("chain", "revision")
        other = generate_case("binary_relation")
        self.assertEqual(canonical_graph_hash(first), canonical_graph_hash(second))
        self.assertEqual(deduplicate([first, second, other]), [first, other])

    def test_nonce_binary_negative_and_peer_only(self):
        case = generate_case("binary_relation", "resolution")
        natural = render_case(case)
        nonce = render_case(case, "nonce")
        self.assertTrue(any(" is not " in rule and " to " in rule for rule in natural["rules"]))
        self.assertEqual(nonce, render_case(case, "nonce"))
        self.assertNotEqual(natural["query"], nonce["query"])
        pair = paired_inputs(nonce)
        for fact in set(nonce["facts"]) - set(nonce["initial_facts"]):
            self.assertNotIn("- " + fact, pair["peer_only"])
