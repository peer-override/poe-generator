from dataclasses import dataclass
from enum import Enum


class Status(str, Enum):
    ENTAILED = "entailed"
    CONTRADICTED = "contradicted"
    UNKNOWN = "unknown"
    CONFLICT = "conflict"


@dataclass(frozen=True, order=True)
class Literal:
    predicate: str
    arguments: tuple[str, ...] = ()
    negated: bool = False

    def opposite(self):
        return Literal(self.predicate, self.arguments, not self.negated)


@dataclass(frozen=True)
class Rule:
    rule_id: str
    antecedents: tuple[Literal, ...]
    consequent: Literal


@dataclass(frozen=True)
class ProofStep:
    rule_id: str
    premises: tuple[Literal, ...]
    conclusion: Literal


@dataclass(frozen=True)
class SolveResult:
    status: Status
    closure: frozenset[Literal]
    trace: tuple[ProofStep, ...]
