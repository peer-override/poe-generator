import unittest

from poe_generate.logic.model import Literal, Rule, Status
from poe_generate.logic.solver import solve
from poe_generate.logic.z3_validation import solve_with_z3


class SolverTests(unittest.TestCase):
    def test_explicit_negation_and_closure(self):
        query, fact = Literal("query"), Literal("fact")
        rule = Rule("r1", (fact,), query.opposite())
        self.assertEqual(solve([], [rule], query).status, Status.UNKNOWN)
        self.assertEqual(solve([fact], [rule], query).status, Status.CONTRADICTED)
        self.assertEqual(solve([fact, query], [rule], query).status, Status.CONFLICT)
        for facts in ([], [fact], [query], [fact, query]):
            self.assertEqual(solve(facts, [rule], query).status, solve_with_z3(facts, [rule], query))
